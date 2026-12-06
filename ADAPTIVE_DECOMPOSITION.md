# QNNS adaptive harmonic decomposition (AHD) — theoretical draft

## Scope
Extend HARMONIC_SPACE.md. Represent square-integrable states by countably many QNNS coefficients in an orthonormal basis. Infinite representation is mathematical, not infinite storage. Basis selection, model equations, norms, boundary conditions, units and requested observables are explicit inputs. No universal finite compression or predictive guarantee is claimed.

## Reconstruction
For S=sum_j c_j B_j and finite index set I, orthogonal projection P_I gives squared error sum_{j outside I}|c_j|². With c_j=(a_j,theta_j), each nonzero term is exp(2a_j); logsumexp evaluates the tail magnitude. For a known square-summable sequence, retaining the n largest magnitudes minimizes L2 reconstruction error among n-term subsets of a fixed orthonormal basis (exchange argument). Unknown tails require certified analytic bounds or explicit uncertainty; a finite sampled tail is not a certificate.

## Dynamics-aware selection
For evolution du/dt=F(t,u), a differentiable approximate path v has residual r=dv/dt-F(t,v). If F is Lipschitz in the relevant region with constant L>=0, then ||u(t)-v(t)|| <= exp(Lt)||u(0)-v(0)|| + integral_0^t exp(L(t-s))||r(s)|| ds, by the differential norm inequality and Gronwall. The bound requires a common domain, existence and verified residual bounds. For closed linear quantum evolution with self-adjoint H, use the stronger unitary Duhamel bound with L replaced by zero for the homogeneous propagator. Unbounded operators require domain conditions. Reconstruction error alone is not a dynamics guarantee.

## Algorithm
1. Choose a model and a basis (Fourier for periodic smooth fields; localized wavelets for multiscale features; normal modes near equilibrium; model-specific quantum basis).
2. Estimate or certify coefficient tails and choose initial retained modes.
3. Evolve the projected equations and evaluate omitted-mode forcing (I-P)F(t,v), integrator residual and observable errors.
4. Refine using modes with large residual contribution or certified coupling/error indicators; include weak resonant modes when relevant. For linear models use off-block operator couplings; for nonlinear models evaluate generated modes and aliasing.
5. Coarsen only if projection jumps and accumulated errors fit the tolerance budget. Track norm, charge, energy or other invariants appropriate to the model; monitoring is not proof of conservation.
6. Recompute bounds and iterate. If budget or certification fails, report failure or heuristic status, never silently claim accuracy.

## Recursive composition
Represent subsystems with bases, retained coefficients, coupling operators and error certificates. Compose distinguishable quantum factors with tensors, independent sectors with direct sums; respect particle symmetry and correlations. Localized spatial decomposition may use overlapping patches with partition-of-unity or interface conditions; errors need appropriate frame or stability bounds, not naive orthogonal tail sums. Hierarchical tensor compression is optional and depends on low-rank structure, not guaranteed.

## Precision budget
Define tolerances for representation, time integration, model approximation and target observables separately. A verified Lipschitz observable O satisfies |O(u)-O(v)| <= L_O ||u-v||; discontinuous outcomes need separate analysis. Distinguish mathematical error relative to a model from disagreement with experimental reality. Cost objective: minimize memory, operation count and measured runtime subject to declared tolerances, with exact/estimated status tracked.

## Validation
First reproduce analytic Fourier sums and tail errors; then coupled oscillators including a weak resonant mode; then linear unitary two-state dynamics and nonlinear mode coupling; compare against dense conventional baselines at matched accuracy. Later test molecular normal modes, isotope shifts, conformational ensembles and held-out folding structures. Report runtime, memory, error, convergence and conservation drift. This is an algorithm specification, not an implemented or experimentally validated universal decomposition engine.
