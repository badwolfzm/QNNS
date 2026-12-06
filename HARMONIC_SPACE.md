# QNNS harmonic space — theoretical draft
Use exact QNNS scalars K and their complex-field translation T throughout. This is a spectral representation, not an assertion that spacetime literally consists of waves.

## Space and time
On a periodic box of side L, spatial basis modes are exp(i k·r), k=2πn/L, n in Z^3. A field is f(r,t)=sum_k c_k(t) exp(i k·r), with QNNS coefficients c_k=(a_k,theta_k) or ZERO. A single traveling mode evolves as theta_k+k·r-omega_k t, with omega determined by a specified physical model. Spatial frequency is a vector, temporal frequency a scalar; no universal dispersion relation is assumed. On unbounded domains use Fourier integrals where justified; curved domains may use Laplace-Beltrami eigenfunctions with declared geometry and boundary conditions. Time remains an evolution parameter unless a separate spacetime transform is explicitly defined.

## Infinite structure
For a square-integrable field on a periodic domain use the Hilbert completion of finite mode vectors, isomorphic to l2(Z^3;K) with norm defined through T. Countably infinite modes are representable mathematically, not stored explicitly. Fields with singularities may require distributions and separate convergence criteria. Multiple fields form direct sums; distinguishable quantum systems use tensor products; variable particle counts use appropriate Fock sectors with symmetry. A recursive structure may be a tree of subsystem descriptions and coupling operators; infinite trees require a well-defined limit. Infinite bodies may require thermodynamic limits or local observable algebras rather than a single global normalizable vector.

## Coupling
For a model equation df/dt=L f+N(f), project onto basis modes to obtain dc_k/dt=sum_j L_kj c_j + N_k(c). A translation-invariant linear operator is diagonal in Fourier space when well-defined. For a quadratic local product, Fourier coefficients satisfy (fg)_k=sum_p f_p g_(k-p), assuming convergence or a finite truncation. Products add log magnitudes and phases; summation retains interference. General interactions need not be local, quadratic, pairwise or diagonal. Quantum evolution of a closed state remains linear in the full state even when effective field or nuclear models are nonlinear. Couplings depend on geometry, time, fields, species and the chosen Hamiltonian; space and time alone do not determine them.

## Decomposition and error
Use orthonormal modes and projection P_N onto a finite retained index set. Parseval gives ||f-P_N f||²=sum_omitted |c_k|² (normalized basis); in QNNS the squared terms are exp(2a_k). This controls representation error, not automatically dynamics or observable error. For f in periodic Sobolev H^s, s>0, a wavenumber cutoff K gives L2 tail <= (1+K²)^(-s/2)||f||_Hs using the corresponding norm. Adaptive retention must account for coupling, conserved quantities, aliasing, resonant weak modes and observable-specific errors. Use wavelets or localized bases for multiscale spatial features, and physical normal modes near equilibria. No universal finite compression of arbitrary infinite structures is possible.

## Validation ladder
1. Exact reconstruction of finite Fourier sums and translation phase shifts.
2. Parseval and analytic tail tests.
3. Quadratic mode coupling and aliasing tests.
4. Coupled oscillators and wave propagation against analytic solutions.
5. Multiscale molecular modes against conventional reference models.
Measure reconstruction and evolution errors separately, runtime, memory and conservation drift. No physical prediction or speed advantage is demonstrated by this specification.
