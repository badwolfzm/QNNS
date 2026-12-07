# Research roadmap

## Binding decision: milestone 0.2

Native log-polar arithmetic is mathematically useful but fails the current dense-compute performance gate. The recorded NumPy comparison shows orders-of-magnitude overhead with comparable numerical error. A reviewer independently reproduced the result and reported a further pure-Python complex comparison (approximately 23x slower for QNNS at n=50); that additional comparison is reviewer-reported, not independently reproduced here.

QNNS is henceforth primarily the mathematical notation, symbolic reasoning and teaching/display layer. Default numerical backends are complex128 for quantum amplitudes and float64 for real-valued effective molecular mechanics. Native log-polar arithmetic remains a reference and experimental backend, with adoption in specialized workloads contingent on matched benchmarks (including accuracy, time, dynamic range and conversion costs). Symbolic simplification is representation-independent. Do not infer computational superiority from harmonic grouping.

This decision does not discard the base-e notation, quantum-space research, or formal proofs. It does not establish a human learning advantage either. Transported laws establish semantic consistency; native exact addition identities do not certify floating-point implementations.

## Freeze and acceptance criteria

Freeze new physics features and milestones 0.3–1.0 until the architecture is enforced and evaluated. Existing handfold, peptide, potential and movement modules are retained as experimental examples, not a validated protein-folding stack. Potential and movement migration passed Python and Lean CI. Peptide scoring migration is submitted. The native interference module remains an experimental reference; it is not the default quantum numerical backend. The next work is limited to:
1. Define clear notation/backend interfaces and migrate existing numerical examples to ordinary real/complex computation while retaining native QNNS display and reference comparisons.
2. Run benchmarks from checked-in code with equivalent optimization, conventional scalar and vectorized baselines, conversion costs, and reproducible results.
3. Check regression tests and Lean CI, document actual theorem scope and limitations.
4. Human evaluation is explicitly deferred by the project owner. Use expression-tree operation counts, exact symbolic cancellation, expression complexity and numerical agreement as mathematical proxies only; do not claim learning benefit.
5. Review automated benchmark results, numerical limitations and remaining backend interfaces before lifting the freeze.

Do not add physics or claim biological predictive accuracy before an explicit review of these criteria. The central objective is hand-calculable, physically grounded molecular reasoning, not faster dense numerical simulation.

## Retained research milestones (deferred)

0.1 scalar kernel and semantic consistency (baseline CI passed).
0.2 native arithmetic gate: exact addition proofs, floating-point regression, dense evolution comparison; architecture decision recorded above, partial migration verified; symbolic scaling and automated benchmark workflow submitted; full evaluation outstanding.
0.3 dimension checking, natural units, SI translation and unit optimization.
0.4 distance/angle/dihedral geometry and coordinate validation.
0.5 vector/matrix operators and quantum states.
0.6 dynamics, scale-appropriate interaction models.
0.7 nuclear and electronic structure interfaces.
0.8 harmonic spectra, coupled modes and transition validation.
0.9 molecular geometry and conformer ensembles.
1.0 interactive 3D learning and experimental protein-folding benchmarks.

Later milestones are research proposals, not delivery claims. Distinguish exact arithmetic from floating-point behavior, mathematical consistency from physical validity, and notation from backend computation.
