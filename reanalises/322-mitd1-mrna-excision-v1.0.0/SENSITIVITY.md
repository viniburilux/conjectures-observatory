# Sensitivity of the 29-against-89 comparison (PRJNA526245)

Produced by `code/analise_sensibilidade_vps4.py` from the frozen count file `results/vps4-contagem.json`. No read was re-counted.

## 1. The ratio, recomputed

| Arm | Runs | Mapped (MAPQ 30+) | Motif reads | Motif per million | Control reads | Control per million |
|---|---|---|---|---|---|---|
| siCTRL | SRR8700969, SRR8700978 | 1,263,091 | 29 | 22.96 | 53 | 41.96 |
| siVPS4A+B | SRR8700975, SRR8700984 | 1,231,252 | 89 | 72.28 | 74 | 60.10 |

Motif rate ratio 3.15; control rate ratio 1.43; ratio of ratios 2.20; conditional binomial on 89 of 118 events, p = 1.4 × 10⁻⁸.

**Correction.** An earlier internal summary of this count reported 3.24 for motif sites and 1.51 for control junctions. Neither reproduces from the frozen file: 29 over 21.3 per million would imply 1.361 million mapped reads, and 89 over 69.2 would imply 1.286 million, and no field of the deposited file carries those denominators. Recomputing gives 3.15 pooled, or 3.16 as the mean of the per-run rates. This package uses the recomputed values. The direction matters: at 1.51 the control arm would sit just outside the pre-registered equivalence band of 0.67 to 1.5; at 1.43 it sits inside.

## 2. Interval

| Method | 95% interval for the motif ratio |
|---|---|
| log-Wald with Poisson counts | 2.07 to 4.79 |
| Poisson bootstrap, 200,000 resamples, seed 20261227 | 2.12 to 5.02 |
| ratio of ratios, log-Wald | 1.27 to 3.80 |

The lower bound stays above 2.0. The claim "at least doubles" survives its own interval, in this dataset only.

## 3. Per replicate

| Run | Arm | Mapped | Motif | Motif per million | Control per million |
|---|---|---|---|---|---|
| SRR8700969 | siCTRL 1 | 628,567 | 10 | 15.91 | 39.77 |
| SRR8700978 | siCTRL 2 | 634,524 | 19 | 29.94 | 44.13 |
| SRR8700975 | siVPS4A+B 1 | 605,969 | 50 | 82.51 | 67.66 |
| SRR8700984 | siVPS4A+B 2 | 625,283 | 39 | 62.37 | 52.78 |

The two control runs differ by 1.88-fold, the same order as the effect being measured. Paired replicate to replicate, the ratio is 5.19 in the first pair and 2.08 in the second: the pooled 3.15 is the average of a fivefold and a twofold effect.

## 4. Sensitivity to the count

Control arm, perturbed arm fixed:

| Motif events in the control arm | Ratio |
|---|---|
| 19 (−10) | 4.81 |
| 24 (−5) | 3.80 |
| 27 (−2) | 3.38 |
| 29 (observed) | 3.15 |
| 31 (+2) | 2.95 |
| 34 (+5) | 2.69 |
| 39 (+10) | 2.34 |
| 46 (+17) | 1.98 |

Perturbed arm, control fixed: 69 events (minus 20) gives 2.44; 79 (minus 10) gives 2.79.

The fragility is asymmetric. Seventeen additional background events in the control arm take the ratio below 2.0; losing twenty events from the perturbed arm still leaves 2.44. With 29 control events, a ratio of 3.15 is compatible with a background that ran low in that pair of runs.

## 5. Detector stability

- The frozen pipeline reproduces the frozen counts exactly on the same reads: SRR8700969 gives 10 motif and 25 control, SRR8700978 gives 19 and 28. The count is deterministic.
- The synthetic calibration measured 17.1% contamination of control junctions into the motif class. Correcting for it raises the ratio to 3.93, not lowers it: misclassification cannot explain the direction, though it can inflate the magnitude.
- Control junctions rose 43% in the perturbed arm (41.96 to 60.10 per million). The background responds to the condition, which is why the normalized figure is the ratio of ratios, 2.20.
- Byte identity of the deposited detector with the file that produced the original counts cannot be demonstrated: no hash was registered at the time.

## 6. What this asks of any further claim

Report the ratio with its interval, the ratio of ratios next to it, the per-replicate spread, and the count sensitivity. Do not describe this lead as replicated: it rests on 29 control events, in one dataset, on one platform, and it did not survive independent attempts with power.
