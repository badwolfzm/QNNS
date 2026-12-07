"""Exact symbolic signed-real QNNS subset. No floating point in rewriting.
Log expressions are canonical rational linear combinations of prime logs,
named log variables, and deferred S/D atoms. D requires a negative argument;
unknown ordering is represented by an explicit conditional signed sum.
"""
from dataclasses import dataclass
from fractions import Fraction
import math

def rational(x):
    if isinstance(x,float):
        raise TypeError("use integer, Fraction or exact string, not float")
    return Fraction(x)

def factors(n):
    p=2
    while p*p<=n:
        k=0
        while n%p==0:
            n//=p
            k+=1
        if k:
            yield p,k
        p=3 if p==2 else p+2
    if n>1:
        yield n,1

@dataclass(frozen=True)
class Log:
    terms: tuple=()

    def __post_init__(self):
        d={}
        for atom,c in self.terms:
            d[atom]=d.get(atom,Fraction(0))+rational(c)
        object.__setattr__(self,"terms",tuple(sorted(((a,c) for a,c in d.items() if c),key=lambda t:repr(t[0]))))

    @classmethod
    def of(cls,x):
        x=rational(x)
        if x<=0:
            raise ValueError("log magnitude must be positive")
        return cls(tuple((("p",p),k) for p,k in factors(x.numerator))+
                   tuple((("p",p),-k) for p,k in factors(x.denominator)))

    @classmethod
    def variable(cls,name):
        if not isinstance(name,str) or not name:
            raise ValueError("nonempty name required")
        return cls(((("v",name),1),))

    def __add__(self,b):
        return Log(self.terms+b.terms)

    def __neg__(self):
        return self.scale(-1)

    def __sub__(self,b):
        return self+-b

    def scale(self,n):
        n=rational(n)
        return Log(tuple((a,c*n) for a,c in self.terms))

    def exact_ratio(self):
        """Return rational exp(self), or None if not recognized as rational."""
        x=Fraction(1)
        for atom,c in self.terms:
            if atom[0]!="p" or c.denominator!=1:
                return None
            x*=Fraction(atom[1])**int(c)
        return x

    def sign(self):
        """Exact comparison to zero where possible; None means unknown.
        Rational prime exponents can be compared after clearing denominators.
        """
        if any(a[0]!="p" for a,c in self.terms):
            return None
        n=math.lcm(*(c.denominator for a,c in self.terms))
        x=self.scale(n).exact_ratio()
        return (x>1)-(x<1)

    def evaluate(self,logs=None):
        logs={} if logs is None else logs
        def val(a):
            kind,x=a
            if kind=="p":
                return math.log(x)
            if kind=="v":
                return logs[x]
            d=x.evaluate(logs)
            if kind=="S":
                return max(0.,d)+math.log1p(math.exp(-abs(d)))
            if kind=="D":
                if d>=0:
                    raise ValueError("D requires negative argument")
                return math.log(-math.expm1(d))
            raise ValueError("unknown atom")
        return math.fsum(float(c)*val(a) for a,c in self.terms)

    def __str__(self):
        parts=[]
        for (kind,x),c in self.terms:
            a=f"ln({x})" if kind=="p" else x if kind=="v" else f"{kind}({x})"
            mag=abs(c)
            body=a if mag==1 else f"{mag}*{a}"
            parts.append(("-" if c<0 else "+",body))
        if not parts:
            return "0"
        return (("-" if parts[0][0]=="-" else "")+parts[0][1]+
                "".join(f" {s} {b}" for s,b in parts[1:]))

def S(d):
    x=d.exact_ratio()
    if x is not None:
        return Log.of(1+x)
    return Log(((("S",d),1),))

def D(d):
    sign=d.sign()
    if sign is not None and sign>=0:
        raise ValueError("D requires negative argument; equality is ZERO in signed addition")
    x=d.exact_ratio()
    if x is not None:
        return Log.of(1-x)
    # A deferred D atom has the domain condition d<0, checked on evaluation.
    return Log(((("D",d),1),))

@dataclass(frozen=True)
class Signed:
    sign: int
    magnitude: Log=Log()

    def __post_init__(self):
        if self.sign not in (-1,0,1):
            raise ValueError("invalid sign")
        if not self.sign:
            object.__setattr__(self,"magnitude",Log())

    @classmethod
    def of(cls,x):
        x=rational(x)
        return cls((x>0)-(x<0),Log.of(abs(x)) if x else Log())

    def __neg__(self):
        return Signed(-self.sign,self.magnitude)

    def __mul__(self,b):
        return Signed(self.sign*b.sign,self.magnitude+b.magnitude)

    def __truediv__(self,b):
        if not b.sign:
            raise ZeroDivisionError
        return Signed(self.sign*b.sign,self.magnitude-b.magnitude)

    def __pow__(self,n):
        if not isinstance(n,int):
            raise TypeError("integer signed powers only")
        if n==0:
            return Signed.of(1)
        if not self.sign:
            if n<0:
                raise ZeroDivisionError
            return self
        return Signed(-1 if self.sign<0 and n%2 else 1,self.magnitude.scale(n))

    def __add__(self,b):
        if not self.sign:
            return b
        if not b.sign:
            return self
        d=b.magnitude-self.magnitude
        if self.sign==b.sign:
            return Signed(self.sign,self.magnitude+S(d))
        ordering=d.sign()
        if ordering is None:
            return ConditionalSum(self,b)
        if ordering==0:
            return Signed.of(0)
        if ordering<0:
            return Signed(self.sign,self.magnitude+D(d))
        return Signed(b.sign,b.magnitude+D(-d))

    def __sub__(self,b):
        return self+-b

    def exact_value(self):
        x=self.magnitude.exact_ratio()
        return Fraction(0) if not self.sign else None if x is None else self.sign*x

    def evaluate(self,logs=None):
        return self.sign*math.exp(self.magnitude.evaluate(logs)) if self.sign else 0.

    def __str__(self):
        return "ZERO" if not self.sign else f"({self.magnitude}, {'0' if self.sign>0 else 'pi'})"

@dataclass(frozen=True)
class ConditionalSum:
    """Unresolved opposite-sign sum. Never guesses ordering or sign."""
    left: Signed
    right: Signed

    def evaluate(self,logs=None):
        return self.left.evaluate(logs)+self.right.evaluate(logs)
