# Does Unruh Radiation Generate Inertia?

Henry Arellano-Peña · Version 4.1 · 16 December 2026

*Momentum uncertainty, horizon distance and the Planck mass*  
*A TCGS–SEQUENTION analysis*

[Read the paper](Unruh_Radiation_and_Inertia_v4_1.pdf) · [Numerical supplement](Unruh_Radiation_and_Inertia_v4_Numerics.zip) · [Verification guide](NUMERICS.md)

Which information about an accelerated system is sufficient to predict its mass and its mechanical response? This paper examines the proposed conversion of momentum uncertainty into a directed impulse. It derives a sharp localization bound, tests whether the same inputs can distinguish two binding states, and specifies how to test a common mechanical response across carriers.

## Version 4.1

The [40-page article](Unruh_Radiation_and_Inertia_v4_1.pdf) contains 101 numbered equations and 32 references. Version 4.1 retains the verified Version 4 calculations. The archive keeps its original filename and SHA-256 digest so that it can be checked against page 38 of the paper.

The [baseline calculation archive](https://github.com/hyrucanji77/TCGS-SEQUENTION-protocol/tree/0f9fcbe59afbe63634e466fe6d19607fb025bf0e/papers/unruh_radiation_and_inertia) contains the unchanged baseline files `verify.py` and `verification_output.txt`. The additional calculations for Version 4.1 are in `verify_constitutive.py` and `constitutive_output.txt` in this repository. The table of source passages links to Mike McCulloch’s video. The [timestamped transcript](Sources/Unruh_radiation.txt) preserves the original spelling and timestamps for source checking. The transcript and supporting articles retain their respective rights and licenses.

The article links the energy-balance discussion in Section 9.1 to Section 9.5 and identifies the editions cited in the bibliography.

## Constitutive analysis

Section 3.4 specifies which observations a proposed reduction of the Extrinsic Constitutive Law can use. Section 5.1 tests how the proposed microscopic scale transforms. Section 10.2 derives a lower bound for the mass error on a separated and a bound preparation. Appendix A.3 applies one normalization to two binding transitions. Sections 10.4 and 11.1 test how many independent quantities a joint prediction of mass and response requires. Section 12.4 gives a simultaneous statistical test for a nonzero shared response with bounded deviations.

## Equation references

All 101 numbered equations use consecutive numbers in manuscript order. [equation_numbers.csv](equation_numbers.csv) gives the corresponding Version 3 and Version 4.1 numbers, including the formerly lettered equations. Citations to other papers follow their own numbering.

| Result | Version 4.1 |
|---|---|
| Theorem 1, sufficiency of a record and sharp worst-case error | (14)–(16) |
| Constitutive scale and mass ratios | (34)–(35) |
| Two-horizon comparison and energy balance | (68)–(71) |
| Binding-energy constraint and Theorem 2 | (75)–(78) |
| Mechanical response and its derivative | (84)–(85) |
| Electromagnetic self-force | (88) |
| Shared direction and simultaneous decision in Theorem 3 | (95)–(98) |

## Source record

Mike McCulloch, [*Unruh Radiation Makes Mass*](https://www.youtube.com/watch?v=t88Ffa1RqPA), Mike McCulloch YouTube channel, 16 December 2026, 8 min 54 s. Reference [1] cites this presentation. Its YouTube transcript has 66 timestamped entries from 0:07 to 8:37. The equations in the article reconstruct the argument from the sequence of claims. The captions contain transcription errors in several technical terms.

| Table 1 | Passage |
|---|---|
| [0:38–2:47](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=38s) | Acceleration and the rear horizon |
| [2:48–3:43](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=168s) | Magnitude of the thermal effect |
| [3:43–4:42](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=223s) | From momentum spread to impulse |
| [4:42–5:44](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=282s) | Half a Planck length and the assigned duration |
| [5:51–6:59](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=351s) | Horizon distance and the assigned position spread |
| [6:59–8:37](https://www.youtube.com/watch?v=t88Ffa1RqPA&t=419s) | Inertial response and the Planck mass |

The comparison of pressure coefficients in Section 9.1 follows the [Giné and McCulloch manuscript](https://ayuba.fr/pdf/gine2016.pdf#page=4), pp. 4–5. The two-horizon expression in Section 9.4 uses the [2023 lecture](https://pure.plymouth.ac.uk/ws/portalfiles/portal/42928922/2023-Feb-TAMDAS_OOM_QI_PRESENTATION_FEB_2023.pdf#page=37). Section 9.5 cites the equation numbering and signs of [arXiv:1610.06787v1](https://arxiv.org/pdf/1610.06787v1#page=5).

## Reproduce the calculations

[NUMERICS.md](NUMERICS.md) describes the checks and the independent linear program for the minimax error. It also explains how to verify the confidence ellipsoid example in Section 12.4. All four code and output files in the companion numerical archive are included directly in this project. The [numerical ZIP](Unruh_Radiation_and_Inertia_v4_Numerics.zip) contains the same files with a standalone guide. Its SHA-256 is `68df200bbd962870fc1c8c473a4375056ca2386b97860a816ad17224dd07f454`. The pinned script uses the original equation numbers in its comments. Its reference to Eq. (70) corresponds to Eq. (84) here.

Run the following commands in this directory with Python 3. The reference run used Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0.

```sh
python -m pip install -r requirements.txt
python verify.py
python verify_constitutive.py
```

[verify.py](verify.py) works offline once the dependencies are installed. It evaluates the SI acceleration and pressure scales, the momentum translations, the Gaussian tail, the Airy moments, the LEP radii, the two historical pressure coefficients and the frequency response. For Table 5 the script normalizes the truncated Airy state by quadrature, adds the separated cosine profile and solves the second-moment constraint before rescaling to the physical mean.

[verification_output.txt](verification_output.txt) records a successful run. Compare numerical values at the precision of the printed tables. The last digits can vary between numerical libraries. The script generates theoretical comparisons and uses no experimental data.

[verify_constitutive.py](verify_constitutive.py) checks scale transport, the binding constraint and Table 6, possible signed forces at fixed rates, the cosmic terms, the signs of the energy balance, the response derivatives, the electromagnetic power balance, and the joint signal and proportionality test. It includes controls with and without a shared signal. [constitutive_output.txt](constitutive_output.txt) records a successful run. Both scripts use mathematical examples and run offline. Leave Python assertions enabled.

## File integrity

Run `sha256sum -c SHA256SUMS` to verify the four numerical files or `sha256sum -c RELEASE_SHA256SUMS` to verify all release files listed in the repository manifest. The SHA-256 digests below refer to the numerical files. The first two also match the pinned repository files.

| File | SHA-256 |
|---|---|
| `verify.py` | `3e11085674d149bcbea2df53788a96ea45bd47ba25bc534cab12e85d2317c0b4` |
| `verification_output.txt` | `3b2ac05e62dfaa5b47aa50fc27741f66d0a37ada8f2c5867390f231081864cba` |
| `verify_constitutive.py` | `309b7929a09f8d58499ef8498cdb573338aef6d73d2b2788a38c7695c5fcd1ad` |
| `constitutive_output.txt` | `d1a6b9638fd4423492c2eaf11e8541b9f7623e929909345429c0cdba0396ef7c` |

## Supporting articles

The seven supporting papers in [References](References/) retain their own licenses. The bibliography in the article links the remaining scholarly sources and records.

| Reference | File | Version or date |
|---|---|---|
| [7] | [TCGS_Foundations_v2.pdf](References/TCGS_Foundations_v2.pdf) | Version 2, 11 August 2026 |
| [8] | [Mass_Inertia_and_Weight.pdf](References/Mass_Inertia_and_Weight.pdf) | 4 May 2026 |
| [9] | [Common_Source_Inertial_Bridges_v13.pdf](References/Common_Source_Inertial_Bridges_v13.pdf) | Version 13, 13 December 2026 |
| [10] | [Quantized_Inertia_Audit_v13.pdf](References/Quantized_Inertia_Audit_v13.pdf) | Version 13, 13 December 2026 |
| [14] | [Energy_as_Functional.pdf](References/Energy_as_Functional.pdf) | 20 August 2026 |
| [15] | [Planck_Scale_Dimensional_Reduction.pdf](References/Planck_Scale_Dimensional_Reduction.pdf) | 2 September 2026 |
| [26] | [Singular_Set_Mediated_Readability.pdf](References/Singular_Set_Mediated_Readability.pdf) | 24 July 2026 |

## Public access to the cited editions

The dates below refer to the manuscripts. A catalogue or landing page may carry the date or subtitle of an earlier deposit.

| Reference | Edition | Public access |
|---|---|---|
| [9] | Version 13, 13 December 2026, 45 pages | [Full text](https://www.researchgate.net/profile/Henry-Arellano-Pena/publication/413543816_Non-Exhaustive_Common-Source_Inertial_Bridges_in_TCGS-SEQUENTION_Identifiable_Low-Rank_Images_Anchored_Coordinates_and_Lossy_Cross-Channel_Tests/links/6b1f55ee4e3ae30f3c0a6838/Non-Exhaustive-Common-Source-Inertial-Bridges-in-TCGS-SEQUENTION-Identifiable-Low-Rank-Images-Anchored-Coordinates-and-Lossy-Cross-Channel-Tests.pdf) · [ResearchGate record](https://www.researchgate.net/publication/413543816_Non-Exhaustive_Common-Source_Inertial_Bridges_in_TCGS-SEQUENTION_Identifiable_Low-Rank_Images_Anchored_Coordinates_and_Lossy_Cross-Channel_Tests) |
| [10] | Version 13, 13 December 2026, 62 pages | [Public PDF at commit ebb2940aa8b8](https://github.com/hyrucanji77/quantized-inertia-audit-TCGS-SEQUENTION/blob/ebb2940aa8b8547cbe56be2fdbfb762842a3c56a/papers/Quantized_Inertia_Audit_v13.pdf) |
| [14] | 20 August 2026, 40 pages | [PhilArchive history](https://philpapers.org/versions/AREEAF) · [Dated full text](https://www.researchgate.net/profile/Henry-Arellano-Pena/publication/399828330_Energy_as_Functional_Not_Substance_The_Ontological_Status_of_Energy_in_Timeless_Projection_Ontology_with_Empirical_Validation_from_Ecological_Dynamics_V2/links/6a87d5330dd6e90404deafe6/Energy-as-Functional-Not-Substance-The-Ontological-Status-of-Energy-in-Timeless-Projection-Ontology-with-Empirical-Validation-from-Ecological-Dynamics-V2.pdf) |
| [15] | 2 September 2026, 51 pages | [10.13140/RG.2.2.31841.06247](https://doi.org/10.13140/RG.2.2.31841.06247) |

## Suggested citation

Arellano-Peña, H. (2026). *Does Unruh Radiation Generate Inertia? Momentum uncertainty, horizon distance and the Planck mass. A TCGS–SEQUENTION analysis* (Version 4.1, 16 December 2026). [Manuscript](Unruh_Radiation_and_Inertia_v4_1.pdf).

## Attribution

© 2026 Henry Arellano-Peña. The article and verification code are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The source video and its captions retain their own rights and are excluded from that license.
