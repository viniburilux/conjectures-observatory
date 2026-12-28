# Conjecture 322 (MITD1 and motif-specific mRNA excision): independent reanalysis package v1.0.0

Reproducible, citable package for the independent reanalysis of Claude Conjecture 322, deposited with the preprint [`../322-preprint-v1.md`](../322-preprint-v1.md). The preprint states the findings; this package carries the method, the registered criteria, the frozen counts, the code and the hash manifest.

Nothing here was produced with data from the conjecture's authors. All primary data are public (ENA/SRA) and are not redistributed.

## What is in here

| Path | Content |
|---|---|
| `preregistrations/` | The criteria that decide every verdict, written and hashed before the corresponding count: the T24 re-count, the 786-O held-out test, the candidate-site transfer, and the registered replication protocol for the ESCRT direction. Two round reports from 24 December 2026 are included as the record of what was executed. |
| `code/` | The frozen detector (`detector.py`), the counting pipelines (`recount.py`, `executar_etapa2.py`, `contar_vps4.py`), the unblinding step (`unblind.py`), the reference builder (`preparar_referencia.py`) and the sensitivity analysis (`analise_sensibilidade_vps4.py`). |
| `results/` | Frozen count files (site lists per run), the blind map, the summary files, the synthetic calibration, the site-transfer result, and `sensibilidade-29-89.json` produced by the sensitivity script. |
| `METHOD.md` | Detector specification, panel, blinding, statistics, and what each dataset can and cannot answer. |
| `RESULTS.md` | Every number used in the preprint, with its source file. |
| `SENSITIVITY.md` | The 29-against-89 sensitivity analysis in full, including the correction of two previously reported ratios. |
| `CITATION.cff` | Citation metadata. |
| `LICENSE-CONTENT`, `LICENSE-CODE` | Content is CC BY 4.0; code is MIT. |
| `SHA256SUMS` | Hashes of every file in this package. |

## Verify the package

```bash
sha256sum -c SHA256SUMS
```

## Reproduce the numbers

The frozen counts are deposited, so every summary can be recomputed without downloading reads.

```bash
# reference (downloads Ensembl release 112 and minimap2 2.28; needs a few hundred MB)
python3 code/preparar_referencia.py scratch-322
# summaries from the frozen counts
python3 code/recount.py scratch-322
python3 code/unblind.py scratch-322
python3 code/executar_etapa2.py scratch-322
python3 code/contar_vps4.py scratch-322
# the sensitivity analysis of the ESCRT comparison
python3 code/analise_sensibilidade_vps4.py
```

`preparar_referencia.py` rebuilds `ref_longest_pc.fa` (longest protein-coding transcript per gene), `ref_meta.json` and `exon_bounds.json`, and fails if any SHA-256 differs from the values registered on 24 December 2026.

To re-count from reads instead of from the deposited counts, work on a copy of the package and move aside the JSON you want to recompute; the script will download the first reads of each run from ENA and apply the frozen detector. Do not delete the deposited JSONs: they are the frozen evidence and are covered by `SHA256SUMS`.

## Custody limits, stated up front

- No hash of `detector.py` was registered at the time of the 24 December 2026 counting round. The deposited file reproduces the frozen counts exactly from the frozen site lists, which shows the arithmetic, not the identity of the file that produced the original numbers.
- The pre-registrations were hashed locally, with no external timestamp and no public commit before the counts. `PRE-REGISTRO-etapa2-heldout.md` has two hash files: one belongs to the version written before the eligibility screen was appended, the second matches the file as deposited.
- The blind was procedural. The label map was read once during an interruption; the round report records it.
- Two pre-registration files carry an internal routing note in their header, written before the counts. They are left unedited so their hashes stay valid.
- The synthetic calibration used synthetic deletions longer and more centred than the real ones, so its 63.5% recall does not transfer directly to real scars. This is discussed in the preprint, Section 6.

## Data accessions

- SRP278535: T24 bladder cancer, siRNA against MITD1, control siRNA and untransfected (SRR12504978 to SRR12504982).
- PRJNA886429: 786-O renal cell carcinoma, three MITD1 siRNA and three control replicates.
- PRJNA526245: HCT116, siRNA against VPS4A, VPS4B and both, against untransfected and non-targeting controls.

## Licence and citation

Content (documents, derived counts, JSON) is licensed CC BY 4.0; code is licensed MIT. Cite with `CITATION.cff`.
