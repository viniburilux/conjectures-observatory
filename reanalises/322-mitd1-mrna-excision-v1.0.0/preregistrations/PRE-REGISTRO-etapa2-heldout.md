# 322 etapa 2 — busca registrada held-out MITD1/ESCRT (2026-12-24, antes de buscar/contar)
Nada enviar a parceiro. Sem push/spine. Critérios de leitura herdados do
pré-registro original etapa 1 (`../322-mitd1-mrna-excision/PRE-REGISTRO-recount.md`).

## Busca registrada
Bases: ENA Portal API (read_run), NCBI SRA via E-utilities, NCBI GEO (gds).
Termos por gene: MITD1, IST1, VPS4A, VPS4B, CHMP1A, CHMP1B, CHMP2A, CHMP2B,
CHMP3, CHMP4A, CHMP4B, CHMP4C, CHMP5, CHMP6, CHMP7, ESCRT; cruzados com
knockdown/siRNA/shRNA/CRISPR/KO/perturbation quando a base permitir.
Registrar por base/termo: data, nº de hits, estudos candidatos, incluídos e
excluídos com motivo (metadados apenas, sem abrir reads na triagem).

## Elegibilidade (fixada antes da busca)
- Humano, RNA-seq bulk (fora: single-cell/Perturb-seq/scRNA, matriz UMI sem
  junções, Replogle, SRP278535 descoberta, amplicon/ChIP/ATAC).
- Perturbação de MITD1 ou gene ESCRT acima (knockdown/KO/CRISPRi/shRNA/siRNA)
  com controle pareado no mesmo estudo e mesma linhagem.
- >=2 réplicas biológicas do braço perturbado OU >=2 guias/siRNAs distintos
  (critério original); FASTQ público acessível.
- Seleção se >1 elegível: (1) MITD1 antes de ESCRT; (2) mais réplicas/guias;
  (3) controle pareado mais limpo (mesma linhagem/batch); (4) estudo mais
  recente. Executar 1 estudo (o topo); demais ficam registrados.

## Execução se houver dado elegível
Mesmo detector/referência da recontagem etapa 0 (Ensembl 112, transcrito
protein_coding mais longo/gene, minimap2 sr, exclusão ±5 nt de fronteira de
éxon, motivo [G/T]|[A/C] com refinamento micro-homologia 0-2, sítio único/run).
Painel top-2000 genes por média nos runs do estudo (antes de contar scars).
Primeiros 2.000.000 reads R1/run (head; run menor entra inteiro e é declarado).
Reportar reads do gene-alvo perturbado vs controle (verificação da perturbação).

## Critério (original, sem ajuste)
- MITD1: apoia held-out se RR sítios-motivo/M painel (perturbado/controle)
  <=0,5 E RR junções controle em 0,67-1,5. RR 0,5-1,5 = nulo informativo
  contra efeito grande fora de T24. RR>1,5 = direção oposta.
- ESCRT (secundário, página sugere direção oposta p/ IST1/VPS4A): sinal de
  dependência se RR motivo fora de 0,67-1,5 com controle dentro da faixa;
  direção reportada como observada, sem virar critério MITD1.
- Controle (NC) com <20 sítios motivo no painel = subdimensionado/inconclusivo.
- Sem estudo elegível: o resultado é a ausência registrada; decisão vai p/ bancada.

## Triagem registrada (2026-12-24, metadados, antes de contar)
- MITD1 ENA: PRJNA658813 = descoberta SRP278535 (mesmos runs SRR12504978-80+):
  excluído. PRJNA886429 (786-O, siMITD1 rep1-3 vs sicontrol rep1-3, bulk
  paired, ~22-23M reads/run): elegível e topo pela regra (MITD1 primeiro).
- ESCRT elegíveis registrados, não executados nesta etapa: PRJNA526245
  (siVPS4A/B/AB, vários braços), PRJNA734156 (sg/shCHMP2A), PRJNA476335
  (CHMP1A null organoides/iPSC, controle pareado a confirmar), PRJNA889413
  (CHMP2B genótipos). IST1: hits ENA são TWIST1/MIST1/GIST1 (substring),
  nenhum IST1/ESCRT-I de verdade; CHMP1B/3/4A/4B/4C/5/6 e ESCRT: 0 runs ENA.
