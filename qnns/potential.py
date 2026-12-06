"""Dimensionless log-polar Lennard-Jones pair model.
R = ln(r/sigma), E = ln(epsilon/reference_energy).
Energy output in reference_energy; force in reference_energy/sigma.
Positive radial force pushes particles apart.
"""
import math
from .scalar import Q

def lennard_jones(R, E=0.0):
    if not math.isfinite(R) or not math.isfinite(E):
        raise ValueError("finite log distance and log energy required; r=0 is singular")
    # Avoid subtraction of nearly equal exponentials around R=0.
    v = Q(math.log(4)+E-12*R,0) + Q(math.log(4)+E-6*R,math.pi)
    return v

def radial_force(R, E=0.0):
    if not math.isfinite(R) or not math.isfinite(E):
        raise ValueError("finite log distance and log energy required; r=0 is singular")
    return Q(math.log(48)+E-13*R,0) + Q(math.log(24)+E-7*R,math.pi)

def pair_energy(positions, pairs):
    """Effective 3D energy. Explicit nonbonded pair list (i,j,sigma,epsilon).
    Geometry is an effective Cartesian interface; arithmetic is native QNNS.
    No universal force-field parameters are assumed.
    """
    total=Q()
    seen=set()
    for i,j,sigma,epsilon in pairs:
        if not (0<=i<len(positions) and 0<=j<len(positions)) or i==j:
            raise ValueError("invalid pair indices")
        key=tuple(sorted((i,j)))
        if key in seen:
            raise ValueError("duplicate pair")
        seen.add(key)
        if not all(math.isfinite(x) and x>0 for x in (sigma,epsilon)):
            raise ValueError("positive finite parameters required")
        a,b=positions[i],positions[j]
        if len(a)!=3 or len(b)!=3:
            raise ValueError("three-dimensional positions required")
        r=math.dist(a,b)
        if r==0 or not math.isfinite(r):
            raise ValueError("singular or nonfinite separation")
        total=total+lennard_jones(math.log(r)-math.log(sigma),math.log(epsilon))
    return total
