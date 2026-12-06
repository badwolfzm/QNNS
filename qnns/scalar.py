"""Experimental natural log-polar arithmetic; standard-library only."""
from dataclasses import dataclass
import math
import cmath

@dataclass(frozen=True)
class Q:
    a: float = -math.inf
    phase: float = 0.0

    def __post_init__(self):
        if self.a == -math.inf:
            object.__setattr__(self, "phase", 0.0)
        elif not (math.isfinite(self.a) and math.isfinite(self.phase)):
            raise ValueError("nonfinite coordinate")
        else:
            object.__setattr__(self, "phase", math.remainder(self.phase, math.tau))

    @property
    def zero(self):
        return self.a == -math.inf

    @classmethod
    def from_complex(cls, z):
        z = complex(z)
        if z == 0:
            return cls()
        return cls(math.log(abs(z)), cmath.phase(z))

    def to_complex(self):
        return 0j if self.zero else cmath.rect(math.exp(self.a), self.phase)

    def __mul__(self, other):
        if self.zero or other.zero:
            return Q()
        return Q(self.a + other.a, self.phase + other.phase)

    def __truediv__(self, other):
        if other.zero:
            raise ZeroDivisionError
        if self.zero:
            return Q()
        return Q(self.a - other.a, self.phase - other.phase)

    def __neg__(self):
        return self if self.zero else Q(self.a, self.phase + math.pi)

    def __add__(self, other):
        if self.zero:
            return other
        if other.zero:
            return self
        if self.a == other.a and abs(math.remainder(self.phase-other.phase, math.tau)) == math.pi:
            return Q()
        m = max(self.a, other.a)
        w = cmath.rect(math.exp(self.a-m), self.phase) + cmath.rect(math.exp(other.a-m), other.phase)
        return Q() if w == 0 else Q(m+math.log(abs(w)), cmath.phase(w))

    def __sub__(self, other):
        return self + (-other)

    def __pow__(self, n):
        if not isinstance(n, int):
            raise TypeError("integer powers only")
        if n == 0:
            return Q(0, 0)
        if self.zero:
            if n < 0:
                raise ZeroDivisionError
            return Q()
        return Q(n*self.a, n*self.phase)

    def conjugate(self):
        return Q(self.a, -self.phase)

    def log_probability(self):
        return 2*self.a
