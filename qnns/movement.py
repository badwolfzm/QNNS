"""Float64 effective mechanics. QNNS only at explicit display boundaries."""
import math
from .potential import pair_values,display

def signed(x):
    return display(x)

def real(q):
    return 0.0 if q.zero else math.exp(q.a)*math.cos(q.phase)

def mechanics_float(positions,pairs,bonds=()):
    """Pairs (i,j,sigma,epsilon); bonds (i,j,r0,k). Caller supplies exclusions."""
    p=tuple(tuple(float(v) for v in x) for x in positions)
    if any(len(x)!=3 or not all(math.isfinite(v) for v in x) for x in p):
        raise ValueError("finite 3D positions required")
    forces=[[0.0]*3 for _ in p]
    energies=[]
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
                e,f=pair_values(r,s,k)
            else:
                delta=r-s
                e,f=.5*k*delta**2,-k*delta
            energies.append(e)
            for axis in range(3):
                component=f*(d[axis]/r)
                forces[i][axis]+=component
                forces[j][axis]-=component
    total=math.fsum(energies)
    if not math.isfinite(total) or any(not math.isfinite(v) for row in forces for v in row):
        raise OverflowError("nonfinite mechanics result")
    return total,forces

def mechanics(positions,pairs,bonds=()):
    """Legacy display wrapper; no Q arithmetic during calculation."""
    e,f=mechanics_float(positions,pairs,bonds)
    return display(e),[[display(v) for v in row] for row in f]

def relax_step_float(positions,pairs,bonds=(),step=.01,max_trials=30):
    """Backtracking energy minimization, not physical time evolution."""
    if not math.isfinite(step) or step<=0 or max_trials<1:
        raise ValueError("invalid step")
    p=tuple(tuple(float(v) for v in x) for x in positions)
    pairs,bonds=tuple(pairs),tuple(bonds)
    old,direction=mechanics_float(p,pairs,bonds)
    for _ in range(max_trials):
        trial=tuple(tuple(x+step*v for x,v in zip(row,dr))
                    for row,dr in zip(p,direction))
        try:
            value,_=mechanics_float(trial,pairs,bonds)
        except (ValueError,OverflowError):
            step*=.5
            continue
        if value<old:
            return trial,value,step
        step*=.5
    return p,old,0.0

def relax_step(positions,pairs,bonds=(),step=.01,max_trials=30):
    p,e,h=relax_step_float(positions,pairs,bonds,step,max_trials)
    return p,display(e),h
