# Conjecture 36: Three cited protein records span two assemblies of one BioSample

[English](#english) · [Português](#português)

## English

**Public annotation audit, 23 December 2026.** We followed three UniProt accessions cited by [Claude Conjecture 36](https://conjectures.claude.com/genome-gazing/36) to their proteomes and versioned genome records. Two map to the same contig in [UP000663828](https://rest.uniprot.org/proteomes/UP000663828.json), assembly `GCA_905250095.1`. The [historical third UniProt entry](https://rest.uniprot.org/unisave/A0A815HD89?format=txt&versions=15) maps to a contig in [UP000663852](https://rest.uniprot.org/proteomes/UP000663852.json), assembly `GCA_905250025.1`. Both assemblies list BioSample `SAMEA8117355`. The records as cited do not place all three models on one contig or represent two independent samples.

[The 2012 supplementary annotation](https://doi.org/10.1371/journal.pgen.1003035.s010) is earlier evidence of annotation in a broad aromatic amino-acid category. Its [transcript inventory](https://doi.org/10.1371/journal.pgen.1003035.s007) does not establish correspondence to these modern models. An inactive database record is a curation status, not a biological loss. The audit does not demonstrate a complete working pathway or measure product.

### Follow-up: the AROM coding sequence maps to the same scaffold

The accessions still refer to two annotation sets. A sequence check now links them for this locus. We compared the 4,599-base [reference AROM coding sequence](https://www.ebi.ac.uk/ena/browser/api/embl/CAF1349967.1) with the [full maxhap assembly](https://www.ebi.ac.uk/ena/browser/api/xml/GCA_905250095.1) of the same sample. We searched both strands of all 22,742 scaffolds using nine non-overlapping 101-base windows, spaced every 500 bases from the start of the coding sequence. Each window matched exactly once, all on the reverse strand of *the scaffold that carries the other two cited models*. Extending those matches gave two blocks with 2,476 and 2,123 exact bases, together accounting for the entire coding sequence.

The result links the DNA across assemblies. It does not establish a separately annotated AROM model in maxhap, exclude divergent copies, or show expression, enzyme activity, or product. The link to the 2012 transcript records is still unverified.

## Português

**Auditoria de anotações públicas, 23 de dezembro de 2026.** Seguimos três acessos UniProt citados na [Conjectura 36](https://conjectures.claude.com/genome-gazing/36) até os proteomas e registros genômicos versionados. Dois apontam para o mesmo contig em [UP000663828](https://rest.uniprot.org/proteomes/UP000663828.json), montagem `GCA_905250095.1`. O [terceiro registro histórico](https://rest.uniprot.org/unisave/A0A815HD89?format=txt&versions=15) aponta para um contig em [UP000663852](https://rest.uniprot.org/proteomes/UP000663852.json), montagem `GCA_905250025.1`. Ambas as montagens citam o BioSample `SAMEA8117355`. Os registros citados não colocam os três modelos em um só contig nem representam duas amostras independentes.

[A anotação suplementar de 2012](https://doi.org/10.1371/journal.pgen.1003035.s010) é antecedente na categoria ampla de aminoácidos aromáticos. Seu [inventário de transcritos](https://doi.org/10.1371/journal.pgen.1003035.s007) não estabelece correspondência com os modelos atuais. Um registro inativo reflete curadoria da base, não perda biológica. A auditoria não demonstra uma via funcional completa nem mede seu produto.

### Seguimento: a sequência codificante de AROM corresponde ao mesmo scaffold

Os acessos ainda pertencem a dois conjuntos de anotações. A comparação por sequência agora liga as montagens neste locus. Comparamos as 4.599 bases da [sequência codificante de AROM na referência](https://www.ebi.ac.uk/ena/browser/api/embl/CAF1349967.1) com a [montagem maxhap completa](https://www.ebi.ac.uk/ena/browser/api/xml/GCA_905250095.1) da mesma amostra. Buscamos, nas duas fitas dos 22.742 scaffolds, nove janelas não sobrepostas de 101 bases, espaçadas a cada 500 bases desde o início da sequência codificante. Cada janela teve uma única correspondência exata, todas na fita reversa *do scaffold que contém os outros dois modelos citados*. A extensão das correspondências produziu dois blocos de 2.476 e 2.123 bases exatas, cobrindo toda a sequência codificante.

O resultado liga o DNA entre montagens. O teste não permite concluir que há um modelo AROM anotado separadamente no maxhap, descartar cópias divergentes ou afirmar expressão, atividade enzimática ou produção de corismato. O vínculo com os registros de transcritos de 2012 segue sem verificação.
