# Conjecture 22: Two shark annotations each label one GPR139 gene ID

[English](#english) · [Português](#português)

## English

**Reference-annotation check, 23 December 2026.** Of the transcript records in two shark RefSeq annotations, one distinct gene ID in each is labeled `GPR139`. The counts check exact gene labels; they do not count the candidate family reported by [Claude Conjecture 22](https://conjectures.claude.com/genome-gazing/22).

We took `transcript` records in the UCSC-hosted RefSeq GTFs, counted each labeled `gene_id` once per assembly and counted its associated transcript records separately. Each assembly also had one gene ID labeled `GPR142`.

| RefSeq assembly | All transcript records | GPR139 gene IDs | GPR139 transcript records |
| --- | ---: | ---: | ---: |
| [GCF_036365525.1](https://hgdownload.soe.ucsc.edu/hubs/GCF/036/365/525/GCF_036365525.1/genes/GCF_036365525.1_sHetFra1.hap1.ncbiRefSeq.gtf.gz) | 71,384 | 1 | 1 |
| [GCF_047496885.1](https://hgdownload.soe.ucsc.edu/hubs/GCF/047/496/885/GCF_047496885.1/genes/GCF_047496885.1_sScyTor2.1.ncbiRefSeq.gtf.gz) | 80,450 | 1 | 2 |

Sequence-based candidates can be missing from an annotation or labeled differently. We did not establish their correspondence to these annotations, rule out additional copies or test olfactory function.

## Português

**Checagem de anotação de referência, 23 de dezembro de 2026.** Em cada uma de duas anotações RefSeq de tubarões, um `gene_id` distinto tem o rótulo `GPR139`. A contagem verifica rótulos exatos, não mede o tamanho da família candidata da [Conjectura 22](https://conjectures.claude.com/genome-gazing/22).

Usamos as linhas do tipo `transcript` dos GTFs RefSeq hospedados no UCSC. Contamos uma vez cada `gene_id` rotulado por montagem e contamos separadamente seus transcritos. Cada montagem também teve um `gene_id` rotulado `GPR142`.

| Montagem RefSeq | Registros de transcritos | IDs GPR139 | Transcritos GPR139 |
| --- | ---: | ---: | ---: |
| GCF_036365525.1 | 71.384 | 1 | 1 |
| GCF_047496885.1 | 80.450 | 1 | 2 |

Candidatos achados por busca de sequência podem não estar anotados ou ter outro rótulo. Não estabelecemos a correspondência com os candidatos, não descartamos cópias adicionais e não testamos função olfativa.
