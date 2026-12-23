# Conjecture 273: Detection in adult inner-ear matrices, not cell-type enrichment

[English](#english) · [Português](#português)

## English

**Count-matrix check, 23 December 2026.** Each of the five main targets in [Claude Conjecture 273](https://conjectures.claude.com/genome-gazing/273) had a positive count somewhere in six deposited adult mouse inner-ear matrices. This checks detection, not cell-type enrichment.

We read the feature, barcode and sparse-count files for adult cochlear and utricular samples from [GSE274279](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE274nnn/GSE274279/suppl/filelist.txt) and [GSE283534](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE283nnn/GSE283534/suppl/filelist.txt). The six matrices contain 13,688 barcodes. We counted barcodes with a positive entry for each target within each matrix. `Lrrc77` was counted using the matrix alias `Gm29133`, verified by [MGI](https://www.informatics.jax.org/marker/MGI:5579839). The five main targets are `Kif28`, `Ofcc1`, `Lrrc77`, `E230025N22Rik` and `Gm32742`.

Matrix barcodes are not independent animals. These counts lack linked cell-type and biological-sample labels at barcode level, so they do not reproduce the proposed 14–26-fold enrichment or test evolutionary co-loss. They should not be read as showing expression in every sample.

## Português

**Checagem de matrizes, 23 de dezembro de 2026.** Cada um dos cinco alvos principais da [Conjectura 273](https://conjectures.claude.com/genome-gazing/273) teve contagem positiva em ao menos uma de seis matrizes depositadas do ouvido interno de camundongos adultos. Isso verifica detecção, não enriquecimento por tipo celular.

Lemos os arquivos de genes, barcodes e contagens esparsas de amostras adultas de cóclea e utrículo de [GSE274279](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE274nnn/GSE274279/suppl/filelist.txt) e [GSE283534](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE283nnn/GSE283534/suppl/filelist.txt). As seis matrizes têm 13.688 barcodes. Contamos os barcodes com entrada positiva para cada alvo em cada matriz. `Lrrc77` foi contado pelo sinônimo `Gm29133`, verificado no [MGI](https://www.informatics.jax.org/marker/MGI:5579839). Os cinco alvos principais são `Kif28`, `Ofcc1`, `Lrrc77`, `E230025N22Rik` e `Gm32742`.

Barcodes das matrizes não são animais independentes. Sem vínculo entre cada barcode, tipo celular e amostra biológica, as contagens não reproduzem o enriquecimento de 14 a 26 vezes nem testam perda evolutiva conjunta. Também não mostram expressão em todas as amostras.
