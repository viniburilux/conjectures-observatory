# 322 — Emenda pré-registrada da recontagem (2026-12-24, antes de contar)

Base: `../322-mitd1-mrna-excision/PRE-REGISTRO-recount.md` (critérios e limiares
inalterados). Esta emenda fixa a execução viável nesta máquina (6 GB RAM,
1,5 CPU) sem fingir a recontagem integral dos 108 M reads / 14,8 GB.

## Substituto nomeado (desvio declarado)
Recontagem cega em subamostra: primeiros 2.000.000 reads R1 de cada um dos
5 runs do SRP278535 (SRR12504978-82), streaming ENA, sem guardar FASTQ.
Head de arquivo não é amostra aleatória formal; mesmo comprimento nominal
nos 5 runs. Poder: taxa publicada NC 161 scars/M reads de painel; se o
painel cobrir >=25% dos reads mapeados, esperam-se dezenas de sítios no NC
antes da perda de sensibilidade do detector. Se NC tiver <20 sítios únicos
de motivo, o resultado é "subdimensionado/inconclusivo", não falha.

## Cegamento procedural
Runs renomeados A-E por script com semente 20261224; contagem e tabela
congeladas (sha256) antes de aplicar o mapa. Limite: o mesmo operador
escreveu o script; o cegamento é de procedimento, não de pessoa.

## Detector congelado
- Referência: Ensembl release 112 cDNA GRCh38, transcritos protein_coding,
  o mais longo por gene. Alinhador minimap2 2.28, `-ax sr --secondary=no`.
- Painel: 2.000 genes com maior média de reads primários mapeados nos 5 runs
  cegos (fixado antes de contar scars). Denominador: reads primários do painel.
- Candidato a deleção interna: (a) D no CIGAR de 10-1000 nt com >=25 bases
  alinhadas de cada lado; ou (b) alinhamento suplementar (SA) no mesmo
  transcrito e fita, âncoras >=25 nt, gap de 10-1000 nt entre segmentos,
  ordem consistente read/transcrito. MAPQ primário >= 30.
- Sítio = (gene, transcrito, início, fim da deleção), contado uma vez por run.
  Leitura primária: sítios únicos por milhão de reads do painel. Reads de
  scar reportados como secundário.
- Motivo scar: nos dois cortes, base anterior em {G,T} e base seguinte em
  {A,C} na sequência do transcrito; aceito se valer em algum deslocamento
  conjunto de -2..+2 nt (micro-homologia 0-2). Candidato sem motivo em
  nenhum deslocamento = junção controle interna.
- MITD1: reads primários no gene MITD1 / reads mapeados, por run.

## Calibração sintética (antes de abrir rótulos, antes dos runs reais)
2.000 reads simulados com deleção-motivo (150 nt, deleção 50-500 nt, erro
0,5%) e 2.000 reads intactos, de transcritos do painel provisório (genes
mais longos não; usar transcritos protein_coding aleatórios semente fixa).
Se recall do detector < 20% ou falso positivo em intactos > 1% dos reads,
declarar detector inadequado, registrar e não interpretar razões dos runs
reais como teste da página; emenda datada antes de qualquer nova contagem.

## Critérios (do pré-registro original, inalterados)
Pipeline auditado nesta subamostra se: razão média siRNA/NC <= 0,25 E
siRNA/BLANK <= 0,40 (sítios únicos/M painel), com junções controle entre
0,5 e 2,0 vs os dois controles. Fora disso, não reproduz nesta execução.
Isso audita pipeline no mesmo experimento; não é replicação nem held-out.
Etapa 1 (held-out MITD1/ESCRT fora do SRP278535) segue pendente de busca
registrada separada; nenhum parceiro contatado.

## Emenda 1 (2026-12-24, calibração sintética, antes dos runs reais)
Calibração inicial: recall motivo 651/2000 (32,6%), falso positivo em
intactos 0/2000, mas 710 reads scar caíram na classe controle porque o
alinhador estende as âncoras 0-2 nt para dentro da deleção (micro-homologia),
deslocando os dois cortes de forma independente. Correção congelada antes
de qualquer run real: refinamento de junção pela sequência do read —
procurar (s',e') com s' em [s-5,s+2], e' em [e-2,e+5], motivo válido em
(s',e') e 60-mer de junção do transcrito casando com o read (sentido do
transcrito) com <=2 mismatches; sítio refinado conta como motivo. Sem
refinamento, candidato segue controle. Validar em sintéticos motivo,
controle (deleção sem motivo) e intacto antes dos runs reais.
Janela de refinamento estreitada para micro-homologia 0-2 (s' em [s-2,s+2],
e' em [e-2,e+2]) e aceite só se mismatches da junção-motivo <= max(1,
mismatches da junção reportada). Calibração final antes dos runs reais:
scar-motivo recall 1338/2000 reads (66,9%; 23 caem em controle), deleção
controle sem motivo: 375/2000 classificados motivo (ambiguidade de
representação ±2 nt é em parte inerente à definição), intactos 0/2000
falso positivo. Detector simétrico entre runs; contaminação dilui a razão
motivo em direção à razão controle, viés conservador para o critério.

## Emenda 2 (2026-12-24, ainda cego, antes de qualquer rótulo aberto)
Primeira tentativa abortada: stream do run A caiu em 1.223.436 reads
(integridade não verificada) e a contagem cega mostrou candidatos demais
(652 sítios motivo/1,22 M reads) para a taxa publicada, compatível com
exon skipping de isoformas curtas contra o transcrito mais longo — a
definição da página exige deleção longe de sítios de splicing. Correções
congeladas antes de recontar, rótulos ainda fechados:
1. Excluir candidato com início ou fim a <=5 nt de fronteira interna de
   éxon do transcrito (GTF Ensembl 112, coordenadas no transcrito).
2. Download do head para arquivo com contagem verificada de 2.000.000
   reads e retry; run incompleto não entra.
3. Calibração sintética refeita com a exclusão (deleções sintéticas são
   intra-éxon por construção aleatória; recall pode cair se cair perto de
   fronteira, reportar).
