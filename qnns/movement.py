"""Effective 3D mechanics, not quantum dynamics or a calibrated protein force field.
Positions are effective geometry in consistent length units. Force components
and energies use QNNS scalars. Fixed-step physical dynamics is not implemented.
"""
import math
from .scalar import Q
from .potential import lennard_jones, radial_force

def signed(x):
    if not math.isfinite(x):
        raise ValueError("finite value required")
    return Q(math.log(abs(x)), 0 if x>0 else math.pi) if x else Q()

def real(q):
    if q.zero:
        return 0.0
    return math.exp(q.a)*math.cos(q.phase)

def mechanics(positions, pairs, bonds=()):
    """pairs: (i,j,sigma,epsilon); bonds: (i,j,r0,k).
    Bond energy k*(r-r0)^2/2. Nonbonded exclusions are caller supplied.
    """
    p=tuple(tuple(x) for x in positions)
    if any(len(x)!=3 or not all(math.isfinite(v) for v in x) for x in p):
        raise ValueError("finite 3D positions required")
    forces=[[Q() for _ in range(3)] for _ in p]
    total=Q()
    for kind,items in (("pair",pairs),("bond",bonds)):
        seen=set()
        for i,j,s,k in items:
            if not 0<=i<len(p) or not 0<=j<len(p) or i==j:
                raise ValueError("invalid indices")
            key=tuple(sorted((i,j)))
            if key in seen:
                raise ValueError("duplicate interaction")
            seen.add(key)
            if not all(math.isfinite(v) and v>0 for v in (s,k)):
                raise ValueError("positive parameters required")
            d=[a-b for a,b in zip(p[i],p[j])]
            r=math.hypot(*d)
            if r==0 or not math.isfinite(r):
                raise ValueError("singular separation")
            if kind=="pair":
                R=math.log(r)-math.log(s)
                total=total+lennard_jones(R,math.log(k))
                f=radial_force(R,math.log(k))*Q(-math.log(s),0)
            else:
                delta=signed(r-s)
                total=total+Q(math.log(k)-math.log(2),0)*(delta**2)
                f=Q(math.log(k),math.pi)*delta
            for axis in range(3):
                component=f*signed(d[axis]/r)
                forces[i][axis]=forces[i][axis]+component
                forces[j][axis]=forces[j][axis]+(-component)
    return total,forces

def relax_step(positions,pairs,bonds=(),step=.01,max_trials=30):
    """Backtracking descent along force; step is a numerical scale, not time.
    Accept only strict decrease in signed real energy. Geometry translation
    and comparisons use finite floats; no certified rounding bounds.
    """
    if not math.isfinite(step) or step<=0 or max_trials<1:
        raise ValueError("invalid step")
    p=tuple(tuple(x) for x in positions)
    pairs,bonds=tuple(pairs),tuple(bonds)
    e,f=mechanics(p,pairs,bonds)
    old=real(e)
    direction=[[real(q) for q in row] for row in f]
    for _ in range(max_trials):
        trial=tuple(tuple(x+step*v for x,v in zip(row,dr))
                    for row,dr in zip(p,direction))
        try:
            new,_=mechanics(trial,pairs,bonds)
            value=real(new)
        except (ValueError,OverflowError):
            step*=.5
            continue
        if value<old:
            return trial,new,step
        step*=.5
    return p,e,0.0
