"""Symbolic scaling over positive, dimensionless ratios.
A monomial is a product of named positive inputs raised to rational powers.
Its log is a linear combination of their logarithms. No physical assumptions
are inferred, and sums of energies or coherent amplitudes are NOT monomials.
"""
from dataclasses import dataclass
from fractions import Fraction
import math

@dataclass(frozen=True)
class Monomial:
    powers: tuple = ()

    def __post_init__(self):
        d={}
        for name,power in self.powers:
            if not isinstance(name,str) or not name:
                raise ValueError("nonempty variable name required")
            d[name]=d.get(name,Fraction(0))+Fraction(power)
        object.__setattr__(self,"powers",tuple(sorted((n,p) for n,p in d.items() if p)))

    @classmethod
    def variable(cls,name):
        return cls(((name,Fraction(1)),))

    def __mul__(self,other):
        return Monomial(self.powers+other.powers)

    def __truediv__(self,other):
        return self*(other**-1)

    def __pow__(self,p):
        return Monomial(tuple((n,v*Fraction(p)) for n,v in self.powers))

    def log_value(self,logs):
        return math.fsum(float(p)*logs[n] for n,p in self.powers)

    def value(self,values):
        if any(not math.isfinite(values[n]) or values[n]<=0 for n,_ in self.powers):
            raise ValueError("positive finite ratios required")
        return math.prod(values[n]**float(p) for n,p in self.powers)

    def expressions(self):
        return (" * ".join(n if p==1 else f"{n}^({p})" for n,p in self.powers) or "1",
                " + ".join(f"({p}) ln({n})" for n,p in self.powers) or "0")

    def counts(self):
        """Counts for preencoded inputs; powers of +/-1 need no general power.
        Unary sign changes counted separately. Both forms equally simplified.
        """
        k=len(self.powers)
        return {"terms":k,"product_combines":max(0,k-1),
                "log_combines":max(0,k-1),
                "general_powers":sum(p not in (1,-1) for _,p in self.powers),
                "log_multiplications":sum(p not in (1,-1) for _,p in self.powers),
                "reciprocals":sum(p==-1 for _,p in self.powers),
                "log_negations":sum(p==-1 for _,p in self.powers)}
