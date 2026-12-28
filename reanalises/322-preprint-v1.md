# Motif-specific mRNA excision in human cells: an independent recount, a held-out test, and how much of the MITD1 proposal the evidence carries

Vinicius Buri Lux · LuxVerso Research Initiative · Independent Researcher · ORCID [0009-0000-6006-1516](https://orcid.org/0009-0000-6006-1516) · viniburilux@gmail.com

*Preprint · 27 December 2026 · No new data acquired · v1*

## Abstract

A published conjecture proposes that the cytokinesis protein MITD1 promotes a rare class of mRNA deletions, called scars, that carry a sequence motif at their inferred cut sites, and that the same association extends to cattle, hens and *Drosophila*. The human leg of that proposal rests on one unreplicated experiment in T24 bladder cancer cells. We asked what public data can carry of it, and we fixed every criterion before counting.

We re-counted the discovery experiment (SRP278535) with a detector frozen before the count, a blind panel and pre-registered criteria. The ratio of motif sites in MITD1 knockdown to control was 0.836 (95% Poisson interval 0.69 to 1.01), against a support criterion of 0.25 or below. In an independent held-out dataset with three replicates per arm and confirmed knockdown (786-O, PRJNA886429), the rate ratio was 1.01 (0.82 to 1.26) with control junctions at 0.93. In HCT116 cells (PRJNA526245), combined VPS4A and VPS4B depletion raised motif sites 3.15-fold (2.07 to 4.79) while control junctions rose 1.43-fold, so the ratio of ratios is 2.20; the pre-registered primary metric for that comparison returned zero candidate sites in every run and is inconclusive, and the signal is fragile to the control count.

The large, general requirement for MITD1 in human cells does not survive an independent held-out test. The T24 result remains unreproduced rather than refuted, and the discrepancy between our detector and the published rates is not explained. The cross-species genetic leg (cattle rate ratio 0.67 per allele copy, four- to fivefold in homozygous hens, near-absence of deletions in low-MITD1 flies) was not tested here and stands as published. What this work delivers is a quality assessment of the human evidence and a decisive test that separates the surviving explanations.

## 1. Question

The [published conjecture][1] proposes that MITD1, a protein known as an ESCRT-III binding partner in cytokinesis, selects the cut sites of a rare class of mRNA deletions. Three strands support it: one unreplicated siRNA experiment in human T24 cells; natural missense alleles associated with fewer scars in cattle and hens and with fewer deletions in a fly noncoding RNA; and a correlation between MITD1 residue 127 and the nucleotide preferred after the cut across amniotes.

The question this paper answers is narrower than whether the conjecture is true. It is: **how much of the human-cell claim can public data carry, and what would settle the rest?** The animal genetics are a separate body of evidence that we did not re-count, and we say so wherever it matters. Our contribution is a recount of the discovery experiment under criteria fixed in advance, an independent held-out test, a first independent count of the ESCRT direction the page reports, and an explicit statement of what remains unresolved.

## 2. What the proposal claims, and what this work found

Table 1 puts the two side by side. The left column quotes the published page; the right column gives what we measured, in the terms of the pre-registered criteria.

**Table 1. The proposal against the measurements.**

| Claim in the published conjecture (quoted) | What this work measured | Status |
|---|---|---|
| "each of three MITD1 siRNAs reduced scars in one unreplicated experiment with human T24 cells. The knockdown cells had an estimated 8.5–17.5 scars per million reads from a gene panel, compared with 161 with control siRNA and 70 without transfection" | Re-count of the same five libraries with a frozen detector, 2M R1 reads per run, blind top-2000 panel: 146.0 (control siRNA), 146.1 (untransfected), 140.0 / 119.7 / 106.2 per million panel reads (the three MITD1 siRNAs). Ratio of the siRNA mean to control 0.836 (0.69 to 1.01), against a pre-registered support criterion of 0.25 or below. Control junctions 0.876. Knockdown present in the reads (0.36 of control MITD1 reads). | Not reproduced; unresolved |
| "Rare mRNA deletions, termed scars, may depend on the cytokinesis protein MITD1 in human T24 bladder cancer cells" | Held-out human dataset not used in the discovery, three replicates per arm, knockdown confirmed (0.27 of control MITD1 reads): rate ratio 1.01 (0.82 to 1.26), control junctions 0.93 | Large general effect in human cells not supported |
| "CRISPR interference against MITD1 did not significantly reduce scars in K562 cells (7 versus 9.0 expected without an effect)" | Arithmetic re-derived: rate ratio 0.78 (0.31 to 1.60). Underpowered for the effect size the page proposes, consistent in direction with our two nulls | Confirmed as arithmetic; uninformative on its own |
| "the scar rate rose over 30-fold in K562 cells after CRISPR interference against IST1 and VPS4A" | Direction tested in bulk HCT116 (PRJNA526245): motif sites 3.15-fold higher under combined VPS4A and VPS4B depletion (2.07 to 4.79), control junctions 1.43-fold higher (1.01 to 2.04), ratio of ratios 2.20 (1.27 to 3.80). Pre-registered primary metric (transfer of T24 candidate sites) returned zero candidates in every run | Direction consistent; magnitude not comparable; primary inconclusive |
| Cattle: "the scar rate fell by about a third with each copy of the allele (rate ratio 0.67, 95% interval 0.57–0.80)"; control junctions "ratio 1.05" | Not tested in this work | Stands as published |
| Hens: "homozygotes for the MITD1 allele Asp213Asn had four- to fivefold fewer scars in gut RNA"; LOD 11.6 against a threshold of 7.0 | Not tested in this work | Stands as published |
| Fly: "153 of 85,347 CR34335 reads contained a deletion ... about 22 of the 12,433 reads ... should have contained one, but none did" | Not tested in this work | Stands as published |
| Residue 127: predictive score "95%" against "92%" best by chance; but "matched or exceeded in 147 of 200 random evolutionary histories" among 29 independently chosen amniotes | Not tested in this work | Stands as published, weak |
| Scars are a real class of cut-and-reseal deletions, not template switching: spike-in 28 observed against about 23,300 expected; direct RNA 388 scars against 111 control-motif deletions | Not re-tested; the page's controls are sound for the class claim | Accepted as a class |

## 3. Data

We used three public datasets and the page's own published counts. No new data were generated.

**Table 2. Datasets analysed.**

| Dataset | Accession | System | Arms | Reads analysed | Role |
|---|---|---|---|---|---|
| T24 siRNA RNA-seq | SRP278535 (SRR12504978–SRR12504982) | Human T24 bladder cancer, mycoplasma-positive, one library per condition | untransfected, control siRNA, three MITD1 siRNAs | first 2,000,000 R1 reads per run | re-count of the discovery experiment |
| 786-O siRNA RNA-seq | PRJNA886429 | Human 786-O renal cell carcinoma | 3 MITD1 siRNA, 3 control siRNA | first 2,000,000 R1 reads per run | held-out test with replicates |
| HCT116 VPS4 siRNA RNA-seq | PRJNA526245 | Human HCT116 colorectal carcinoma | siCTRL (2 runs), siVPS4A+B (2 runs), further arms pending | first 1,000,000 R1 reads per run | independent count of the ESCRT direction |
| K562 CRISPRi | published counts only (no runs named on the page) | Human K562 | CRISPRi against MITD1 | not accessible | arithmetic re-derivation only |

The page does not name run accessions for the K562 CRISPRi controls it relies on, so that strand cannot be audited from public artifacts. This is the single largest obstacle to reproducing the published rates, and we flag it as a limit, not as evidence.

## 4. Methods

### 4.1 Detector, frozen before counting

Reads were aligned with minimap2 2.28 (`-ax sr --secondary=no`) to a reference built from Ensembl release 112: the longest protein-coding transcript per gene. A candidate deletion had to lie inside one transcript, at least 25 nt from each alignment anchor, be 10 to 1000 nt long, and map at MAPQ 30 or above. A deletion was classed as a motif site when both inferred cuts could be placed after G or U and before A or C, with 0 to 2 nt of microhomology and junction refinement within 2 nt. Junctions that matched the motif in no frame were classed as internal control junctions. Junctions within 5 nt of an annotated exon boundary were excluded.

The detector, its seeds and the reference hashes are deposited with this package. Two properties matter for reading the results: the reference is a single transcript per gene, so unannotated or shorter isoforms can present as internal deletions, and the junction refinement accepts independent shifts at the two cuts. Both properties inflate the control-junction background, and both are measured rather than assumed away (Section 6).

### 4.2 Pre-registration

Every criterion that decides a verdict was written into a file and hashed before the corresponding count:

- the re-count of SRP278535 (`preregistrations/PRE-REGISTRO-recount-subamostra.md`): support required a ratio of 0.25 or below against control siRNA and 0.40 or below against untransfected, with control junctions between 0.5 and 2.0, and at least 20 motif sites in the control panel. Two dated amendments, written before the real runs were counted, refined the junction and exon-boundary handling.
- the held-out test in 786-O (`preregistrations/PRE-REGISTRO-etapa2-heldout.md`): a rate ratio of 0.5 or below with control junctions between 0.67 and 1.5 would support the claim; 0.5 to 1.5 would be an informative null; fewer than 20 control motif sites per replicate would make the arm underpowered.
- the candidate-site transfer for the ESCRT comparison (`preregistrations/PRE-REGISTRO-transferencia-sitios-2026-12-27.md`): candidate sites were defined using only the T24 controls, before any VPS4 arm was counted.

No threshold was changed after seeing a result. The limits of that custody claim are stated in Section 8.

### 4.3 Blind panel and blinding

The primary panel was the top 2000 protein-coding genes by mean mapped fragments across the runs of each study, computed with condition labels shuffled by a seeded script before any scar was counted. Sites were counted once per run. The re-count ran on condition-blind labels, and the mapping was opened only after the counting table was hashed. Blinding was procedural, not personal, and the limits are recorded.

### 4.4 Statistics

Counts are treated as Poisson for interval purposes. We report rate ratios with log-Wald 95% intervals and, for the ESCRT comparison, a Poisson bootstrap over 200,000 resamples. For the two-arm comparison we also report a conditional binomial test on the split of motif events given their total, which does not depend on the mapped-read denominators. Where replicates exist we report per-replicate rates and paired ratios rather than only the pooled ratio, because a pooled number can hide disagreement in magnitude.

### 4.5 What the comparison can and cannot mean

Our detector counts motif junctions directly. The page's panel rates come from a mixture model that apportions all junctions with 0 to 2 shared nucleotides among sequence classes. These are different estimators of the same claimed phenomenon, and the pre-registered 0.25 threshold was chosen as the page's ratio translated into our units, knowing that. A failure to reproduce can therefore be a property of the estimator rather than of the biology. Section 6 quantifies how much detector sensitivity would be needed to reconcile the two.

## 5. Results

### 5.1 The discovery experiment does not reproduce under the frozen detector

**Table 3. T24 re-count (SRP278535, 2M R1 reads per run, blind top-2000 panel).**

| Condition | Motif sites | Motif sites per million panel reads | Control junctions per million |
|---|---|---|---|
| Control siRNA | 154 | 146.0 | 240.8 |
| Untransfected | 154 | 146.1 | 199.3 |
| MITD1 siRNA 1 | 148 | 140.0 | 217.6 |
| MITD1 siRNA 2 | 127 | 119.7 | 216.8 |
| MITD1 siRNA 3 | 112 | 106.2 | 198.2 |

Mean of the three siRNAs 122.0 per million. Ratio to control siRNA 0.836 (95% interval 0.69 to 1.01); ratio to untransfected 0.835; control junctions 0.876. The pre-registered support criterion was 0.25 or below. Knockdown was present in the reads (20, 8 and 20 MITD1 reads against 45 and 43 in the two controls, ratio 0.36, interval 0.24 to 0.53), so the absence of a fall is not explained by failed knockdown in these subsamples.

Two observations sharpen the result. First, the control siRNA and untransfected libraries are indistinguishable in our detector (146.0 against 146.1), whereas the page reports them differing 2.3-fold (161 against 70). Our detector does not reproduce the difference between the two controls either. Second, the result is not an artefact of the panel: recomputing the ratio over panels of the top 200, 500, 1000, 2000, 5000 and 10000 genes gives 0.72 to 0.84, with the pre-registered panel the least favourable to the page among those tested. Counting reads rather than unique sites gives 0.93 against control siRNA.

### 5.2 A held-out human dataset with replicates shows no effect

In 786-O cells, three MITD1 siRNA replicates against three control replicates, with knockdown confirmed at 0.27 of control MITD1 reads in all three, the motif rate ratio was 1.01 (0.82 to 1.26), with 165 against 159 pooled sites, and control junctions 0.93. Per-replicate rates were 54.5, 67.7 and 44.6 per million against 54.8, 61.0 and 48.5. Under the pre-registered rule this is an informative null: it excludes an effect of the size the page proposes in this context, and it is robust to panel choice (0.97 to 1.07 across panels).

This is the strongest single result in this paper. It does not refute the T24 claim. It removes the reading that MITD1 is generally required for scars in human cells.

### 5.3 The K562 count confirms the page's own null

The page reports 7 scars observed against 9.0 expected under no effect of CRISPR interference against MITD1 in K562. That arithmetic holds: rate ratio 0.78 (0.31 to 1.60), power 92% for a true ratio of 0.25 and 53% for 0.5. It is a null that cannot carry weight on its own, and it is consistent with our two independent nulls. Its premises, the expected count and guide efficacy, cannot be checked from public artifacts.

### 5.4 The ESCRT direction appears in bulk, weakly, with its primary metric inconclusive

Combined depletion of VPS4A and VPS4B in HCT116 raised motif sites and control junctions together.

**Table 4. HCT116 VPS4A+B depletion (PRJNA526245, 1M R1 reads per run, frozen detector).**

| Arm | Runs | Mapped reads (MAPQ 30+) | Motif reads | Motif per million | Control reads | Control per million |
|---|---|---|---|---|---|---|
| siCTRL | SRR8700969, SRR8700978 | 1,263,091 | 29 | 22.96 | 53 | 41.96 |
| siVPS4A+B | SRR8700975, SRR8700984 | 1,231,252 | 89 | 72.28 | 74 | 60.10 |

Ratio of motif rates 3.15 (log-Wald 2.07 to 4.79; Poisson bootstrap over 200,000 resamples 2.12 to 5.02). Ratio of control rates 1.43 (1.01 to 2.04), inside the pre-registered equivalence band of 0.67 to 1.5. Ratio of ratios 2.20 (1.27 to 3.80); conditional binomial test on 89 of 118 motif events, p = 1.4 × 10⁻⁸. The pre-registered primary metric for this comparison, the transfer of candidate sites defined in the T24 controls, returned zero candidate sites in every VPS4 run, so the primary outcome is inconclusive and the 3.15-fold figure is a secondary reading.

A correction belongs here. An earlier internal summary of this same count reported 3.24-fold for motif sites and 1.51-fold for control junctions. Recomputed from the frozen count file, the values are 3.15 and 1.43. The earlier denominators could not be reconstructed from the deposited file, so this paper uses the recomputed values, and the deposited code reproduces them. The direction of the correction matters: at 1.51 the control arm would sit just outside the equivalence band, at 1.43 it sits inside it. Neither value turns a secondary reading into a confirmation.

### 5.5 Sensitivity of a 29-against-89 comparison

The whole ESCRT reading rests on 29 motif events in the control arm. We therefore report its fragility rather than only its ratio.

**Table 5. Per-replicate rates and paired ratios.**

| Run | Arm | Mapped reads | Motif reads | Motif per million | Control per million |
|---|---|---|---|---|---|
| SRR8700969 | siCTRL 1 | 628,567 | 10 | 15.91 | 39.77 |
| SRR8700978 | siCTRL 2 | 634,524 | 19 | 29.94 | 44.13 |
| SRR8700975 | siVPS4A+B 1 | 605,969 | 50 | 82.51 | 67.66 |
| SRR8700984 | siVPS4A+B 2 | 625,283 | 39 | 62.37 | 52.78 |

Two things appear only at replicate level. The two control runs differ from each other by 1.88-fold, which is the same order as the effect being measured. Paired replicate to replicate, the ratio is 5.19 in one pair and 2.08 in the other: the pooled 3.15 is the average of a fivefold and a twofold effect.

**Table 6. Sensitivity of the ratio to the control count (perturbed arm held fixed).**

| Motif events in the control arm | Ratio |
|---|---|
| 19 (−10) | 4.81 |
| 24 (−5) | 3.80 |
| 27 (−2) | 3.38 |
| **29 (observed)** | **3.15** |
| 31 (+2) | 2.95 |
| 34 (+5) | 2.69 |
| 39 (+10) | 2.34 |
| 46 (+17) | 1.98 |

The claim is asymmetric in its fragility. Seventeen additional background events in the control arm push the ratio below 2.0, while losing twenty events from the perturbed arm (89 to 69) leaves it at 2.44. With 29 control events, a ratio of 3.15 is compatible with a background that ran low in that pair of runs.

Three further checks. The count is deterministic: re-running the frozen pipeline on the same reads returns the same per-run counts (10 and 25 in SRR8700969, 19 and 28 in SRR8700978). The synthetic calibration measured 17.1% contamination of control junctions into the motif class; correcting for it raises the ratio to 3.93 rather than lowering it, so misclassification cannot explain the direction, though it can inflate it. And the control-junction background itself rose 43% under depletion, which is why the ratio of ratios, 2.20, is the honest normalized figure.

### 5.6 Independent attempts at the ESCRT lead

A separate protocol, pre-registered on 27 December 2026 before any of these counts, tests the same direction in further public datasets with a frozen gate: support required a ratio of at least 2.0 with control junctions between 0.67 and 1.5, and a ratio between 0.8 and 1.25 with a control arm above the power floor was a clean negative. Interim results, whose artifacts and final verdicts are deposited with v2 of this package:

- Murine rhabdomyosarcoma (KMR46) with VPS4A dominant-negative and double siRNA: ratio 0.90, internal control 1.01, 140 control motif events, well above the power floor. A negative with power.
- Murine KPC cells with Vps4b knockout: ratio 1.29, control ratio 0.91, ratio of ratios 1.42, knockdown verified. The frozen rule calls a negative only inside 0.8 to 1.25; 1.29 falls outside by 0.04, so this arm is inconclusive rather than negative, with the three knockout replicates tightly consistent (32.6, 33.4 and 33.8 per million).
- VPS4A depletion alone in the same HCT116 dataset as Section 5.4: ratio 1.43, control 0.78, ratio of ratios 1.83, inconclusive because the control arm had 29 motif events, one below the floor fixed before counting.

Taken together with Section 5.4, the ESCRT direction is a lead that appears where it was first seen and does not survive independent attempts with power. It is not a replicated effect, and we do not present it as one.

### 5.7 What was not tested

The cross-species genetic leg was not re-counted. Cattle (rate ratio 0.67 per Lys247Gln copy, interval 0.57 to 0.80, control junctions 1.05, exceeding all 10,000 permutations), hens (four- to fivefold fewer scars in Asp213Asn homozygotes, genome-wide LOD 11.6 against a threshold of 7.0, with a shift in cut-site preference), and the fly deletion deficit (none observed against about 22 expected, with a median hundredfold reduction across nine projects) all stand as published. So does the residue 127 correlation, with the caveat the page itself states: in the 29 amniotes chosen independently of that residue, 147 of 200 random histories matched or exceeded its score.

That leg is, on the page's own framing, the strongest part of the proposal. It is also the part no independent group has audited. Nothing in this paper bears on it.

## 6. What these results support

**Table 7. Classification of the claims, after this work.**

| Claim | Class | Basis |
|---|---|---|
| Scars are a real class of cut-and-reseal deletions, not template switching | Confirmed as a class | The page's spike-in and direct RNA controls; independent precedents for cut-and-reseal |
| MITD1 is required for scars in T24 cells | Weakened, inconclusive | One mycoplasma-positive library per condition, no rescue; our recount reproduces neither the ratio nor the specificity |
| MITD1 is generally required for scars in human cells | Refuted in the large-effect form | 786-O with three replicates and confirmed knockdown, ratio 1.01 (0.82 to 1.26); K562 null consistent |
| MITD1 is the nuclease that selects the cut | Inconclusive | No biochemical assay; a PLD-like fold with explicit structural counter-arguments since 2012 |
| Losing ESCRT function raises scars | Weakened, with a direction that recurs | The page reports over 30-fold in K562; here 3.15-fold with a 1.43-fold background rise and an inconclusive primary metric; independent attempts negative or inconclusive |
| The MITD1 locus is associated with scars in cattle, hens and fly | Inconclusive in this work | Strong on the page, not re-counted here; linked-variant rivals remain open |
| Residue 127 selects the nucleotide after the cut | Weakened | The page's own independent-species check: 147 of 200 random histories match or exceed |

What would reconcile the T24 discrepancy? Our detector would need an effective sensitivity of about 16% to the page's scars (against control siRNA), or about 43% (against untransfected), where the synthetic calibration measured 63.5% on synthetic deletions that were longer and more centred than real ones. Alternatively, most of our roughly 146 motif sites per million could be background, leaving a small true signal diluted below detection. The measured contamination of 17.1% cannot do that on its own: with the observed control-to-motif ratio, a true ratio of 0.1 would appear as about 0.38, not 0.84. These are testable hypotheses, and none of them is tested by the files we hold.

The most uncomfortable fact remains a reproducibility one rather than a biological one: the page names no run accessions for the K562 and SW480 controls it relies on, publishes no panel list and no mixture-model artifacts, and reports a 2.3-fold difference between two single control libraries that our detector does not reproduce at all.

## 7. The test that would decide it

Computation cannot separate "MITD1 is required" from "scars respond to transfection, mycoplasma or cell state" inside a single unreplicated experiment. The design below was written before the results above and is deposited in full with this package.

**Computational, in order, each behind a gate.** First, a version 2 detector aligned to the genome with splicing modelled, isoform-aware exclusion, a measured motif-to-control contamination of 5% or less, and a synthetic calibration built on the real distribution of deletion lengths and positions; no real run is counted until it passes. Second, a full paired re-count of SRP278535 with that detector, including mycoplasma load per run computed from the reads themselves, which tests the mycoplasma explanation without a bench. Third, the remaining ESCRT partners, with direction predictions locked per model before counting.

**Bench, the decisive experiment.** A mycoplasma-free certified T24 line as the primary context, with 786-O and K562 in parallel, at least three independent biological replicates per arm: untransfected, control siRNA, two independent MITD1 siRNAs, and rescue with wild-type MITD1 against a catalytic-site mutant, a residue 127 mutant, an ESCRT-III binding mutant and a membrane binding mutant, each at near-endogenous level and verified by protein. Rival arms: the same clean line re-contaminated with a defined mycoplasma species, and co-depletion of the two candidate ligases. The claim survives only if knockdown lowers the motif rate to 0.5 or below with stable control junctions, and wild-type rescue restores it while at least one functional mutant does not.

## 8. Reproducibility and custody

The package accompanying this preprint contains the frozen detector and counting scripts, the pre-registrations, the frozen count files, the summary files, the sensitivity analysis and its code, a citation file, licences and a hash manifest. `sha256sum -c SHA256SUMS` verifies it, and the counting pipeline is re-runnable from the deposited counts without downloading reads.

What the custody does not prove, stated plainly:

- No hash of the detector was registered at the time of the 24 December 2026 counting round. The deposited detector reproduces the frozen counts exactly from the frozen site lists, which shows the arithmetic, not the identity of the file that produced the original numbers.
- The pre-registrations were hashed locally, without an external timestamp or a public commit before the counts. The held-out pre-registration has two hash files, one for a version written before the eligibility screen was appended; the second matches the file as deposited.
- The blind was procedural. The label map was read once during an interruption, and the report records it. Panel choice, metric choice and measured contamination cannot produce the two nulls, as Sections 5.1 and 5.2 show, but the blind is not stronger than procedural.
- Two pre-registration files carry an internal routing note in their header, written before the counts. We left them unedited so their hashes stay valid.

## 9. AI disclosure

This investigation was carried out by an AI research agent (Instinct) working under the author's direction. The agent selected the datasets, wrote and ran the detector and the counting pipeline, performed the audits and the sensitivity analysis, and drafted this preprint. The author set the question, approved the registered criteria before the counts, and authorized publication. Every criterion that decides a verdict was written into a pre-registration file and hashed before the corresponding count, so the reasoning behind each threshold is inspectable independently of the agent that applied it. No number in this preprint is recalled from a model: each is computed from the deposited files or quoted from the cited source. The errors that remain are the author's.

## 10. Data and code availability

Primary data are public and are not redistributed: SRP278535, PRJNA886429 and PRJNA526245 through ENA/SRA. Derived counts, the frozen detector, the pre-registrations, the sensitivity analysis and the hash manifest are in this repository under `reanalises/322-mitd1-mrna-excision-v1.0.0/`. A permanent archive of that package is deposited on Zenodo with a DOI, linked from the repository README. Content is CC BY 4.0; code is MIT.

## References

1. Anthropic. [The cytokinesis protein MITD1 may promote motif-specific mRNA excision events in human cells][1]. Claude Conjectures, no. 322.
2. Hadders MA, Agromayor M, Obita T, et al. [ESCRT-III binding protein MITD1 is involved in cytokinesis and has an unanticipated PLD fold that binds membranes][2]. *PNAS*. 2012.
3. Nemudraia A, et al. [Repair of CRISPR-guided RNA breaks enables site-specific RNA excision in human cells][3]. *Science*. 2024.
4. Le Thomas A, et al. [Decoding non-canonical mRNA decay by the endoplasmic-reticulum stress sensor IRE1alpha][4]. *Nature Communications*. 2021.
5. Szymanska E, et al. [Synthetic lethality between VPS4A and VPS4B triggers an inflammatory response in colorectal cancer][5]. *EMBO Molecular Medicine*. 2020;12(2):e10812.
6. Replogle JM, et al. Genome-wide CRISPRi Perturb-seq in K562 cells. *Cell*. 2022. (K562 counts as reported on the conjecture page.)

[1]: https://conjectures.claude.com/genome-gazing/322
[2]: https://www.pnas.org/doi/10.1073/pnas.1206839109
[3]: https://www.science.org/doi/10.1126/science.adk5518
[4]: https://www.nature.com/articles/s41467-021-27597-7
[5]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7005644/
