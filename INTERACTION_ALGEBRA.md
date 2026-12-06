# QNNS composition and interaction algebra — theoretical draft

## Scope
This extends FOUNDATIONS.md. Exact QNNS scalars are isomorphic to complex numbers; all numeric coefficients are encoded in that field with typed reference units. The representation does not derive physical laws. The following is a candidate compositional interface, not a new unified theory or a proof of minimality.

## System
A finite closed-system model is S=(V,psi,H,C), where V is a QNNS Hilbert space, psi a normalized state modulo global phase, H a Hermitian energy operator and C admissibility constraints. For mixed states replace psi with a positive trace-one density operator. Environment, time dependence, basis, units and approximation are explicit model metadata. Infinite-dimensional systems require domains and self-adjointness. Classical nuclear phase space is a separate real geometric model coupled to quantum states when appropriate.

## Composition
For distinguishable independent factors V_AB=V_A tensor V_B, H_AB=H_A tensor I_B + I_A tensor H_B + H_int. Product preparation psi_A tensor psi_B is not a general correlated state. Identical particles require symmetrization/antisymmetrization; direct sums and suitable Fock sectors allow variable particle counts. Interaction operators must preserve physical constraints or map to explicitly permitted sectors. Composition is associative up to canonical tensor identification when the same total coupling terms are retained; dropping cross-couplings changes the model. No universal pairwise decomposition is assumed.

## Candidate interface
COMPOSE (tensor), SECTORS (direct sum), INTERACT (supply model coupling), EVOLVE (time propagator), OBSERVE (measurement/expectation), REDUCE (partial trace or declared effective approximation), SPECTRUM (spectral analysis). These are distinct typed operations, not all scalar primitives. Reduction need not be reversible. A partial trace produces a density operator and generally not a pure state.

## Dynamics and invariants
For fixed Hermitian H, U(t)=exp(-iHt) in atomic units. U is unitary by spectral decomposition; norm and inner products are preserved. Energy expectation is constant for fixed H; an observable A with no explicit time dependence is conserved if [H,A]=0. Time-dependent H requires time-ordered propagation. Open-system evolution may use completely positive trace-preserving maps with explicit assumptions. In an energy eigenbasis nonzero amplitudes (a_j,theta_j) evolve as (a_j,theta_j-E_j t). This simplification does not remove the cost of diagonalization or interference. Constraint preservation requires invariant subspaces or separately verified maps.

## Physical models
Retain electromagnetic, strong, weak and gravitational interactions in the conceptual hierarchy. No exact unified Hamiltonian is supplied; gravity and relativistic quantum fields cannot generally be treated by simply adding four finite matrices. Use declared effective models. Baseline nonrelativistic molecular electronic Hamiltonian in Hartree atomic units for fixed nuclei R: H_e=-1/2 sum_i laplacian_i - sum_iA Z_A/|r_i-R_A| + sum_i<j 1/|r_i-r_j| + sum_A<B Z_A Z_B/|R_A-R_B|. Include electronic antisymmetry. Born-Oppenheimer approximation neglects or approximates nonadiabatic coupling; nuclear dynamics require masses and a potential surface. Nuclear shape, isotope effects, relativistic corrections, radiation and environmental effects enter when appropriate. Weak and gravitational effects generally negligible for ordinary chemistry.

## Geometry and harmonic emergence
Nuclear geometry is encoded in the real QNNS subspace, with distances, angles and signed torsions derived from positions. Potential E(R) from electronic energy or validated effective model; stationary configurations satisfy gradient E=0. At a stable equilibrium, mass-weighted Hessian D=M^(-1/2) Hess(E) M^(-1/2); positive eigenvalues lambda imply omega=sqrt(lambda), ln omega=ln(lambda)/2. Negative eigenvalues indicate unstable directions; rigid zero modes are not vibrations. Anharmonicity and environment matter. Quantum transition frequencies are energy gaps divided by hbar; observability requires nonzero coupling matrix elements and appropriate selection rules. Photon/electron energy transfer can excite or dissociate structures but a unique bond-breaking frequency is not generally defined.

## Molecular space
For a species, use admissible nuclear phase-space coordinates and quantum states in a stated approximation; each numeric coordinate uses QNNS. Quotient isolated shapes by appropriate translations/proper rotations, retain chirality, account for identical-particle permutation symmetry. Species changes use sector transitions; physical states are not closed under arbitrary vector addition. Derived spectra and energies are observables rather than independent coordinates. For folding use environmental ensembles, free energy and kinetic pathways, not only ground-state energy.

## Verification ladder
1. Exact scalar/vector/tensor identities by transport of complex algebra.
2. Finite Hermitian two-state evolution: norm, energy, interference and coupled eigenvalues.
3. Hydrogen electronic spectrum; compare analytic energy gaps.
4. H2 potential, equilibrium distance and vibrational spectra; compare experimental references with stated approximations.
5. Water geometry and coupled modes; isotope shifts and spectral selection rules.
6. Small peptides and held-out conformational ensembles, then protein benchmarks.
At each step record model, reference, error metrics, numerical precision, runtime and memory. Compare ordinary complex arithmetic with QNNS under matched tolerance. Formal algebra proofs do not establish physical predictive accuracy. This document provides proof sketches, not machine-checked proofs or simulation results.
