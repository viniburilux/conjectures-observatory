# 322 — Pré-registro: replicação independente do lead VPS4 (2026-12-27)

Registrado antes de qualquer contagem nova deste desenho. Este documento
congela datasets elegíveis, detector, referências, amostragem, métricas,
critérios, desfechos e regra de decisão. Depois do congelamento (hash no
`.sha256` ao lado), nada aqui muda: emendas, se houver, são datadas e
declaradas antes do resultado que afetam, como no pré-registro de
2026-12-27 da transferência de sítios.

Escopo: nada público, nenhum contato externo, nenhuma escrita no repo
público. Só o repo privado e o registro interno.

## 1. O que está sendo testado

Lead herdado de `caso-322-investigacao-profunda-2026-12-27/`: em PRJNA526245
(HCT116, siRNA VPS4A+B, Ion Torrent), a métrica secundária de sítios-motivo
deu 3,24x (21,3/M em siCTRL vs 69,2/M em siVPS4AB), com controle interno de
1,51x — um fio acima do portão 0,67–1,5 — e desfecho primário por candidatos
transferidos inconclusivo (zero sítios candidatos). O lead, na forma em que
foi registrado, é direcional: **perder VPS4 aumenta deleções internas com
motivo [G/T]|[A/C]**, com junções-controle estáveis.

Pergunta deste desenho: **essa direção aparece fora do PRJNA526245?**

O que este desenho não testa: se MITD1 corta RNA; se o eixo é MITD1–ESCRT em
vez de estado celular (estresse, inflamação, morte, isoformas). Os mesmos
rivais e confundidores declarados no documento 03 do pacote valem aqui.

## 2. Classificação obrigatória de cada conjunto

- **Replicação independente (RI)**: estudo, laboratório e amostras distintos,
  sem reads compartilhados com o PRJNA526245, com perturbação de VPS4
  (knockdown, knockout ou dominante-negativo).
- **Confirmação em outro recorte dos mesmos dados (CR)**: mesmo estudo,
  outras condições/réplicas/siRNAs. Não é replicação independente.
- **Extensão do eixo (EX)**: perturbação de outro nó do ESCRT-III
  (CHMP2A, CHMP1A, CHMP2B, CHMP7, IST1, TSG101). Testa generalidade do eixo,
  não a manipulação de VPS4.
- **Evidência ortogonal (OR)**: dados que não medem scars (co-dependência
  DepMap). Não pode replicar o lead; entra como contexto mecanístico.

## 3. Datasets elegíveis (busca de 2026-12-27, antes de qualquer contagem)

Busca registrada, executada nesta data: ENA Portal API (`result=read_run` e
`read_study`, campos de título de amostra/estudo) para os termos `VPS4`,
`VPS4A`, `VPS4B`, `ESCRT`, `CHMP`, `IST1`, `TSG101`; GEO via E-utilities
(`db=gds`) para `VPS4A`, `VPS4B`, `VPS4`, `IST1 knockdown`, `CHMP2A`. Nenhum
contato externo, nenhum download de reads nesta fase.

### 3.1 Primários — replicação independente

**P1. GSE328591 / PRJNA1455708 — KMR46, DN-VPS4A (RI).**
Camundongo, rabdomiossarcoma KMR46, VPS4A E228Q dominante-negativo induzido
por dox vs GFP induzido por dox, 3 réplicas cada, NovaSeq 2x150.
Por que elegível: é a única perturbação **de VPS4** com RNA-seq bulk e
controle pareado, fora do PRJNA526245, em linhagem diferente. O braço WT
(Dox vs DMSO) existe no mesmo estudo e serve de controle interno de
doxiciclina/transgene.
Confundidores declarados: DN (não knockdown), espécie distinta (referência
de camundongo), linhagem de sarcoma, dox.
Runs: GFP `SRR38198020, SRR38198019, SRR38198018`; DN `SRR38198023,
SRR38198022, SRR38198021`. Controles WT: `SRR38198008/07/06` (Dox),
`SRR38198017/16/15` (DMSO) — executados só se houver tempo.

**P2. GSE328591 — KMR19, DN-VPS4A (RI, segunda linhagem do mesmo estudo).**
Mesma perturbação, outra linhagem. Runs: GFP `SRR38198026, SRR38198025,
SRR38198024`; DN `SRR38198029, SRR38198028, SRR38198027`.
Classificação honesta: independente da linhagem KMR46 e independente do
PRJNA526245, mas do mesmo estudo/laboratório que P1 — por isso P1+P2 nunca
contam como dois estudos; contam como duas linhagens.

**P3. PRJNA749755 / GSE180834 — KPC, Vps4b KO (RI).**
Camundongo, células KPC de câncer pancreático, Vps4b knockout vs WT, 3
réplicas, NovaSeq, sem co-cultura de células T (braço de tumor).
Por que elegível: estudo, laboratório e sistema independentes; knockout
genético do parálogo, complementar ao siRNA do lead.
Confundidores declarados: KO de um só parálogo (não A+B), KO crônico, in
vivo-derivada, inflamação/autofagia a jusante do KO (o próprio estudo
descreve acúmulo de granzima B e lise).
Runs: WT `SRR15249687, SRR15249695, SRR15249661`; KO `SRR15249691,
SRR15249657, SRR15249665`.

### 3.2 Confirmação em outro recorte dos mesmos dados

**C1. PRJNA526245 — dose e parálogo (CR).**
Outros braços do mesmo estudo do lead: siVPS4A sozinho e siVPS4B sozinho
contra siCTRL, com 2 siRNAs por alvo. Testa especificidade dentro do próprio
dataset (se só o duplo sobe, o sinal é compatível com colapso ESCRT/estado;
se um parálogo isolado sobe com junções-controle estáveis, o sinal é mais
estreito).
Runs: siCTRL `SRR8700969, SRR8700978`; siVPS4A `SRR8700971, SRR8700989`;
siVPS4B `SRR8700973, SRR8700991`; NT `SRR8700968`.
Não é replicação independente e não entra na contagem de replicações.

### 3.3 Extensão do eixo

**S1. PRJNA734156 — CHMP2A knockdown/knockout em CW468 (EX).**
Humano, linhagem CW468, shCHMP2A (2) e sgCHMP2A (2) contra ShNT/SgNT (2 cada),
HiSeq 4000. CHMP2A é parceiro direto de ligação de MITD1 e núcleo do
ESCRT-III. Runs: `SRR14698255/56` (ShNT), `SRR14698257/58` (ShCHMP2A),
`SRR14698259/60` (SgNT), `SRR14698261/62` (SgCHMP2A).

**S2. PRJNA1392449 — Chmp7 shRNA em neurônios corticais (EX).**
Camundongo, 8 shChmp7 vs 8 scrambled, NovaSeq. Fica como reserva: só roda se
S1 fechar e ainda houver tempo.

### 3.4 Evidência ortogonal

**O1. DepMap (OR).** Co-dependência entre MITD1 e VPS4A/VPS4B em linhas
celulares (efeito CRISPR por gene). Não mede scars: entra como contexto, com
critério próprio (correlação de Pearson entre efeito gênico de MITD1 e de
VPS4A/VPS4B, contra distribuição nula de 1.000 pares aleatórios). Executado
só se os primários fecharem.

### 3.5 Triados e descartados nesta rodada

- PRJNA889413 (CHMP2B): genótipo de doença, não knockdown; compensação
  crônica. Fora.
- PRJNA476335 (CHMP1A null em iPSC/organoides): null crônico em sistema de
  diferenciação, Ion Torrent, sem controle agudo pareado. Fora desta rodada.
- Replogle 2022 (K562 CRISPRi IST1/VPS4A): 3'/UMI, junções esparsas; é a
  própria fonte do >30x da página, não replicação. Fora.
- Direct RNA K562 (ERR6053089–92): exige calibração sintética própria.
  Fora.
- ENCODE K562 shRNA (SRP013565) e SW480 (SRP511028): subconjuntos citados
  pela página sem runs nomeados; identificar runs seria auditoria da página,
  não held-out. Fora.
- Demais hits de ENA/GEO com "VPS4" no título são VPS45 (outra proteína),
  organismos não-mamíferos, ou CRISPR screens sem RNA-seq. Fora.

## 4. Congelamento técnico

- Detector: `detector.py` do pacote 322, copiado verbatim. SHA-256
  `cc2ea7e1668dac47313369720c9546fd44b2a3f6c23cb0d10d69369b3eae718a`,
  idêntico à entrada `./congelado-2026-12-24/detector.py` do `SHA256SUMS` do
  pacote. Nenhuma definição alterada (MAPQ≥30, deleção 10–1000 nt, âncoras
  ≥25, exclusão ±5 nt de fronteira de éxon, motivo [G/T]|[A/C] nos dois
  cortes, micro-homologia 0–2 com refinamento).
- Alinhador: minimap2 2.28, `-ax sr -t 2 --secondary=no`, mesmo comando do
  protocolo congelado. Binário SHA-256
  `56e910107685c2448c5b673e094098bfdf70472bfa46f0b38c617edb8438e0dd`.
- Referências: Ensembl release 112, transcrito protein_coding mais longo por
  gene, construídas por `preparar_referencia_112.py` (mesma lógica do
  `preparar_referencia.py` do pacote; para humano o build reproduz byte a
  byte os hashes congelados do pacote).
  - Humano (GRCh38): entradas `0bb3012f…` (cDNA) e `8c87436b…` (GTF);
    derivados `1aa458d9…` (fa), `daf10def…` (meta), `669991d9…` (exons).
  - Camundongo (GRCm39): entradas `c42cbf35…` (cDNA) e `a1ad4101…` (GTF);
    derivados `7b1c83be…` (fa), `3c14b509…` (meta), `567a99ab…` (exons).
- Amostragem: **1.000.000 de reads R1 por run**, lidos do início do arquivo,
  igual ao protocolo do lead. Runs de 2x150 usam só R1.
- Pipeline: `pipeline.py` (SHA-256 registrado no `SHA256SUMS` desta pasta).
  Ele só encadeia download ENA, alinhamento e o detector congelado; não
  altera nenhuma definição. A contagem é fatiada e retomável, e cada fatia
  usa `candidates_from_sam` do detector sem modificação.
- Validação do pipeline: antes das contagens novas, o pipeline rodou em
  `SRR8700969` (run já contado e congelado no pacote), 1M reads R1, e o
  resultado foi comparado com `vps4-contagem.json`: sítios-motivo 9/9,
  sítios-controle 22/22, reads-motivo 10/10, reads-controle 25/25,
  reads mapeados 628.543 contra 628.567 (diferença de 24 reads, 0,004%,
  atribuída ao conjunto de reads do download antigo). Nenhuma divergência
  em nenhuma métrica de sítio. Pipeline validado em 2026-12-27, antes da
  primeira contagem nova.

## 5. Métricas, desfechos e critérios

Métrica primária, por run: **reads em sítios-motivo por milhão de reads
mapeados com MAPQ≥30**; mesma métrica para sítios-controle. Razão = braço
perturbado / braço controle. Razão-de-razões = razão-motivo / razão-controle.

Desfecho **primário** de cada conjunto: razão-motivo ≥ 2,0 com
razão-controle entre 0,67 e 1,5 (mesmo critério do pré-registro do lead).

Desfechos **secundários** declarados: (a) razão-controle isolada; (b)
razão-de-razões; (c) knockdown verificado por reads do gene-alvo por milhão
(perturbado ≤ 0,6x controle); (d) consistência entre réplicas (sinal presente
em ≥2 de 3 réplicas).

Veredito por conjunto:

- **replicou**: razão-motivo ≥2,0, razão-controle 0,67–1,5, knockdown
  verificado (quando aplicável), e ≥30 reads-motivo somados no braço
  controle (piso de poder).
- **não replicou**: razão-motivo entre 0,8 e 1,25, razão-controle 0,67–1,5,
  knockdown verificado e ≥30 reads-motivo no braço controle.
- **inconclusivo**: qualquer outra combinação, incluindo piso de poder não
  atingido, knockdown não verificado, controle interno fora do portão, ou
  razão entre 1,25 e 2,0.

Piso de poder, declarado antes: 30 reads-motivo no braço controle agregado.
Abaixo disso o conjunto não pode produzir veredito negativo.

## 6. Regra de decisão agregada

- **Replicado**: ≥2 conjuntos de replicação independente com veredito
  "replicou" (P1/P2 contam como um estudo; P1 ou P2 + P3 contam como dois).
- **Não replicado**: ≥2 conjuntos independentes com "não replicou" e nenhum
  "replicou" com poder adequado.
- **Misto**: um replicou e outro não replicou — reportar por contexto, sem
  média.
- **Inconclusivo**: qualquer outro estado.

C1 nunca entra nessa conta; S1/S2 são relatados como eixo, não como
replicação; O1 é contexto.

## 7. Matriz de interpretação pré-comprometida

1. P1/P3 sobem com controle estável → a direção do lead generaliza para
   camundongo, DN e KO, em dois sistemas independentes; o 3,24x deixa de ser
   anomalia de plataforma/linhagem. Não vira mecanismo MITD1.
2. Sobe só o motivo e sobe o controle → efeito de estado (degradação,
   isoforma, morte); não sustenta especificidade de motivo.
3. Nenhum sobe com poder adequado → o lead não generaliza além de
   HCT116/Ion Torrent; reportar como específico de contexto, e a peça para a
   Anthropic não pode citá-lo como replicado.
4. Knockdown/DN não verificado → inconclusivo, nunca "não replicou".
5. S1 (CHMP2A) sobe com controle estável e P1/P3 não → o eixo ESCRT-III
   importa, mas não a manipulação de VPS4; compatível com o >30x de K562 ser
   específico daquele desenho.

## 8. Regras de parada (anti-mineração)

- Nenhum dataset fora da lista da seção 3 entra nesta rodada. Se aparecer um
  candidato novo, ele é registrado como "visto em 2026-12-27, fora do
  congelamento" e só entra em rodada futura com pré-registro próprio.
- Nenhum limiar muda depois de ver contagem. Qualquer corte alternativo
  (≥3 reads, outro comprimento, outro painel) é rotulado exploratório e
  reportado à parte.
- Não se troca um conjunto que falhou por outro "parecido" para buscar
  significância.
- Conjunto não executado por tempo é "não executado", nunca "inconclusivo".

## 9. Limites declarados

- Referência de camundongo: o detector foi calibrado em transcriptoma
  humano. A troca de referência é mudança de insumo, não de definição, mas
  pode alterar o fundo de isoformas. Por isso P1–P3 são replicação
  direcional, não comparação de magnitude com o 3,24x.
- Plataformas distintas (Ion Torrent vs NovaSeq) e comprimentos distintos
  (200 vs 150 nt): razões são comparadas dentro de cada conjunto.
- Um único par de linhagens murinas de sarcoma e uma de pâncreas não
  representam "célula humana" nem "célula de câncer" em geral.
- A busca é a registrada na seção 3; ausência de outro dataset é resultado de
  busca, não prova de inexistência.

## 10. Ordem de execução

1. Validação do pipeline em `SRR8700969` contra `vps4-contagem.json`.
2. P1 (KMR46) → 3. P3 (KPC) → 4. C1 (paralelos) → 5. P2 (KMR19) →
6. S1 (CHMP2A) → 7. O1 (DepMap), se houver tempo.
Controles WT do GSE328591 entram depois de P2, se houver tempo.

## Emenda 1 (2026-12-27, antes de qualquer contagem nova)

Duas limitações encontradas ao conferir as contagens congeladas do lead:

1. No `vps4-contagem.json`, reads do gene-alvo VPS4B são 0 em todos os quatro
   runs (VPS4A tem 8–22 por milhão). Com `--secondary=no` e MAPQ≥30, reads de
   parálogos próximos caem; logo o knockdown de VPS4B não é verificável por
   reads. Consequência declarada antes de contar: em C1, o braço siVPS4B é
   **exploratório por construção** e não pode gerar veredito "não replicou";
   o braço siVPS4A usa VPS4A como verificação de knockdown.
2. Para P1/P2 (DN-VPS4A) a verificação de perturbação é por expressão do
   transgene/estado, não por queda do alvo: aceita-se como verificação o
   contraste WT+Dox vs WT+DMSO quando esses runs rodarem, e a ausência de
   queda de Vps4a não invalida o conjunto (dominante-negativo não reduz mRNA).

Nada mais muda: detector, referências, amostragem, métricas, critérios,
piso de poder e regra de decisão seguem como acima.
