# Identifiability before recruitment: an EEG–MRI timing audit and design study of human slow-wave sleep

Vinicius Buri Lux · LuxVerso Research Initiative · [ORCID 0009-0000-6006-1516](https://orcid.org/0009-0000-6006-1516)

*Preprint · 25 December 2026 · No new acquisition*

## Abstract

A proposed direct magnetic-field signal from neuronal currents during human slow waves would be small, tightly timed to EEG, and difficult to separate from physiology in MRI phase. We examined what an existing simultaneous sleep EEG–MRI dataset can resolve before collecting new data. We reconstructed a timing index for 234 sleep runs from 16 participants in OpenNeuro ds005127 v2.0.3. The metadata screen classified 80,214 volumes in 157 runs as eligible for a future analysis. These are not independent observations, a phase-effect estimate, or a replication. A slice-timed exploratory probe in two runs peaked at zero lag in one and at +0.5 s in the other. It did not test the proposed spatial source model. Participant-level simulations showed how precision and residual bias change recruitment estimates in a candidate multi-echo design. In the central scenario, the smallest simulated recruitment count for 80% equivalence power at a true zero effect rose from 40 to 76 when a hypothetical 3 pT residual-bias bound was applied. More participants could not separate a neuronal component from a physiological source with the same observable signature. These results provide a timing audit and an experimental design constraint; they neither confirm nor refute a neuronal contribution to MRI phase.

## 1. Question

The [published conjecture][1] proposes that the field from neuronal currents during human NREM slow waves shifts MRI phase directly. The predicted sign, spatial pattern, timing, and echo-time dependence matter. An association with EEG alone cannot establish the source of a phase shift. Motion, flow, respiration, and other physiological effects may themselves be linked to slow waves. We therefore separated three questions: Can archived runs be aligned? Does a simple association peak consistently at zero lag in two examples? What would an independent acquisition need to distinguish candidate sources?

## 2. Data and methods

**Dataset and frozen scope.** We used *AMRI 16-N-0031 sleep1*, OpenNeuro ds005127 v2.0.3 [[2]][2], with acquisition context from Moehlman et al. [[3]][3] and timing notes from the dataset FAQ [[4]][4]. The metadata audit and the two-run phase probe answer different questions. The former only determines whether recorded files can support a future test. The latter compares five shifts using a frontal EEG proxy in two runs, not a fitted neuronal field. No whole-archive phase effect was estimated.

### 2.1 Metadata alignment and eligibility

We enumerated `task-sleep` runs at the [pinned OpenNeuro snapshot][8] and matched MRI and EEG by dataset run identifier. We read NIfTI headers, raw and corrected EEG marker/header metadata, and staging files. Where present, complex and magnitude images had to agree in spatial dimensions and repetition time (TR = 3 s, 50 slices, TE = 36 ms). When volume counts differed, only the common prefix could qualify. A marker is on the run's pulse lattice if its residual about the nearest 3 s slot is within 20 ms. Terminal, duplicate, or missing pulses did not shift later pairings. EEG intervals with unobserved, synthetic, truncated, or interrupted signal were not eligible. For recorded buffer events, putative 10 s clock jumps were accepted only if at least 99% of actual raw triggers then matched corrected triggers within 20 ms. A repaired or sensitivity-only clock did not qualify for the primary metadata criterion below.

The first observed pulse defined the candidate origin. The staging-derived `MRIon` edge was used as corroboration after accounting for the documented approximately 30 s convention, not as an independent scanner clock. Sleep scoring was tied to the EEG clock and checked against the recorded epoch times. The whole slice-phase acquisition window, 3.5–2,979.5 ms after the raw pulse, had to fall in N2/N3. To count as eligible, the volume additionally needed complex MRI, usable corrected EEG with its observed pulse matching raw EEG within 20 ms, and a pulse origin corroborated by the scoring edge. As a separate sensitivity check, an independent cardiorespiratory recording anchored 408 observed volumes in one late-start run; the 809 earlier volumes had no recorded EEG. Omitting this sensitivity check leaves the 80,214-volume eligibility count, the 157 contributing runs, and all 16 calibration fractions unchanged. The case-only reproduction supplement uses this simpler path. For most runs, actual scanner logs on the EEG clock were unavailable.

### 2.2 Two-run exploratory timing probe

**Selection.** This was a feasible pilot, not sampling for inference. The original work listed the 30 smallest compressed complex `task-sleep` images among runs with a corresponding scoring file and corrected EEG signal, audited their staging metadata, then chose two short runs from different participants before computing the phase correlations. Those runs were `sub-00047`, session 2, acquisition `20160630T0600` (A) and `sub-00056`, session 2, acquisition `20160921T2336` (B). Each had 108 volumes, 109 raw `R128` pulses approximately 3 s apart, and usable N2/N3 across the tested shifts. The maximum raw-to-corrected trigger differences were 3.8 ms and 2.2 ms. We found no recorded formal ranking or prespecified N2/N3 threshold that uniquely selected these two from the shortlist. The selection was not random, preregistered, or an external replication. The supplement fixes these exact runs rather than presenting the comparison as a rerunnable sampling scheme.

**Signal and controls.** The first 108 observed raw pulses indexed the candidate volume starts. We used the documented slice order (even-numbered slices, then odd), spacing (60 ms), and phase-window midpoint (21.5 ms after each slice start). The corrected EEG proxy averaged F3/Fz/F4 minus the two mastoid-region channels, used a second-order Butterworth band-pass at 0.3–2.5 Hz with forward/backward filtering, and was interpolated at nine evenly spaced offsets within ±16 ms of each slice midpoint; the average was clipped at ±250 µV. Phase was computed from 8 × 8 tiles on the cropped 72 × 96 in-plane complex image relative to the sum of six preceding and six following volumes. A brightness threshold of 0.32 times the 90th percentile of the reference tile magnitudes defined the mask; the script estimates that reference from every eighth volume. We required at least 12 bright tiles per slice and removed a spatial plane per slice and volume. We held the same N2/N3 volumes at all shifts (−3, −0.5, 0, +0.5, +3 s), required at least 24 eligible volumes per slice, and used the median absolute Pearson correlation across eligible slice–tile pairs. Positive shift samples EEG later. These are unsigned descriptive comparisons with no uncertainty test or full physiological correction. This original pilot used its own staging-window rule; do not substitute the later 80,214-volume metadata screen for its sample.

### 2.3 Simulated measurement model

The simulation works in participant-level pT-equivalent coefficients, not synthetic EEG time series or MRI images. It does not fit a human effect or multi-echo noise. For echo time `TEₑ`, define `uₑ = TEₑ / 36 ms`; `p` is phase-encoding polarity (`+1` or `−1`), and `ρ` is the simulated similarity between the primary and measured physiological patterns. The parameter vector is `β = (βₙ, β₀, βₒ, βf)`: predicted encoding-even component, echo-time-independent intercept, encoding-odd component, and separately measured physiological component. The candidate projections have rows:

```text
Primary:        E[Yₑₚ] = βₙuₑ + β₀ + βₒp uₑ + βfρ uₑ
Control:       E[Zₑₚ] = βf √(1 − ρ²) uₑ
```

Stack both projections to form the design `X`. Covariance `C` has `2m` independent blocks (two projections × `m` polarities). Within a block, the echoes are equicorrelated, with `r` the profile's echo correlation and identity indicator `I[e = j]`:

```text
sₑ = √m exp[(TEₑ − 36 ms)/T₂*]
C_block[e,j] = sₑ sⱼ [r + (1 − r) I[e = j]]
V = (Xᵀ C⁻¹ X)⁻¹  when the whitened design has full column rank.
```

The `√m` term shares a fixed time budget over polarities; echoes within one repetition share the stated correlation. We compare echoes `{12,24,36} ms` × polarities `{+1,−1}`, the same echoes at `{+1}` only, and a single echo `{36 ms}` at both polarities. The latter two designs are rank deficient under this four-parameter model; we do not compute joint power for them. When `ρ = 1`, the physiological column becomes identical to the predicted neuronal column, so the rank falls from four to three even with three echoes and two polarities. An exact unmeasured mimic contributes +20 to the first observable coefficient, with true neuronal contribution zero. Its observable law is the same as the neuronal-only +20 scenario.

### 2.4 Generating synthetic participant summaries

Let `fᵢ` be a draw with replacement from the 16 archive-derived eligibility fractions, each participant's eligible volumes divided by that participant's magnitude volumes. These fractions are the only empirical input to the simulation; they contain no estimated MRI effect. A synthetic recruit is retained if `fᵢ ≥ f_min` and an independent uniform draw exceeds or equals the administrative-loss probability `L`. With `f̃` the median of the 16 archive fractions and with both Gaussian terms independent, draw a four-coefficient summary for each retained recruit:

```text
β̂ᵢ = β + bᵢ + σ_ref √(f̃ / fᵢ) εᵢ
bᵢ ∼ N₄(0, diag(σₙ², σ_other², σ_other², σ_other²))
εᵢ ∼ N₄(0, V)
```

**Table 1.** Complete profile settings, with shared settings and scenarios specified below.

| Profile | T₂* (ms) | σ_ref | σₙ | σ_other | Echo r | Physio ρ | Loss L | f_min |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| Favourable | 55 | 5 | 8 | 6 | .35 | .35 | .08 | .10 |
| Central | 42 | 8 | 12 | 10 | .55 | .65 | .15 | .15 |
| Adverse | 35 | 13 | 18 | 16 | .70 | .85 | .25 | .20 |

Noise and between-person standard deviations are simulation parameters on the pT-equivalent coefficient scale. The field-to-phase conversion is Δϕ = γ ΔB TE, with γ = 267,522,187.44 rad s⁻¹ T⁻¹. At 36 ms, 10 pT corresponds to about 0.00552°. No phase array is generated. We ran 5,000 replicates per profile and recruitment count (12 to 400, in increments of four; nested recruited prefixes), with NumPy generator seeds `2331223`, `2331224`, `2331225` in table order. At least eight retained participants were required; runs with fewer counted as inconclusive, rather than disappearing from the probability denominator. The scenario coefficients were `(0,0,0,0)`; `(a,0,0,0)` for `a` in `{5,10,15,20,30}`; intercept-only `(0,20,0,0)`; polarity-odd-only `(0,0,20,0)`; measured physiology-only `(0,0,0,20)`; mixed `(20,0,20,20)`; and the exact-mimic case with observable vector `(20,0,0,0)` but zero true neuronal contribution. Bias sensitivity does not add a random shift; it expands intervals by a specified bound.

For each condition we used participant mean and standard error with Student's *t* intervals (`n_retained − 1` degrees of freedom). The primary component used a 95% interval for support/opposite direction and a 90% interval for equivalence. Other components were evaluated by two-sided tests with Bonferroni α/3, family α = 0.05. We evaluated margins of 5, 10, and 15 pT-equivalent without added bias; at the ±10 pT working margin, we evaluated symmetric interval expansions of 0, 3, and 5 pT-equivalent. Table 3 reports the first recruitment count in the tested grid at which the relevant event occurred in at least 80% of all replicates. Monte Carlo standard error for a reported probability is at most 0.0071 before rounding. Parameters, outputs and their provenance are linked in Section 5.

## 3. Results

**80,214 is an eligibility count, not independent observations and not a replication.** The archive contained 234 runs, 226 with complex MRI. The 80,214 eligible volumes fall within 157 runs from 16 people. Volumes share runs and participants; they do not increase the participant sample size. We did not estimate a phase effect across these volumes. Only the two-run descriptive probe below used human phase values in this reanalysis.

**The exploratory peak was not consistent.** Run A peaked at +0.5 s (median |r| 0.1349) and run B at 0 s (0.1220), only 0.0036 above its +0.5 s value. Motion, flow, respiration, and cardiac effects were not fully controlled. Two runs and an unsigned association provide no test of the source claim.

**Table 2.** Descriptive median absolute correlations in the two original probe runs.

| Run | Median N2/N3 volumes per slice | −3 s | −0.5 s | 0 s | +0.5 s | +3 s |
|:---|---:|---:|---:|---:|---:|---:|
| A | 48 | 0.0977 | 0.1263 | 0.1043 | 0.1349 | 0.0984 |
| B | 65 | 0.0924 | 0.1101 | 0.1220 | 0.1184 | 0.1143 |

**Identification and precision are different.** In the modelled comparisons, the three-echo, two-polarity design had rank four when physiological measurements added distinct information. The one-echo or one-polarity designs had rank three. When a physiological component had the same temporal and spatial projection, echo-time dependence, and polarity behaviour as the hypothesised neuronal component, the corresponding model columns were identical. The data could estimate their sum but not separate their contributions, regardless of sample size. This does not establish that such an artefact occurred in the archive.

**Table 3.** First recruitment count reaching 80% under the stated simulation, not a proposed enrollment target.

| Scenario | Support, true +20 pT, no residual bias | Equivalence, true 0 pT, no residual bias | Support, +20 pT, 3 pT bound | Equivalence, 0 pT, 3 pT bound |
|:---|---:|---:|---:|---:|
| Favourable | 16 | 20 | 32 | 32 |
| Central | 36 | 40 | 68 | 76 |
| Adverse | 124 | 136 | 240 | 264 |

The table gives the smallest recruitment counts on the simulation grid with at least 80% success under the stated scenarios. The 3 pT bound is hypothetical. The counts are not recruitment targets, and more data would not substitute for a control that separates the sources.

## 4. Implications and limits

The next useful step is an independent pilot, not a larger repeat of the existing single-echo acquisition. The pilot needs scanner timing verified on the EEG clock, independently checked slice and echo timing, complex data across echoes and polarities, and a physiological measure or contrast that separates the candidate sources. Field and flow measurements are candidates; their ability to constrain residual bias must be demonstrated. Echo-time scaling and polarity reversal are useful diagnostics under the model. They do not rule out every effect of flow, motion, or slow-wave physiology.

Before a confirmatory acquisition, prespecify the spatial pattern, sign, timing, physiological controls, eligibility rules, and practical equivalence margin. The simulated rule expands each confidence interval by a justified residual-bias bound on both sides. With controls validated, call equivalence only when the expanded 90% interval is strictly inside (−10, +10) pT-equivalent [[5]][5]. Report support for the predicted component only when the expanded 95% interval lies wholly above +10, and a relevant opposite component when it lies wholly below −10. Otherwise, including when the bias bound is missing or source ambiguity is unresolved, report an inconclusive result. Support for the prespecified component is not by itself proof of neuronal origin.

The archive is from one acquisition setting, and the two-run probe was exploratory. The alignment audit does not establish that any prior analysis was misaligned. The simulation depends on the model and on assumptions about noise and retention. No participant was recruited, no human multi-echo effect was measured, and the conjecture remains open. The contribution is a distinction with practical consequences: sampling can improve precision, whereas identification needs an independent measurement or contrast.

## 5. Artifact provenance and reproduction

| Artifact | What it contains | Stable source or reproduction path |
|:---|:---|:---|
| Dataset inputs | Public data and staging/trigger provenance | [OpenNeuro v2.0.3][9] · [dataset DOI][2] · [pinned source snapshot][8] · [dataset FAQ][4] |
| Alignment and probe | Public methods, eligibility count and two-run result; supplementary acquisition / indexing / replay code | [Pinned case note and results][6] · [233-reproducer.zip, download reproduction supplement](https://github.com/viniburilux/conjectures-observatory/raw/5054a75aad79ecc011994eaf925e7f7df0f024e6/reanalises/233-reproducer.zip) |
| Simulation and decisions | Source for the GLS simulation and interval classifier | [Power code][10] · [decision rule code][11] · [dependency pins][12] |
| Simulation parameters | Profiles, scenarios, seeds, designs and sensitivity settings; no per-person calibration rows | [Parameters JSON][13] · derive the calibration locally via the supplement |
| Simulation outputs | Diagnostics, bias-sensitivity grid and first recruitment counts meeting the target | [Rank diagnostics][14] · [full bias grid][15] · [power summary][16] · [checksums][17] |

The present public simulation code expects `participantes.csv`, which is not posted. The case-only supplement contains only code, the two-run input map, and expected output hashes. It reconstructs that CSV locally from the pinned public source, regenerates the eligibility inventory and the simulation outputs, and can optionally replay the two-run probe. No recordings, per-person calibration rows, per-run or per-volume outputs, or other cases are included. We verified the no-anchor route against the original calibration counts, and all six power-output tables and the replay transcript against their exact saved hashes. Use Python 3.10.12, NumPy 2.2.6 and SciPy 1.15.3. From the extracted supplement:

```sh
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1
sha256sum -c SHA256SUMS
python acquire.py inputs
python align.py inputs results
python power.py results
python verify_expected.py results
# Optional: downloads the exact 12 public inputs for the two-run probe.
python replay_pilot.py inputs pilot
python verify_expected.py results --with-probe
```

The source dataset documents NIH protocol 16-N-0031. This work analysed already-public archival material and simulated participant summaries. It involved no new recruitment or scanning. A prospective pilot would require applicable local ethics and MRI safety review.

## References

1. Anthropic. [Magnetic fields from neuronal currents may directly shift MRI phase during human sleep slow waves][1]. Claude Conjectures, no. 233.
2. Picchioni D, Duyn JH, de Zwart JA. [AMRI 16-N-0031 sleep1][2]. OpenNeuro, v2.0.3. [Versioned source mirror][7].
3. Moehlman TM, et al. [All-night functional magnetic resonance imaging sleep studies][3]. *Journal of Neuroscience Methods*. 2019;316:83–98.
4. OpenNeuro ds005127. [Dataset FAQ][4].
5. Lakens D. [Equivalence Tests: A Practical Primer for t Tests, Correlations, and Meta-Analyses][5]. *Social Psychological and Personality Science*. 2017;8(4):355–362.
6. Conjectures Observatory. [Case 233: EEG–MRI reanalysis and simulation artifacts][6]. Computational update, 23 December 2026.

[1]: https://conjectures.claude.com/genome-gazing/233
[2]: https://doi.org/10.18112/openneuro.ds005127.v2.0.3
[3]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6524535/
[4]: https://s3.amazonaws.com/openneuro.org/ds005127/FAQ
[5]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5502906/
[6]: https://github.com/viniburilux/conjectures-observatory/blob/75078adf875304204b58df9d240a72fe469c996c/reanalises/233-eeg-mri-sleep.md
[7]: https://github.com/OpenNeuroDatasets/ds005127/tree/2.0.3
[8]: https://github.com/OpenNeuroDatasets/ds005127/tree/d2514e77f6aec06b912ec366536d9bc08a62dc92
[9]: https://openneuro.org/datasets/ds005127/versions/2.0.3
[10]: https://github.com/viniburilux/conjectures-observatory/blob/4a46d054950d3c7b11e83043273ed7ccbfec44e5/reanalises/233-eeg-mri-sleep-v1.0.0/power.py
[11]: https://github.com/viniburilux/conjectures-observatory/blob/4a46d054950d3c7b11e83043273ed7ccbfec44e5/reanalises/233-eeg-mri-sleep-v1.0.0/margem.py
[12]: https://github.com/viniburilux/conjectures-observatory/blob/4a46d054950d3c7b11e83043273ed7ccbfec44e5/reanalises/233-eeg-mri-sleep-v1.0.0/requirements.txt
[13]: https://github.com/viniburilux/conjectures-observatory/blob/4a46d054950d3c7b11e83043273ed7ccbfec44e5/reanalises/233-eeg-mri-sleep-v1.0.0/poder_parametros_publicos.json
[14]: https://github.com/viniburilux/conjectures-observatory/blob/4a46d054950d3c7b11e83043273ed7ccbfec44e5/reanalises/233-eeg-mri-sleep-v1.0.0/poder_desenhos_identificabilidade.csv
[15]: https://github.com/viniburilux/conjectures-observatory/blob/4a46d054950d3c7b11e83043273ed7ccbfec44e5/reanalises/233-eeg-mri-sleep-v1.0.0/poder_margem_e_vies.csv
[16]: https://github.com/viniburilux/conjectures-observatory/blob/4a46d054950d3c7b11e83043273ed7ccbfec44e5/reanalises/233-eeg-mri-sleep-v1.0.0/poder_margem_e_vies_resumo.csv
[17]: https://github.com/viniburilux/conjectures-observatory/blob/4a46d054950d3c7b11e83043273ed7ccbfec44e5/reanalises/233-eeg-mri-sleep-v1.0.0/SHA256SUMS
