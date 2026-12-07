"""Experimental native-Q harmonic reference, not the default compute backend.
Grouping by identical mode/frequency and signed multiplicities is symbolic
and representation-independent; numerical reduction and evolution here use Q.
This module is retained for reference comparisons, not as a claim of speed.
"""
from dataclasses import dataclass
from collections import defaultdict, Counter
import math
from .scalar import Q

@dataclass(frozen=True)
class Term:
    mode: str
    omega: float
    amplitude: Q
    sign: int = 1

    def __post_init__(self):
        if self.sign not in (-1, 1) or not math.isfinite(self.omega):
            raise ValueError("invalid sign or frequency")

    def opposite(self):
        return Term(self.mode, self.omega, self.amplitude, -self.sign)

    def at(self, t):
        q = self.amplitude * Q(0, -self.omega*t)
        return q if self.sign == 1 else -q

class Spectrum:
    """One coherent field; mode labels must refer to identical basis functions."""
    def __init__(self, terms):
        self.terms = tuple(terms)

    def simplify(self):
        counts = Counter()
        for term in self.terms:
            if not term.amplitude.zero:
                counts[(term.mode, term.omega, term.amplitude)] += term.sign
        groups = defaultdict(list)
        for (mode, omega, q), count in counts.items():
            if count:
                scaled = Q(q.a + math.log(abs(count)), q.phase)
                groups[(mode, omega)].append(scaled if count > 0 else -scaled)
        result = []
        for (mode, omega), values in groups.items():
            # balanced reduction, not a certified floating-point error bound
            while len(values) > 1:
                values = [values[i]+values[i+1] if i+1 < len(values)
                          else values[i] for i in range(0,len(values),2)]
            if values and not values[0].zero:
                result.append(Term(mode, omega, values[0]))
        return Spectrum(result)

    def evaluate(self, t):
        """Return one native amplitude per mode, preserving orthogonal modes."""
        out = {}
        for term in self.terms:
            out[term.mode] = out.get(term.mode,Q()) + term.at(t)
        return out
