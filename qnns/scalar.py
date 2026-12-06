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
        # Factor out the dominant amplitude and phase.  Near opposition,
        # use expm1 and the angular gap to avoid subtracting nearly equal
        # floats or evaluating sin(pi) as a small nonzero residual.
        hi, lo = (self, other) if self.a >= other.a else (other, self)
        d = lo.a - hi.a
        angle = math.remainder(lo.phase - hi.phase, math.tau)
        r = math.exp(d)
        if abs(angle) > math.pi / 2:
            gap = math.pi - abs(angle)
            real = -math.expm1(d) + 2 * r * math.sin(gap / 2) ** 2
            imag = r * math.copysign(math.sin(gap), angle)
        else:
            real = 1 + r * math.cos(angle)
            imag = r * math.sin(angle)
        if real == 0 and imag == 0:
            return Q()
        return Q(hi.a + math.log(math.hypot(real, imag)),
                 hi.phase + math.atan2(imag, real))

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
