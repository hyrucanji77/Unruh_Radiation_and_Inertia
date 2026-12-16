# Does Unruh Radiation Generate Inertia?

## Numerical supplement for Version 4

Henry Arellano-Peña · 16 December 2026

This archive contains the two verification programs and their reference outputs. They use constructed comparisons and published constants. All calculations run locally after installation. The reference environment used Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0.

## Reproduction

From this directory, run the following commands in a Python environment with assertions enabled.

```sh
python -m pip install -r requirements.txt
python verify.py
python verify_constitutive.py
```

Compare the output with `verification_output.txt` and `constitutive_output.txt` respectively. Last-place differences can arise from the numerical libraries. Each script also checks its results against explicit tolerances. The SHA-256 manifest identifies both scripts and both reference outputs. On systems with GNU Coreutils, run `sha256sum -c SHA256SUMS` to check the distributed bytes before executing the scripts.

## Scope of verification

| Passage in Version 4 | Calculation |
|---|---|
| §§2, 4–9 and Appendix A.1–A.2 | Baseline script. Physical scales, momentum translation, Gaussian tail, Airy moments and fixed-width limit, LEP radii and pressure coefficients. |
| §3.4, Theorem 1 | The supremum formula and an independent finite linear program agree on repeated and nearby records at five sensitivity limits. |
| §§5.1, 10.2 and Appendix A.3 | Scale transport, signed binding deficit, matched and nearly matched records, and prediction of a second energy release. |
| §§7.2, 9.4–9.5 | Directional force interval, pressure integrals with the cosmic term, two-acceleration determinants, energy-balance signs and spectral substitution. |
| §§10.4, 11.1, Theorem 2 | Solve the driven system, compare the compensated derivative with the Jacobian determinant, and check the static limit and common mechanical response. |
| §11.3 | Electromagnetic phase and average power balance. |
| §12.4, Theorem 3 | The real dimension of the shared response, complex projections, gain perturbations, per-channel bounds, statistical controls and the one-dimensional Hotelling limit. |
| §12.4, unequal precision | Evaluate the projected ellipsoid radii and verify the two extremizers on the same Mahalanobis boundary. |

The baseline files `verify.py` and `verification_output.txt` are identical to the files in [commit 0f9fcbe59afb](https://github.com/hyrucanji77/TCGS-SEQUENTION-protocol/tree/0f9fcbe59afbe63634e466fe6d19607fb025bf0e/papers/unruh_radiation_and_inertia). The oscillator comment in that immutable script refers to the former Eq. (70), now Eq. (84). The file `equation_numbers.csv` maps all 101 numbered formulas from Version 3 to Version 4 in manuscript order. Equation numbers quoted from external papers retain the numbering of their sources.

The files `verify_constitutive.py` and `constitutive_output.txt` accompany Version 4 and are outside the scope of that historical Git commit. The article gives the SHA-256 digest of this numerical archive. These tests check mathematical examples and numerical implementations. A measured inertial response would require experimental data and an independent calibration.

© 2026 Henry Arellano-Peña. The verification code and this guide are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
