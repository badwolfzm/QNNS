"""Exact square-lattice HP exercise, not physical protein folding."""
import math
from collections import defaultdict
from .scalar import Q

def geometry(turns):
    p=[(0,0),(1,0)]
    d=(1,0)
    for t in turns:
        x,y=d
        d={'S':(x,y),'L':(-y,x),'R':(y,-x)}[t]
        q=(p[-1][0]+d[0],p[-1][1]+d[1])
        if q in p:
            return None
        p.append(q)
    return p

def contacts(seq,p):
    return [(i+1,j+1) for i in range(len(seq))
            for j in range(i+2,len(seq))
            if seq[i]==seq[j]=='H' and
            sum(abs(a-b) for a,b in zip(p[i],p[j]))==1]

def score(seq,turns):
    if len(seq)<2 or set(seq)-set('HP') or len(turns)!=len(seq)-2 or set(turns)-set('SLR'):
        raise ValueError('invalid sequence or turns')
    p=geometry(turns)
    if p is None:
        return None
    c=contacts(seq,p)
    k=len(c)
    return dict(turns=turns,positions=p,contacts=c,energy=-k,
                qnns_energy=Q(math.log(k),math.pi) if k else Q())

def solve(seq):
    if not 2<=len(seq)<=12 or set(seq)-set('HP'):
        raise ValueError('use 2–12 H/P residues')
    hist=defaultdict(int)
    best=[]
    minimum=0
    def visit(turns,p,occupied,d):
        nonlocal minimum,best
        if len(p)==len(seq):
            s=score(seq,turns)
            e=s['energy']
            hist[e]+=1
            if e<minimum:
                minimum=e
                best=[]
            if e==minimum:
                best.append(s)
            return
        x,y=d
        for t,nd in [('S',(x,y)),('L',(-y,x)),('R',(y,-x))]:
            q=(p[-1][0]+nd[0],p[-1][1]+nd[1])
            if q not in occupied:
                visit(turns+t,p+[q],occupied|{q},nd)
    visit('',[(0,0),(1,0)],{(0,0),(1,0)},(1,0))
    return dict(sequence=seq,valid_walks=sum(hist.values()),minimum=minimum,
                optimal_count=len(best),histogram=dict(sorted(hist.items())),
                examples=best[:3])
