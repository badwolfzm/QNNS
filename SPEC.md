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

## Symbol-first hand reasoning (exact signed-real subset)

The primary hand notation is symbolic, not decimal log-polar arithmetic. A log magnitude is a finite rational linear combination of prime logs, named log variables and deferred S/D atoms. Positive rational magnitudes have unique integer prime-log coordinates by unique factorization. Rational coefficients represent positive rational powers; arbitrary real magnitudes need additional symbols. Never identify geometric directions with scalar phase. Zero is separate; signs use phase 0 or pi. General complex symbolic interference is not implemented by this subset.

For d=b-a, same-sign addition has magnitude a+S(d), where S(d)=ln(1+exp(d)). Opposite-sign addition with d<0 has magnitude a+D(d), where D(d)=ln(1-exp(d)); the larger magnitude determines sign. For d>0 swap operands, and for d=0 return ZERO. Unknown ordering remains conditional. Deferred D requires its domain condition d<0. Exact rational arguments simplify by rational addition/subtraction and prime factorization. No numerical approximation is used to choose a symbolic branch. Unevaluated expressions are not a complete canonical form for all real functions.

Multiplication/division add/subtract log expressions; integer powers scale them and track sign parity. Numerical evaluation is explicit and optional, with ordinary float64/complex128 as default intensive compute backends. Prime factorization can be expensive; exact expression compactness is not a universal efficiency guarantee.

### Spring example
For positive h,k and initial x0, explicit relaxation x[n+1]=(1-h*k)x[n] has t=ln(h*k). If t<0, log magnitude at step n is X+n D(t), with initial sign unchanged. If t=0, all steps n>=1 are ZERO. If t>0, log magnitude is X+n(t+D(-t)), with initial sign times (-1)^n. For nonzero initial state, t<0 gives smooth decay, 0<t<ln(2) oscillating decay, t=ln(2) constant oscillation, t>ln(2) divergence. Zero initial state stays zero. This is numerical relaxation, not a physical oscillator trajectory.

For k=4 and h=1/10, t=ln(2)-ln(5), D(t)=ln(3)-ln(5). Therefore x[n] has log magnitude X+n(ln(3)-ln(5)), with initial sign retained. This is exact even for large n; evaluation is unnecessary.

The symbol-first module is experimental and regression-tested separately from existing Lean exact scalar proofs. Its rewrite implementation is not yet formally verified. New physics remains deferred while symbolic semantics are evaluated. No human learning benefit is established.
