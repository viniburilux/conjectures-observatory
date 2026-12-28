# Method

This document describes what was done, in the order it was done, so that the criteria can be read independently of the results.

## 1. Datasets

Three public studies were analysed, each with a different job.

| Study | Accession | System | Arms used | Reads per run | Job |
|---|---|---|---|---|---|
| T24 siRNA | SRP278535 (SRR12504978 to SRR12504982) | Human T24 bladder carcinoma, mycoplasma-positive, one library per condition | untransfected, control siRNA, MITD1 siRNA 1, 2, 3 | first 2,000,000 R1 | re-count of the discovery experiment |
| 786-O siRNA | PRJNA886429 | Human 786-O renal cell carcinoma | 3 MITD1 siRNA, 3 control siRNA | first 2,000,000 R1 | held-out test with biological replicates |
| HCT116 VPS4 siRNA | PRJNA526245 | Human HCT116 colorectal carcinoma | siCTRL (2 runs), siVPS4A+B (2 runs) | first 1,000,000 R1 | independent count of the ESCRT direction |

A fourth strand, the K562 CRISPRi counts reported on the conjecture page, was re-derived arithmetically only: the page names no run accessions for the controls it relies on.

Subsampling the head of R1 is a limitation, not a design preference: it halves the information and is not a random sample of the file. Depth is equal across conditions, so the comparison is fair, but a ratio measured on unique sites at low depth can be diluted relative to one measured at full depth if the true sites are the recurrent ones. Counting reads instead of unique sites was reported as a sensitivity check and does not change the conclusion.

## 2. Detector (frozen before the first real count)

- Alignment: minimap2 2.28, `-ax sr --secondary=no`, to a reference of the longest protein-coding transcript per gene from Ensembl release 112.
- Candidate deletion: intra-transcript junction, at least 25 aligned bases on each anchor, deletion length 10 to 1000 nt, MAPQ 30 or above, consistent strand.
- Motif site: both inferred cuts can be placed after G or U and before A or C, microhomology 0 to 2 nt, junction refined within 2 nt.
- Control junction: no frame of the junction matches the motif.
- Exclusion: junctions within 5 nt of an annotated exon boundary.

Two properties of this detector matter when reading the results and are measured rather than assumed away:

1. Using one transcript per gene means a real shorter isoform appears as an internal deletion. The exon-boundary exclusion only removes the ones that touch the annotated boundary of the long transcript.
2. Junction refinement accepts independent shifts at the two cuts, which is more permissive than a joint shift and is the mechanical source of the measured 17.1% control-to-motif contamination.

The detector was not modified after the first real count. Two amendments were written before the real runs were counted and are preserved in the pre-registration file: junction refinement, and the exon-boundary exclusion. Both were motivated by the definition on the conjecture page and by synthetic data; the second was informed by the aggregate magnitude of an aborted blind count (still blind as to labels), which downgrades it from purely pre-registered to pre-registered with an amendment informed by blind aggregate data. The adjustment only removes candidates, symmetrically across conditions.

## 3. Panel and blinding

The primary panel is the top 2000 protein-coding genes by mean mapped fragments across the runs of the study, computed with condition labels shuffled by a seeded script before any scar was counted. Sites are counted once per run. A secondary panel of all protein-coding genes with minimum coverage was pre-declared and is reported only as sensitivity.

Blinding was procedural: labels were replaced by letters using seed 20261224, and the mapping was opened only after the counting table was hashed. The map was read once during an interrupted session and the round report records it. Panel choice, metric choice and measured contamination cannot produce the two nulls; the blind is not stronger than procedural and is described as such.

## 4. Registered criteria

| Stage | Support | Informative null | Uninterpretable |
|---|---|---|---|
| T24 re-count (SRP278535) | ratio to control siRNA 0.25 or below and to untransfected 0.40 or below, control junctions 0.5 to 2.0 | ratio above those thresholds with control junctions in band and at least 20 control motif sites | control panel below 20 motif sites |
| Held-out 786-O (PRJNA886429) | ratio 0.5 or below with control junctions 0.67 to 1.5 | ratio 0.5 to 1.5 | fewer than 20 control motif sites per replicate |
| ESCRT direction (PRJNA526245) | primary: transfer of T24 candidate sites; secondary: ratio at least 2.0 with control junctions 0.67 to 1.5 | ratio 0.67 to 1.5 with power for 2.0 | zero candidate sites in the primary metric, or arms discordant between the two siRNAs of a target |

The candidate sites for the ESCRT primary metric were defined using only the T24 control libraries (a motif site with at least 2 reads summed over the two controls and at least 1 read in each), before any VPS4 arm was counted.

## 5. Statistics

Counts are treated as Poisson for interval purposes. Rate ratios are reported with log-Wald 95% intervals; the ESCRT comparison also carries a Poisson bootstrap over 200,000 resamples and a conditional binomial test on the split of motif events given their total, which does not depend on the mapped-read denominators. Where replicates exist, per-replicate rates and paired ratios are reported, because a pooled ratio can be the average of effects of different sizes.

## 6. What each dataset can and cannot show

- SRP278535 can show whether the discovery libraries, under a detector that was not the page's, carry the ratio the page reports. It cannot separate MITD1 dependence from transfection, mycoplasma or cell state, because each condition is one library.
- PRJNA886429 can exclude a large general effect in human cells, with replicates and confirmed knockdown. It cannot test the T24-specific form, and its three replicates use a single siRNA reagent.
- PRJNA526245 can test the direction of ESCRT dysfunction in bulk, in a third lineage, with untransfected and non-targeting controls. It cannot say anything about MITD1, which is not perturbed, and the combined VPS4A+B arm is the most cytotoxic and most inflamed arm of that study.
- No dataset here tests the cross-species genetic associations.

## 7. Decisive design

The full design is in the preprint, Section 7: a version 2 detector gated on synthetic calibration before any real count, a full paired re-count of the discovery libraries including mycoplasma load per run, then a bench experiment in a certified mycoplasma-free line with independent siRNAs and rescue against catalytic, residue 127, ESCRT-III binding and membrane binding mutants.
