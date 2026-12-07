# EVAL_001 — mathematical complexity pilot

Human testing deferred by owner; no learning claims. Predictions: log form helps three scaling problems, hurts two sums, ties one neutral. Inputs are preencoded, constants supplied, native-format outputs accepted. Each expression-tree arithmetic or transcendental operation counts once; this does not equate their cognitive costs. Both forms may simplify equally. See benchmarks/hand_complexity.py and actual CI run 47774186522.

| Problem | Ordinary expression | QNNS log magnitude | Ordinary count | QNNS count | Decoded answer |
|---|---|---|---:|---:|---:|
| H2/D2 idealized harmonic isotope shift, mass ratio m=2, same stiffness | sqrt(1/m) | -0.5 ln(m) | 2 | 1 | 0.70710678 |
| LJ equilibrium in sigma units | 2^(1/6) | ln(2)/6 | 2 | 1 | 1.12246205 |
| Coulomb energy ratio, both charges doubled and distance halved | 2^3 | 3 ln(2) | 1 | 1 | 8 |
| Three same-sign energies with magnitudes 2,3,5 | a+b+c | ln(exp(A)+exp(B)+exp(C)) | 2 | 6 | 10 |
| Sum of quadrature amplitudes 3 and 4i, magnitude only | sqrt(x^2+y^2) | 0.5 ln(exp(2X)+exp(2Y)) | 4 | 7 | 5 |
| Constant scaling 3*3 | k*x | K+X | 1 | 1 | 9 |
| Total | | | 12 | 17 | |

Uppercase inputs denote natural logarithms of positive dimensionless ratios. For negative same-sign energies attach the negative sign to both outputs; this table compares magnitudes. The isotope approximation neglects isotope-dependent stiffness and anharmonicity. The interference example compares magnitude only, not phase or general wave addition.

The CI output agrees within 1.8e-15 absolute error. Two predicted wins, two losses, two ties. If the ordinary exponent 1/6 is supplied as a constant, LJ is a tie in operation count; if numerical conventional output is required, QNNS needs an additional exponential. If starting with ordinary inputs, encoding is additional work. These counts are expression-specific, not optimality proofs. No evidence yet that learners benefit.

## Next mathematical evaluation
Compare equal simplification of repeated scaling, count basic and transcendental operations separately, include common-format input/output conversions and expression length. For molecular examples compare against the same effective-model equations, not experimentally observed folding unless a validated dataset and model are available.
