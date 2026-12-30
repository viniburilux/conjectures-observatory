# Conjectures Observatory

**We investigate what science claims, what the data supports, and what we can still discover.**

The 270 Anthropic Claude Conjectures are the test field for a larger scientific investigation capability: examine claims, audit data provenance, test rival explanations, reduce uncertainty, reformulate questions and identify which paths deserve to advance.

**A weak case does not go to a laboratory. I verify before the bench.** That is the hook, not the whole work: the Observatory also finds new evidence, exposes problems in the data, records informative negatives and designs decisive experiments.

## Auditability first

- `enriquecer-casos.py` and `gerar-resultados.py` run after `gerar-paginas-casos.py`: they put the conjecture number in each case title, add verdict-first descriptions, canonical links and JSON-LD, build the verdicts page and the sitemap. They never rewrite case content and are safe to re-run.
- [tabela-270.csv](tabela-270.csv): all 270 catalogue IDs, one row each, with coverage, Observatory destination, work route, whether a computational experiment ran, channels approached and links. Explained in [tabela-270.md](tabela-270.md).
- Coverage is not a scientific verdict for every ID. The coverage partition is 37 route or prior work + 28 provenance + 3 literature + 162 outside the scope of one documentary pass + 40 scope review = 270. Each row also carries a separate verdict column: 21 documentary verdicts, 5 informative nulls and 244 empty, which is the 244 cases still without a scientific verdict. Separately, 67 cases have some documented work. Scope exclusion is not pruning, null or refutation.
- [dados.json](dados.json) is the single source for aggregate numbers used by the narrative page, the institutional page and this README. Public snapshot dated 28 December 2026: 47 public cases, 23 of those 47 with a recorded computational experiment, 43 experiments marked across the full 270 table including eight dossiers outside the snapshot, 30 laboratory or institution channels approached, 0 substantive replies and 0 joint proposals so far. The public layer is an editorial snapshot, not a real-time mirror of private work.
- [casos-vivos.md](casos-vivos.md): one card per public snapshot case, destination, next executable step and partner capability required.
- [reanalises/dossies-laterais-2026-12-24.md](reanalises/dossies-laterais-2026-12-24.md): eight investigated dossiers beyond the 47-case snapshot.
- [depositos.md](depositos.md): all 27 public records with a DOI, one row each, with type and what each one reports. Every record is CC BY 4.0 and states the limit of what it measured.
- [o-que-erramos.md](o-que-erramos.md): public corrections, including 188 and 233.
- [LICENSE](LICENSE) and [CITATION.cff](CITATION.cff): reuse and citation terms.

## What each case gets

Smallest testable claim, rival explanation with a different prediction, prior negative attempts, named public data, what computation already settles, feasibility gates, and the minimum decisive experiment for what survives. Execution capacity and opportunity are assessed separately. Divergence between independent readers is recorded as data.

## Decisive-test designs ready to share

- [281, sarcalumenin protein test](casos/281-sarcalumenin-decisive-test.md)
- [144, HSP70 trans-splicing donor test](casos/144-hsp70-trans-splicing-decisive-test.md)
- [233, neuronal field and MRI phase in sleep](casos/233-neuronal-field-mri-phase-sleep.md)
- [239, telomere-tipped T-DNA in fungi](casos/239-telomere-tipped-tdna-fungi-decisive-test.md)
- [324, Tetraneura cassette RNA in roots](casos/324-tetraneura-cassette-rna-decisive-test.md)
- [25, LINC03112 peptide](casos/25-linc03112-decisive-test.md)

## Funding clarity

Anthropic's programme funds eligible institutions, not this Observatory directly. Any role for Vini Buri as an external collaborator depends on programme rules and on written agreement with the eligible institution before submission, covering role, remuneration, authorship and data access. No discovery and no personal grant amount is promised here.

## Pages

- Narrative page: https://viniburilux.github.io/conjectures-observatory/
- Verdicts by conjecture, one row per conjecture with a recorded state: https://viniburilux.github.io/conjectures-observatory/resultados/
- Institutional page: https://viniburilux.github.io/conjectures-observatory/institucional/

Built by Vini Buri with AI agents under human direction and audit. Public layer: method, sources, identified data, limitations, results and corrections. Working notes that are not ready for publication stay out of this repository.
