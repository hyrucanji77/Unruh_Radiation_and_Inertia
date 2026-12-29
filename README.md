# Does Unruh Radiation Generate Inertia?

Henry Arellano-Peña · Version 4.5.2 · 29 December 2026

*Momentum uncertainty, horizon distance and the Planck mass*  
*A TCGS–SEQUENTION analysis*

[Read the paper](Unruh_Radiation_and_Inertia_v4_5_2.pdf) · [Numerical supplement](Unruh_Radiation_and_Inertia_v4_4_Numerics.zip) · [Reproduction guide](NUMERICS.md) · [Supporting papers](#supporting-articles)

Which information about an accelerated system is sufficient to predict its mass and its mechanical response? This paper examines the proposed conversion of momentum uncertainty into a directed impulse. It derives a sharp localization bound, tests whether the same inputs can distinguish two binding states, and specifies how to test a common mechanical response across carriers.

## Reproduce Version 4.5.2

The paper identifies the [numerical archive](Unruh_Radiation_and_Inertia_v4_4_Numerics.zip) on page 54. Its original filename contains `v4_4` because Version 4.5.2 uses the same three programs and reference outputs. The archive retains the exact bytes cited in the paper.

| Program | Reference output | Main checks |
|---|---|---|
| [verify.py](verify.py) | [verification_output.txt](verification_output.txt) | Acceleration and pressure scales, impulse, localization and frequency response |
| [verify_constitutive.py](verify_constitutive.py) | [constitutive_output.txt](constitutive_output.txt) | Mass, response, binding and statistical decision tests |
| [verify_domains.py](verify_domains.py) | [domains_output.txt](domains_output.txt) | Interface geometry, strain and the two-domain prediction in Appendix C |

See [Reproduce the calculations](#reproduce-the-calculations) for the commands and [File integrity](#file-integrity) for the checksums.

## Operational time and force

Section 3.3 (p. 7) distinguishes an invariant clock reading from the local Lorentzian sign and the agreement of different clocks on a common metric. The Rindler metric supplies proper time for the detector calculation. A separate physical argument is needed to identify the interval between momentum transfers. Reference [46] links to [the clock study](References/TCGS_Operational_Clock_Sign_v4_3.pdf), particularly Proposition 1 and Sections 7.1 and 12.3.

The introduction connects Appendix C to the binding test in Eq. (76). Section 13.2 explains what a calculation of a signed force must establish beyond the [detector energy balance](https://doi.org/10.1103/xgv5-9ykl) in reference [45].

## Does a causal horizon force a field node?

Section 7.5 (pp. 20–21) compares McCulloch’s [June 2015 post](https://physicsfromtheedge.blogspot.com/2015/06/what-you-can-see-is-what-you-get.html), his [clarification](https://physicsfromtheedge.blogspot.com/2015/06/what-you-can-see-is-what-you-get.html?showComment=1433676377103) and the [2014 cosmological argument](https://doi.org/10.3390/galaxies2010081) with the criteria of [Observer-relative horizons and constitutive accessibility](References/Observer_Relative_Horizons_v3_3_1.pdf) in Sections 3.3–3.5 and 4.2–4.3. The wave and vacuum calculations are analytical. They separate a bound on reception from the extra physics needed for a field node, a spectral filter or an inertial force. Section 9.4 checks the cosmic length identification.

## The two-domain prediction

Appendix C of the article (pp. 45–53) applies one candidate scale rule to a pair of equal domains and to each isolated body. Equation (102) pulls back a fiber-integrated source field. Equation (103) minimizes the interface cost over preparations admitted by the same fixed source. The geometry and the registration are explicit hypotheses.

For an independently specified ratio of mutual to exterior wall costs, Eq. (111) predicts the release from the reversible strain curvature K of one isolated body. At equal cost the prediction is E_b/K = 0.07984818253. The prediction uses neither a measured binding energy nor a constituent mass. Measuring the bound shape instead gives a consistency test. Equation (113) gives an upper bound when the isolated ball is realized and the source restricts the other minima.

Equations (114) and (115) give a second test from the mass–radius slope or two isolated masses. At constant mean density, equal wall costs would imply a release of 3.327% of the starting rest energy. Equation (116) excludes a resolved homogeneous body as one spherical domain under this registration. The nuclear and elastic comparisons are benchmarks. Identifying a physical pair that satisfies all hypotheses remains open.

At fixed projection an admissible rotation of the pair preserves its energy. For an axis tilted through ϑ from the registered section, the projected cap centers are separated by τ R_b cos ϑ. At a right angle the column profiles coincide. The preparation must specify an axis to predict a side-by-side arrangement. The minimum width of a resolved projected pair remains 2 R_b regardless of tilt. See Appendix C.6 and C.8, pp. 50 and 52.

In the domain calculation and its output, `a/R` corresponds to R_b/R in Table 9, and the dimensionless cap offsets `x` and `x_min` correspond to χ. The Shadow position in Eq. (102) retains the symbol x.

The [pinned calculation files](https://github.com/hyrucanji77/Unruh_Radiation_and_Inertia/tree/cfe80b145810553dff9ea38d04ef607053a12edc) include [verify_domains.py](verify_domains.py), [its reference output](domains_output.txt) and [the cited geometry manuscript](References/Geometry_Companion_V10_16.pdf). The script minimizes the cap cost, integrates the surfaces, checks strain curvature by independent methods and compares the three- and four-dimensional results in Table 9. The final block reports external comparisons separately.

## Constitutive analysis

Sections 3.4 and 5.1 specify what one mass rule can use across carriers. A change of drive that preserves the declared closed state must preserve the mass scale. A change in the subsystem boundary or its internal preparation may change the mass. Section 10.2 evaluates each isolated body within its own system boundary, using the same convention for both bodies and taking their mutual interaction energy to zero in the separated limit. The examples in Table 8 use constructed inputs. Appendix C gives a specific candidate for the restricted two-domain sector.

Appendix A includes the simultaneous decision for uncertain gains, separate tests for fixed gains, unequal precision in orthogonal subspaces and power calculations. The extended verification program checks the unequal-precision thresholds by noncentral chi-square quantiles and independent Gaussian integration.

## Equation references

Version 4.5.2 contains 116 numbered equations. The [numbering guide](equation_numbers.csv) maps older equation labels in the verification code to the first 101 equations. For example, the oscillator comment in `verify.py` refers to Eq. (70), now Eq. (84). Appendix C adds Eqs. (102)–(116).

| Result | Version 4.5.2 |
|---|---|
| Theorem 1, sufficiency of a record and sharp worst-case error | (14)–(16) |
| Constitutive scale and mass ratios | (34)–(35) |
| Two-horizon comparison and energy balance | (68)–(71) |
| Binding-energy constraint and Theorem 2 | (75)–(78) |
| Mechanical response and its derivative | (84)–(85) |
| Electromagnetic self-force | (88) |
| Shared direction and simultaneous decision in Theorem 3 | (95)–(98) |
| Registration, interface rule and endpoint comparison | (102)–(107) |
| Reversible deformation and predicted release | (108)–(111) |
| Second variation and a bound for restricted preparations | (112)–(113) |
| Size tests and projected density | (114)–(116) |

## Source record

Mike McCulloch, [*Unruh Radiation Makes Mass*](https://www.youtube.com/watch?v=t88Ffa1RqPA), Mike McCulloch YouTube channel, 16 December 2026, 8 min 54 s. Reference [1] cites this presentation. Its YouTube transcript has 66 timestamped entries from 0:07 to 8:37. The equations in the article reconstruct the argument from the sequence of claims. The captions contain transcription errors in several technical terms.

The caption at [6:59](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=419s) could suggest half the Planck mass. Equation (6) uses the full Planck mass shown at [7:05](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=425s) and [8:01](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=481s), consistent with the expression at [5:44](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=344s) after substituting the acceleration length.

| Table 2 | Passage |
|---|---|
| [0:38–2:47](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=38s) | Acceleration and the rear horizon |
| [2:48–3:43](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=168s) | Magnitude of the thermal effect |
| [3:43–4:42](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=223s) | From momentum spread to impulse |
| [4:42–5:44](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=282s) | Half a Planck length and the assigned duration |
| [5:51–6:59](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=351s) | Horizon distance and the assigned position spread |
| [6:59–8:37](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=419s) | Inertial response and the Planck mass |

The comparison of pressure coefficients in Section 9.1 follows the [Giné and McCulloch manuscript](https://ayuba.fr/pdf/gine2016.pdf#page=4), pp. 4–5. The two-horizon expression in Section 9.4 uses the [2023 lecture](https://pure.plymouth.ac.uk/ws/portalfiles/portal/42928922/2023-Feb-TAMDAS_OOM_QI_PRESENTATION_FEB_2023.pdf#page=37). Section 9.5 cites the equation numbering and signs of [arXiv:1610.06787v1](https://arxiv.org/pdf/1610.06787v1#page=5).

## Reproduce the calculations

The [reproduction guide](NUMERICS.md) describes the tests and their numerical tolerances. The [baseline files](https://github.com/hyrucanji77/TCGS-SEQUENTION-protocol/tree/0f9fcbe59afbe63634e466fe6d19607fb025bf0e/papers/unruh_radiation_and_inertia), [constitutive calculations](https://github.com/hyrucanji77/Unruh_Radiation_and_Inertia/tree/db7721e66ba29109c6a544dc936c3ed60e29e233) and [domain calculations](https://github.com/hyrucanji77/Unruh_Radiation_and_Inertia/tree/cfe80b145810553dff9ea38d04ef607053a12edc) remain available at the commits cited on page 54.

Run the following commands in this directory with Python 3. The reference run used Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0.

```sh
python -m pip install -r requirements.txt
python verify.py
python verify_constitutive.py
python verify_domains.py
```

[verify.py](verify.py) works offline once the dependencies are installed. It evaluates the SI acceleration and pressure scales, the momentum translations, the Gaussian tail, the Airy moments, the LEP radii, the two historical pressure coefficients and the frequency response. For Table 7 the script normalizes the truncated Airy state by quadrature, adds the separated cosine profile and solves the second-moment constraint before rescaling to the physical mean.

[verification_output.txt](verification_output.txt) records a successful run. Compare numerical values at the precision of the printed tables. The last digits can vary between numerical libraries. The script generates theoretical comparisons and uses no experimental data.

[verify_constitutive.py](verify_constitutive.py) checks scale transport, the binding constraint and Table 8, possible signed forces at fixed rates, the cosmic terms, the signs of the energy balance, the response derivatives, the electromagnetic power balance, and the joint signal and proportionality test. It includes controls with and without a shared signal. [constitutive_output.txt](constitutive_output.txt) records a successful run. All three scripts run offline with the indicated dependencies installed. Leave Python assertions enabled.

## File integrity

Run `sha256sum -c RELEASE_SHA256SUMS` from the repository root to verify all files except the manifest itself. Run `sha256sum -c SHA256SUMS` to check just the three programs and three reference outputs.

| File | SHA-256 |
|---|---|
| [Paper](Unruh_Radiation_and_Inertia_v4_5_2.pdf) | `383dcb7d5a1ade162a91c885507803a5966795b538ec018b63c46a39faa8d3a8` |
| [Numerical supplement](Unruh_Radiation_and_Inertia_v4_4_Numerics.zip) | `db8b276eb0045d49aa7307145d90b1b4cb28cecaf406e791fdac282911dc7424` |
| `verify.py` | `3e11085674d149bcbea2df53788a96ea45bd47ba25bc534cab12e85d2317c0b4` |
| `verification_output.txt` | `3b2ac05e62dfaa5b47aa50fc27741f66d0a37ada8f2c5867390f231081864cba` |
| `verify_constitutive.py` | `7424dfee68e3203a7ea384a5f20a8b7b7399b2a6a54a4cb11cf70a9c3d59e1bf` |
| `constitutive_output.txt` | `adabfcb879435615e0c175ad06ecca2b4b1f016133377c21fc7ef517dc7bf17a` |
| `verify_domains.py` | `d3dbc7e5ba1309cb827fedad62ddcc2a4f4d4a252b7c0cd89a7e168043eb7513` |
| `domains_output.txt` | `4e1311603634e6ac15596db2d50ebc0090f1d3d2b6a7b4eaa312ec02e041be45` |

## Supporting articles

The ten supporting papers in [References](References/) retain their own licenses. The bibliography in the article links the remaining scholarly sources and records.

| Reference | File | Version or date |
|---|---|---|
| [7] | [TCGS_Foundations_v2.pdf](References/TCGS_Foundations_v2.pdf) | Version 2, 11 August 2026 |
| [8] | [Mass_Inertia_and_Weight.pdf](References/Mass_Inertia_and_Weight.pdf) | 4 May 2026 |
| [9] | [Common_Source_Inertial_Bridges_v13.pdf](References/Common_Source_Inertial_Bridges_v13.pdf) | Version 13, 13 December 2026 |
| [10] | [Quantized_Inertia_Audit_v13.pdf](References/Quantized_Inertia_Audit_v13.pdf) | Version 13, 13 December 2026 |
| [14] | [Energy_as_Functional.pdf](References/Energy_as_Functional.pdf) | 20 August 2026 |
| [15] | [Planck_Scale_Dimensional_Reduction.pdf](References/Planck_Scale_Dimensional_Reduction.pdf) | 2 September 2026 |
| [26] | [Singular_Set_Mediated_Readability.pdf](References/Singular_Set_Mediated_Readability.pdf) | 24 July 2026 |
| [35] | [Geometry_Companion_V10_16.pdf](References/Geometry_Companion_V10_16.pdf) | Version 10.16, 11 December 2026 |
| [44] | [Observer_Relative_Horizons_v3_3_1.pdf](References/Observer_Relative_Horizons_v3_3_1.pdf) | Version 3.3.1, 18 December 2026 |
| [46] | [TCGS_Operational_Clock_Sign_v4_3.pdf](References/TCGS_Operational_Clock_Sign_v4_3.pdf) | Version 4.3, 28 December 2026 |

## Public access to the cited editions

The dates below refer to the manuscripts. A catalogue or landing page may carry the date or subtitle of an earlier deposit.

| Reference | Edition | Public access |
|---|---|---|
| [9] | Version 13, 13 December 2026, 45 pages | [Full text](https://www.researchgate.net/profile/Henry-Arellano-Pena/publication/413543816_Non-Exhaustive_Common-Source_Inertial_Bridges_in_TCGS-SEQUENTION_Identifiable_Low-Rank_Images_Anchored_Coordinates_and_Lossy_Cross-Channel_Tests/links/6b1f55ee4e3ae30f3c0a6838/Non-Exhaustive-Common-Source-Inertial-Bridges-in-TCGS-SEQUENTION-Identifiable-Low-Rank-Images-Anchored-Coordinates-and-Lossy-Cross-Channel-Tests.pdf) · [ResearchGate record](https://www.researchgate.net/publication/413543816_Non-Exhaustive_Common-Source_Inertial_Bridges_in_TCGS-SEQUENTION_Identifiable_Low-Rank_Images_Anchored_Coordinates_and_Lossy_Cross-Channel_Tests) |
| [10] | Version 13, 13 December 2026, 62 pages | [Public PDF at commit ebb2940aa8b8](https://github.com/hyrucanji77/quantized-inertia-audit-TCGS-SEQUENTION/blob/ebb2940aa8b8547cbe56be2fdbfb762842a3c56a/papers/Quantized_Inertia_Audit_v13.pdf) |
| [14] | 20 August 2026, 40 pages | [PhilArchive history](https://philpapers.org/versions/AREEAF) · [Dated full text](https://www.researchgate.net/profile/Henry-Arellano-Pena/publication/399828330_Energy_as_Functional_Not_Substance_The_Ontological_Status_of_Energy_in_Timeless_Projection_Ontology_with_Empirical_Validation_from_Ecological_Dynamics_V2/links/6a87d5330dd6e90404deafe6/Energy-as-Functional-Not-Substance-The-Ontological-Status-of-Energy-in-Timeless-Projection-Ontology-with-Empirical-Validation-from-Ecological-Dynamics-V2.pdf) |
| [15] | 2 September 2026, 51 pages | [10.13140/RG.2.2.31841.06247](https://doi.org/10.13140/RG.2.2.31841.06247) |

## Suggested citation

Arellano-Peña, H. (2026). *Does Unruh Radiation Generate Inertia? Momentum uncertainty, horizon distance and the Planck mass. A TCGS–SEQUENTION analysis*. [Version 4.5.2](Unruh_Radiation_and_Inertia_v4_5_2.pdf). [Verification programs and reference outputs](Unruh_Radiation_and_Inertia_v4_4_Numerics.zip).

## Attribution

© 2026 Henry Arellano-Peña. The article and verification code are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The full license text is in [LICENSE](LICENSE). The video, its captions and the supporting articles retain their respective rights and licenses.
