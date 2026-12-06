"""Float64 effective pair mechanics; QNNS wrappers are display/reference only."""
import math
from .scalar import Q

def display(x):
    if not math.isfinite(x):
        raise OverflowError("nonfinite float64 result")
    return Q(math.log(abs(x)),0 if x>0 else math.pi) if x else Q()

def pair_values(r,sigma,epsilon):
    if not all(math.isfinite(x) and x>0 for x in (r,sigma,epsilon)):
        raise ValueError("positive finite separation and parameters required")
    u=sigma/r
    x=u**6
    energy=4*epsilon*x*(x-1)
    force=24*epsilon*x*(2*x-1)/r
    if not all(math.isfinite(v) for v in (energy,force)):
        raise OverflowError("nonfinite float64 interaction")
    return energy,force

def native_lennard_jones(R,E=0.0):
    """Experimental extended-range reference, never called by default backend."""
    if not math.isfinite(R) or not math.isfinite(E):
        raise ValueError("finite logarithms required")
    return Q(math.log(4)+E-12*R,0)+Q(math.log(4)+E-6*R,math.pi)

def native_radial_force(R,E=0.0):
    if not math.isfinite(R) or not math.isfinite(E):
        raise ValueError("finite logarithms required")
    return Q(math.log(48)+E-13*R,0)+Q(math.log(24)+E-7*R,math.pi)

def lennard_jones(R,E=0.0):
    """Compatibility display interface: log inputs, float64 compute, Q output."""
    return display(pair_values(math.exp(R),1.,math.exp(E))[0])

def radial_force(R,E=0.0):
    return display(pair_values(math.exp(R),1.,math.exp(E))[1])

def pair_energy_float(positions,pairs):
    seen=set()
    values=[]
    for i,j,sigma,epsilon in pairs:
        if not (0<=i<len(positions) and 0<=j<len(positions)) or i==j:
            raise ValueError("invalid pair indices")
        key=tuple(sorted((i,j)))
        if key in seen:
            raise ValueError("duplicate pair")
        seen.add(key)
        a,b=positions[i],positions[j]
        if len(a)!=3 or len(b)!=3:
            raise ValueError("three-dimensional positions required")
        values.append(pair_values(math.dist(a,b),sigma,epsilon)[0])
    return math.fsum(values)

def pair_energy(positions,pairs):
    return display(pair_energy_float(positions,pairs))
