# Results

Every number in the preprint, with the file it comes from.

## 1. T24 re-count (SRP278535)

Source: `results/contagem-cega.json` and `results/resultado.json`. Two million R1 reads per run, blind top-2000 panel, frozen detector.

| Condition | Run | Motif sites | Motif per million panel reads | Control junctions per million | MITD1 reads |
|---|---|---|---|---|---|
| untransfected | SRR12504982 | 154 | 146.1 | 199.3 | 43 |
| control siRNA | SRR12504981 | 154 | 146.0 | 240.8 | 45 |
| MITD1 siRNA 1 | SRR12504980 | 148 | 140.0 | 217.6 | 20 |
| MITD1 siRNA 2 | SRR12504979 | 127 | 119.7 | 216.8 | 8 |
| MITD1 siRNA 3 | SRR12504978 | 112 | 106.2 | 198.2 | 20 |

- Mean of the three siRNAs: 122.0 per million.
- Ratio siRNA/control siRNA: **0.836** (95% Poisson interval 0.69 to 1.01). Registered support criterion: 0.25 or below.
- Ratio siRNA/untransfected: 0.835 (criterion 0.40 or below).
- Control junctions siRNA/control: 0.876; siRNA/untransfected 1.058.
- Knockdown: MITD1 reads 20, 8, 20 against 45 and 43; ratio to control 0.355 (0.24 to 0.53), to untransfected 0.372.
- Panel sensitivity: 0.72 to 0.84 across panels of the top 200, 500, 1000, 2000, 5000 and 10000 genes.
- Metric sensitivity: counting reads instead of unique sites gives 0.93.
- Site overlap: control siRNA and untransfected share 52 of 154 motif sites; 79 of 154 appear in control and at least one siRNA; 24 sites appear in all five runs; the union is 991.

## 2. Held-out 786-O (PRJNA886429)

Source: `results/etapa2-contagem.json` and `results/etapa2-resumo.json`. Three replicates per arm.

| Replicate | Motif per million | MITD1 reads |
|---|---|---|
| MITD1 siRNA 1 | 54.5 | 15 |
| MITD1 siRNA 2 | 67.7 | 7 |
| MITD1 siRNA 3 | 44.6 | 9 |
| control siRNA 1 | 54.8 | 36 |
| control siRNA 2 | 61.0 | 49 |
| control siRNA 3 | 48.5 | 29 |

- Rate ratio motif: **1.01** (95% Poisson interval 0.82 to 1.26); control junctions 0.93.
- Pooled sites: 165 against 159.
- Knockdown: 10.3 against 38.0 MITD1 reads, ratio 0.27, consistent across the three replicates.
- Panel sensitivity: 0.97 to 1.07.
- Registered reading: informative null for a large effect in this context.

## 3. K562 CRISPRi

Source: counts as published on the conjecture page (7 observed against 9.0 expected). Re-derived arithmetic only.

- Rate ratio 0.78 (95% interval 0.31 to 1.60).
- Power: 92% for a true ratio of 0.25; 53% for 0.5.
- The premises (expected count, guide efficacy) are not checkable from public artifacts.

## 4. HCT116 VPS4 (PRJNA526245)

Source: `results/vps4-contagem.json`; analysis in `code/analise_sensibilidade_vps4.py` and `results/sensibilidade-29-89.json`. One million R1 reads per run.

| Arm | Mapped reads (MAPQ 30+) | Motif reads | Motif per million | Control reads | Control per million |
|---|---|---|---|---|---|
| siCTRL (SRR8700969, SRR8700978) | 1,263,091 | 29 | 22.96 | 53 | 41.96 |
| siVPS4A+B (SRR8700975, SRR8700984) | 1,231,252 | 89 | 72.28 | 74 | 60.10 |

- Motif rate ratio: **3.15** (log-Wald 2.07 to 4.79; Poisson bootstrap 2.12 to 5.02).
- Control rate ratio: 1.43 (1.01 to 2.04), inside the equivalence band of 0.67 to 1.5.
- Ratio of ratios: 2.20 (1.27 to 3.80). Conditional binomial on 89 of 118 events: p = 1.4 × 10⁻⁸.
- Per run: 15.91 and 29.94 (siCTRL); 82.51 and 62.37 (siVPS4A+B). Paired ratios 5.19 and 2.08; control within-arm spread 1.88-fold.
- Primary metric (transfer of T24 candidate sites): zero candidate sites in every VPS4 run, hence inconclusive.
- Correction: an earlier internal summary reported 3.24 and 1.51 for the same counts; the frozen file gives 3.15 and 1.43, and the earlier denominators cannot be reconstructed. See `SENSITIVITY.md`.

## 5. Site transfer from the T24 controls

Source: `results/transferencia-sitios-resultado.json`.

- 52 motif candidate sites defined in the T24 controls (present in both control libraries).
- In the T24 siRNAs, candidate motif sites fall to 0.705 of control, while candidate control junctions fall to 0.669: no motif specificity.
- In 786-O, candidate motif sites 1.11, internal control 0.98.
- In HCT116 VPS4 arms, zero candidate sites at one million reads per run.

## 6. Classification

| Claim | Class |
|---|---|
| Scars are a real class of cut-and-reseal deletions | confirmed as a class |
| MITD1 required for scars in T24 | weakened, inconclusive |
| MITD1 generally required in human cells | refuted in the large-effect form |
| MITD1 is the nuclease | inconclusive |
| Losing ESCRT raises scars | weakened, direction recurs, primary inconclusive |
| Animal genetic associations | inconclusive in this work, not tested |
| Residue 127 selects the post-cut nucleotide | weakened |
