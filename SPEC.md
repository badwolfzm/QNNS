# QNNS 0.1 specification

## Representation
A scalar is either ZERO or (a,theta), where a=ln|z| and theta is a real phase modulo 2π. Decode as exp(a+i theta). ZERO has no phase. Multiplication adds magnitudes and phases; division subtracts them (division by zero is invalid); integer powers multiply both coordinates by the exponent. Conjugation reverses phase. Negation adds π. Addition uses a common scale m=max(a,b): w=exp(a-m+i theta)+exp(b-m+i phi), result=(m+ln|w|,arg w), or ZERO if w=0. Finite precision limits cancellation accuracy.

## Physical units
Baseline Hartree atomic units: electron mass, elementary charge magnitude, reduced Planck constant and Coulomb constant equal one. Distance is Bohr radius, energy Hartree, time hbar/Hartree. Log only dimensionless ratios to declared reference units. SI conversion is external. Distinguish angular frequency from cycles/time. Dimensionless constants cannot be removed by units. Particle counts remain integers; angles are circular, not logarithmic.

## Physical architecture
Represent nuclei by proton/neutron counts, nuclear state and optional deformation parameters. Electrons require quantum states, spin and antisymmetry, not classical trajectories. All four fundamental interactions are conceptually retained: electromagnetic, strong, weak and gravity. Use effective models appropriate to each scale; weak and gravity are usually negligible in chemistry. Nuclear structure and isotopic mass are distinct. Conservation laws depend on the system boundary and physical model.

Geometry uses distances, bond angles and signed dihedrals with atom identity and connectivity. Nonlinear unconstrained N-atom geometry has 3N-6 internal degrees of freedom, linear 3N-5. Local coordinates may be singular or redundant. Folding involves an ensemble and environment, not a unique minimum alone.

## Recursive harmonic principle
A composed structure has a Hamiltonian, energy spectrum and allowed transition strengths. Transition angular frequency = |Ei-Ej|/hbar. In atomic units its log equals the log energy gap. Local stable harmonic motion follows eigenvalues of the mass-weighted Hessian; a two-body oscillator obeys ln omega=(ln k-ln mu)/2. Coupled modes are not independent bonds. Spectra may include continua and nonlinear effects. Photon absorption and electron interactions can excite or dissociate matter, but no universal unique bond-breaking frequency is assumed. Selection rules, thresholds and competing processes matter.

## Validation
Verify scalar algebra against conventional complex arithmetic; separately benchmark precision, runtime, memory and learnability. Formal proofs of arithmetic do not establish physical model accuracy. Compare later geometry and spectra against experimental data; evaluate folding on held-out structures.
