# Does Unruh Radiation Generate Inertia?

## Reproducing Version 4.5.2

Henry Arellano-Peña · 29 December 2026

The [paper](Unruh_Radiation_and_Inertia_v4_5_2.pdf) identifies the [complete numerical supplement](Unruh_Radiation_and_Inertia_v4_4_Numerics.zip) on page 54. The archive keeps its original filename and guide. The programs, dependencies, six-file checksum manifest and reference outputs here match the archive byte for byte.

The three programs use constructed comparisons and published constants. All calculations run offline after installation. The reference environment used Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0.

## Reproduction

From this directory, run the following commands in a Python environment with assertions enabled.

```sh
python -m pip install -r requirements.txt
python verify.py
python verify_constitutive.py
python verify_domains.py
```

Compare the output with `verification_output.txt`, `constitutive_output.txt` and `domains_output.txt` respectively. Last-place differences can arise from the numerical libraries. Each script also checks its results against explicit tolerances. The SHA-256 manifest identifies all three scripts and their reference outputs. On systems with GNU Coreutils, run `sha256sum -c SHA256SUMS` to check the distributed bytes before executing the scripts.

## Scope of verification

| Passage in Version 4.5.2 | Calculation |
|---|---|
| §§2, 4–9 and Appendix B.1–B.2 | Baseline script. Physical scales, momentum translation, Gaussian tail, Airy moments and fixed-width limit, LEP radii and pressure coefficients. |
| §3.4, Theorem 1 | The supremum formula and an independent finite linear program agree on repeated and nearby records at five sensitivity limits. |
| §§5.1, 10.2 and Appendix B.3 | Scale transport, signed binding deficit, matched and nearly matched records, and prediction of a second energy release. |
| §§7.2, 9.4–9.5 | Directional force interval, pressure integrals with the cosmic term, two-acceleration determinants, energy-balance signs and spectral substitution. |
| §§10.4, 11.1, Theorem 2 | Solve the driven system, compare the compensated derivative with the Jacobian determinant, and check the static limit and common mechanical response. |
| §11.3 | Electromagnetic phase and average power balance. |
| Appendix A.1–A.4, Theorem 3 | The real dimension of the shared response, complex projections, gain perturbations, per-channel bounds, statistical controls and the one-dimensional Hotelling limit. |
| Appendix A.3–A.4, unequal precision | Evaluate the projected ellipsoid radii and verify the two extremizers on the same Mahalanobis boundary. |
| Appendix A.5, fixed gains | Evaluate both decision thresholds and the exact probabilities of a positive decision at three null points and one alternative using noncentral chi-square distributions. |
| Appendix A.6, replication | Compare Hotelling radii under two covariance conventions and enumerate known-variance designs up to the first count giving 90% power for each procedure. |
| Appendix C | Compute the equilibrium caps by minimizing area at fixed volumes. Integrate the isolated strain response and compare it with the second variation. Check the projected mass, the size and slope identities, and separate external scale comparisons. |

Table 1 lists the notation and Table 6 collects the fixed-gain thresholds and pass probabilities. The source passages, microscopic assumptions, pressure scales, physical interpretation, Airy sequence and binding examples are Tables 2–5, 7 and 8 respectively. Table 9 reports the predictions for equal wall costs.

### Reading the two-domain calculation

The prediction uses the prescribed geometry and an isolated work measurement. No observed release or constituent mass enters the calculation of the dimensionless release ratio. The code integrates the cap volumes and areas independently, minimizes the cost over the contact offset, and checks the analytical result in three and four dimensions. Seven weights include the two degenerate endpoints. The finite differences also check the prescribed strain path at fourth order. Floating-point minimizers and fourth derivatives need only agree within the tolerances in the script.

The last block uses 2022 CODATA rest energies and the Corning HPFS data sheet cited in the paper for comparisons. It runs after the predictions. These numbers do not calibrate the rule. No numerical test establishes that a physical sample realizes the modeled domains.

### Reading the examples

Equation (76) converts the mass defect into inverse length units. The script checks the conversion using constructed masses. The Table 8 inputs are hypothetical structural contrasts. No part of this calculation derives the physical scale rule from source data.

For four fixed complex gains, the noise in the eight real coordinates of the mean is isotropic Gaussian with known standard error 0.1. At true shared and residual norms (5, 0.7), the joint ball passes with probability 0.09292 and the two component tests together pass with probability 0.90367. The test must be chosen in advance. Uncertain gains require a calibration that accounts for the uncertainty in the direction.

For the second design in Appendix A.4 the shared and transverse standard errors are 0.3 and 0.1. The fixed-gain tests in Appendix A.5 require a shared norm above 2.51354 and a transverse norm below 0.86247 (rounded). The observation (5, 0.2) passes both tests. The script independently integrates Gaussian ball probabilities to verify both null thresholds and the power under block independence. An arbitrary covariance requires checking the projected covariances before using these formulas.

For the equal-precision design, the observed example (5, 0.2) first passes at 15 replicates when the sample covariance of the mean stays at 0.01 times the identity. It first passes at 11 when the covariance of individual replicate vectors stays at that value. Prospective power uses a different, known per-coordinate standard deviation of 0.4 per replicate. At (5, 0.7), the separate tests reach 90% power at 16 replicates and the joint ball at 52. These are design examples with no measured signal or gain vector.

The baseline files `verify.py` and `verification_output.txt` are identical to the files in [commit 0f9fcbe59afb](https://github.com/hyrucanji77/TCGS-SEQUENTION-protocol/tree/0f9fcbe59afbe63634e466fe6d19607fb025bf0e/papers/unruh_radiation_and_inertia). The oscillator comment in that immutable script refers to the former Eq. (70), now Eq. (84). The [equation numbering guide](equation_numbers.csv) covers Eqs. (1)–(101). Appendix C contains Eqs. (102)–(116). For Table 9, the output label a/R denotes the ratio of the bound cap radius to the isolated radius. The output labels x and x_min denote the dimensionless cap offset.

Page 54 identifies the [constitutive calculations](https://github.com/hyrucanji77/Unruh_Radiation_and_Inertia/tree/db7721e66ba29109c6a544dc936c3ed60e29e233) and the [domain calculations](https://github.com/hyrucanji77/Unruh_Radiation_and_Inertia/tree/cfe80b145810553dff9ea38d04ef607053a12edc). These tests check mathematical examples and numerical implementations. A measured inertial response would require experimental data and an independent calibration.

© 2026 Henry Arellano-Peña. The verification code and this guide are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
