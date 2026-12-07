"""Symbolic scalar spring relaxation x[n+1]=(1-h*k)x[n].
This is explicit numerical relaxation, not physical oscillator dynamics.
"""
from dataclasses import dataclass
from .exact import Log,Signed,ConditionalSum,D

def stability(t):
    """t = ln(h*k), h,k strictly positive. No approximate comparison."""
    a=t.sign()
    if a is None:
        return "conditional"
    if a<0:
        return "smooth decay"
    if a==0:
        return "one-step zero"
    b=(t-Log.of(2)).sign()
    if b is None:
        return "conditional"
    return "oscillating decay" if b<0 else "constant oscillation" if b==0 else "divergent"

@dataclass(frozen=True)
class Spring:
    initial: Signed
    log_k: Log
    log_h: Log

    @property
    def t(self):
        return self.log_k+self.log_h

    @property
    def multiplier(self):
        return Signed.of(1)-Signed(1,self.t)

    def regime(self):
        return "stationary zero" if not self.initial.sign else stability(self.t)

    def at(self,n):
        if not isinstance(n,int) or n<0:
            raise ValueError("nonnegative integer step required")
        if not n or not self.initial.sign:
            return self.initial
        m=self.multiplier
        if isinstance(m,ConditionalSum):
            return SpringAt(self.initial,self.t,n)
        return self.initial*(m**n)

@dataclass(frozen=True)
class SpringAt:
    """Unresolved symbolic recurrence; optional numeric evaluation."""
    initial: Signed
    t: Log
    n: int

    def evaluate(self,logs=None):
        import math
        return self.initial.evaluate(logs)*(-math.expm1(self.t.evaluate(logs)))**self.n

    def __str__(self):
        return f"{self.initial} * (1 - exp({self.t}))^{self.n}"
