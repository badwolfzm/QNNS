"""Run from repository root: python -m benchmarks.evolution.
Requires numpy. Compare identical precomputed dense unitary matrices.
Conversion/setup costs are reported separately. No speedup claim.
"""
import gc
import json
import platform
import statistics
import time
import tracemalloc
import numpy as np
from qnns.scalar import Q

def qstep(u, v):
    out = []
    for row in u:
        acc = Q()
        for a, b in zip(row, v):
            acc = acc + a*b
        out.append(acc)
    return out

def measure(fn, repeats=3):
    times = []
    for _ in range(repeats):
        gc.collect()
        t = time.perf_counter()
        result = fn()
        times.append(time.perf_counter()-t)
    tracemalloc.start()
    try:
        fn()
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    return result, statistics.median(times), peak

def run(n, steps=100):
    rng = np.random.default_rng(2026+n)
    a = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    h = (a+a.conj().T)/(2*np.sqrt(n))
    e, v = np.linalg.eigh(h)
    dt = .05
    u = (v*np.exp(-1j*e*dt))@v.conj().T
    x = rng.normal(size=n)+1j*rng.normal(size=n)
    x /= np.linalg.norm(x)
    ref = v@(np.exp(-1j*e*dt*steps)*(v.conj().T@x))
    t=time.perf_counter()
    uq = [[Q.from_complex(z) for z in row] for row in u]
    xq = [Q.from_complex(z) for z in x]
    conversion = time.perf_counter()-t
    def native():
        y=xq
        for _ in range(steps):
            y=qstep(uq,y)
        return y
    def conventional():
        y=x
        for _ in range(steps):
            y=u@y
        return y
    q, qt, qm=measure(native)
    z, nt, nm=measure(conventional)
    q=np.array([s.to_complex() for s in q])
    def metrics(y,t,m):
        return dict(error_l2=float(np.linalg.norm(y-ref)),
                    norm_drift=float(abs(np.linalg.norm(y)-1)),
                    seconds=t, traced_peak_bytes=m)
    return dict(n=n,steps=steps,qnns=metrics(q,qt,qm),
                numpy=metrics(z,nt,nm),ratio=qt/nt,
                qnns_conversion_seconds=conversion,
                numpy_matrix_bytes=u.nbytes+x.nbytes)

if __name__ == "__main__":
    print(json.dumps(dict(python=platform.python_version(),numpy=np.__version__,
                          memory_note="tracemalloc incremental Python allocations only; excludes prebuilt matrices and some native allocations",
                          cases=[run(2),run(50)]),indent=2))
