# Receipt 322: MITD1 and motif-specific mRNA excision

EvoMeter calibration panel, common format v1 (six fields). Case: Claude Conjecture #322. Observatory side: Vinicius Buri Lux, ORCID 0009-0000-6006-1516. Date: 31 December 2026.

## 1. Provenance and frozen filters

Claim under test: MITD1 promotes a rare class of mRNA deletions ("scars") whose inferred cut sites carry a sequence motif, and the requirement holds generally in human cells.

Data, all public, no new data acquired. T24 discovery, SRP278535 (SRR12504978 to SRR12504982): untransfected, control siRNA and three MITD1 siRNAs, one library each, first 2,000,000 R1 reads per run. Held-out 786-O, PRJNA886429: three MITD1 siRNA and three control, same depth. HCT116 VPS4, PRJNA526245: siCTRL (two runs) and siVPS4A+B (two runs), first 1,000,000 R1 reads per run.

Frozen detector: minimap2 2.28 (`-ax sr --secondary=no`) against the longest protein-coding transcript per gene (Ensembl 112). A candidate deletion had to lie inside one transcript, at least 25 nt from each anchor, 10 to 1000 nt long, MAPQ 30 or above. A motif site required both inferred cuts placeable after G or U and before A or C, with 0 to 2 nt of microhomology and junction refinement within 2 nt; junctions in no motif frame were internal controls; junctions within 5 nt of an exon boundary were excluded. Blind top-2000 panel, with sensitivity across top-200 to top-10000.

Freezing: four pre-registrations hashed before their counts. `PRE-REGISTRO-recount-subamostra.md` 9fe81a40; `PRE-REGISTRO-etapa2-heldout.md` 68320f4e (a second hash covers the version written before the eligibility screen was appended); `PRE-REGISTRO-transferencia-sitios-2026-12-27.md` 1662704a; `PRE-REGISTRO-vps4-replicacao-2026-12-27.md` ee157c51. Detector as deposited: cc2ea7e1. Reference hashes registered 24 December 2026; the builder fails if any differs.

Package: DOI 10.5281/zenodo.25703492. Preprint plus reanalysis package v1.0.0 with detector, counting scripts, frozen counts and hash manifest; `sha256sum -c SHA256SUMS` verifies it and every summary recomputes from the deposited counts without downloading reads. Custody limits stated in the package: no detector hash was registered at counting time, so the deposited file proves the arithmetic rather than the identity of the file that produced the numbers; pre-registrations were hashed locally, with no external timestamp and no public commit before the counts; the blind was procedural.

## 2. Rival explanation with a distinct prediction

Our own tolerance is the strongest rival to our number. The detector admits 0 to 2 nt of microhomology and refines each junction within 2 nt; under a strict rule with neither allowance, deletions we count as motif sites become background, and the same reads return a different ratio.

EvoMeter's calibration points the same way: on native direct-RNA K562 with ERCC92 spike-ins they report about 87% of raw cDNA deletions admitted under a plus or minus 2 nt tolerance, and a 3.2 to 5.6 fold siRNA drop appearing without that tolerance. Their prediction, on our reading, is that the tolerance and not the biology turns a large drop into our 0.836.

That is testable without a bench: re-run the frozen detector with the microhomology window at zero and no junction refinement, and see whether the T24 ratio moves below the pre-registered 0.5. We will run it and report either way.

Second rival, independent of the detector: one library per condition in a mycoplasma-positive T24 line, so the difference between arms may be transfection, mycoplasma load or cell state rather than MITD1.

## 3. Informative null or negative control

Paired control in the discovery experiment: control siRNA 146.0 motif sites per million, untransfected 146.1, same panel and depth; control junctions siRNA to control 0.876; knockdown verified in the reads (MITD1 reads at 0.355 of control).

Held-out negative with replicates: 786-O, three per arm, knockdown 0.27, motif rate ratio 1.01 (0.82 to 1.26), control junctions 0.93. Informative null for a large effect in that context.

Calibration: synthetic deletions recovered at 63.5%, biased upward because they were longer and more centred than real ones. Measured motif to control contamination in the real reads: 17.1%.

## 4. Divergence number and cause

Published: control siRNA 161 scars per million, the three MITD1 siRNAs an estimated 8.5 to 17.5, ratio roughly 0.05 to 0.11.
Ours, same five libraries: control 146.0; siRNAs 140.0, 119.7, 106.2; mean 122.0; ratio 0.836 (95% Poisson interval 0.69 to 1.01), against a pre-registered support criterion of 0.25 or below.

Levels agree within ten per cent. The effect size differs by about an order of magnitude, and the direction of the siRNA effect does not.

Causes, ranked: (a) scar definition, the microhomology window and junction refinement, where EvoMeter's calibration points; (b) the denominator, a named gene panel against our blind top-2000, with panel sensitivity 0.72 to 0.84; (c) the metric, unique sites against reads, giving 0.93; (d) depth, first two million R1 reads.

Excluded already: panel and metric cannot produce our null, both far from 0.25; and 17.1% contamination cannot turn a true ratio of 0.1 into 0.84, which the observed control to motif ratio would place near 0.38.

## 5. Independent empirical verdict on the central claim

Divided.

The large-effect general requirement for MITD1 in human cells is refuted in that form, by a held-out dataset with three replicates and confirmed knockdown (1.01, 0.82 to 1.26) plus a consistent K562 null. The T24 discovery is unreproduced rather than refuted, because the Section 4 discrepancy is not explained. The ESCRT direction recurs (3.15-fold motif sites, 1.43-fold control junctions, ratio of ratios 2.20, 1.27 to 3.80), but our pre-registered primary metric for that comparison returned zero candidate sites and is inconclusive. The animal genetics were not tested here and stand as published.

Provisional score, 2 of 5, with one caveat: the mapping to EvoMeter criterion H depends on its exact wording, which we do not hold. If the rubric scores the central claim as stated on the conjecture page, the score should follow the rubric, not our reading.

For reference, EvoMeter's scorecard of 18 December 2026 lists case 322 at 72% mixed with probability 83. We do not dispute that number; we ask which definition of a scar produced the rates behind it.

## 6. Minimal decisive bench experiment

What public computation cannot settle is whether the T24 difference is MITD1 or the context of the library. Cheapest design that does: mycoplasma-free certified T24, three independent biological replicates per arm, untransfected, control siRNA and two independent MITD1 siRNAs, with wild-type rescue against one functional mutant (catalytic site, residue 127 or ESCRT-III binding), motif rule frozen before counting, direct-RNA reads with ERCC92 spike-ins so the reverse-transcription and template-switch class is excluded by construction rather than by tolerance.

Survival criterion fixed in advance: knockdown lowers the motif rate to 0.5 or below with control junctions inside 0.67 to 1.5, and wild-type rescue restores the rate while the mutant does not.

Before funding that, a no-bench step on the existing reads: the tolerance-zero re-count of Section 2, plus mycoplasma load per run computed from the same reads. If the strict rule reproduces the published effect on the same five libraries, the bench experiment changes shape, and the money should not be spent first.
