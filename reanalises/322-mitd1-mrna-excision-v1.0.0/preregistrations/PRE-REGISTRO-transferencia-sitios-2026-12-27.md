# 322 — Pré-registro: transferência de sítios candidatos (2026-12-27)

Registrado antes de qualquer contagem nova nesta investigação. Agregados
anteriores já eram conhecidos (SRP278535 razão 0,836; PRJNA886429 RR 1,01);
listas de sítios por run nunca foram guardadas nem examinadas. Este desenho
testa se o fundo do detector diluiu um sinal concentrado em sítios exatos.

## Motivação quantitativa
Página oficial: contagem só-motivo 117 (NC) e 47 (BLANK) vs 7,7-13,9
(siMITD1) sítios/M reads de painel; taxas do painel por modelo de mistura.
Nosso detector bruto, painel top-2000: NC 146,0, BLANK 146,1, si média
122,0/M. Se sinal verdadeiro caísse à razão publicada (0,098) sobre um
fundo constante B, os números implicam sinal NC ≈26,6/M e fundo
B ≈119,4/M (82% do NC). Correção só por contaminação sintética
(17,1% controle→motivo) move a razão de 0,836 para 0,820: insuficiente.
Logo, ou nosso fundo é muito maior que o do programa original, ou o sinal
não está nos sítios que contamos.

## Detector e dados (congelados)
- Mesmo detector v1 (detector.py, minimap2 2.28 -ax sr --secondary=no,
  Ensembl 112 transcrito protein_coding mais longo/gene, MAPQ≥30,
  deleção 10-1000 nt, âncoras ≥25, exclusão ±5 nt de fronteira de éxon,
  motivo [G/T]|[A/C] nos dois cortes, micro-homologia 0-2 com refinamento).
- Única mudança de saída: guardar sítios com contagem de reads por run.
- Subamostra: primeiros 2.000.000 reads R1 por run, como antes.
- Conjuntos: SRP278535 (T24: NC, BLANK, si1-3); PRJNA886429 (786-O:
  siMITD1 rep1-3, sicontrol rep1-3); PRJNA526245 (HCT116 siVPS4A/B/AB e
  controles, runs conforme metadados ENA; condições definidas pelos
  metadados antes de contar).

## Definição de sítios candidatos (só controles T24)
Candidato primário: sítio-motivo com ≥2 reads somando NC+BLANK e ≥1 read
em cada um dos dois controles. Definição usa apenas controles; siT24,
786-O e VPS4 não participam da definição.
Controle interno pareado: sítios-controle (sem motivo) com o mesmo critério
≥2 reads e presença nos dois controles T24.

## Métricas e critérios
Para cada conjunto, taxa = reads em sítios candidatos por milhão de reads
mapeados MAPQ≥30; razão entre condições; mesma métrica para sítios-controle.
1. T24 (auditoria, resultado agregado já conhecido): sinal concentrado se
   razão si/NC ≤0,40 nos candidatos E razão si/NC dos sítios-controle
   entre 0,67 e 1,5. Se candidatos também ficarem >0,67, fundo não explica
   sozinho a não-reprodução neste detector.
2. 786-O (held-out): apoio a efeito MITD1 geral se RR si/controle ≤0,5 nos
   candidatos com controle interno 0,67-1,5; nulo informativo se RR entre
   0,8 e 1,25 com ≥20 reads candidatos no braço controle; fora disso,
   inconclusivo/exploratório.
3. PRJNA526245 VPS4 (ESCRT): página relata CRISPRi de IST1/VPS4A elevando
   scars >30x em K562. Apoio ao eixo ESCRT se siVPS4A+B/controle ≥2,0 nos
   candidatos com controle interno 0,67-1,5. Sem elevação (0,8-1,25) enfraquece
   generalidade do eixo; não testa MITD1 diretamente. Morte celular/
   inflamação em HCT116 VPS4A+B é confundidor declarado.
- Knockdown medido por reads do gene alvo/mapeados em cada run.
- Qualquer outra fatia (limiar ≥3, genes, comprimento) é exploratória,
  rotulada, fora dos critérios.

## Interpretação pré-comprometida
- T24 concentra + 786-O nulo + VPS4 sobe: sinal T24/ESCRT real sob este
  detector, efeito MITD1 não geral; conjectura estreita para contexto.
- T24 não concentra: nossa não-reprodução não é só diluição; diferença está
  em painel/programa/definição ou no experimento original.
- T24 concentra + 786-O cai: apoio forte e geral a MITD1.
- VPS4 não sobe: eixo ESCRT da página não generaliza para HCT116 siRNA.

## Emenda 1 (2026-12-27, antes de examinar qualquer lista de sítios)
As listas de sítios por run já existem nos JSON congelados de 2026-12-24
(contagem-cega.json, etapa2-contagem.json), sem contagem de reads por sítio.
Para não recontar o que já está congelado, a definição primária passa a:
candidato = sítio-motivo presente em NC E em BLANK (listas existentes);
controle interno = sítio-controle presente em NC E em BLANK. Métrica:
sítios candidatos presentes por milhão de reads mapeados MAPQ≥30, por run.
Critérios e limiares inalterados. PRJNA526245 será contado com o mesmo
detector, guardando listas de sítios. A definição ≥2 reads fica como
exploratória futura se houver recontagem com reads por sítio.

## Emenda 2 (2026-12-27, antes de qualquer resultado VPS4)
PRJNA526245 é Ion Torrent single-end (metadados ENA), perfil de erro
distinto (homopolímeros) e download lento nesta máquina (84 MB em 280 s
sem completar 2M reads do primeiro run). Escopo primário VPS4 reduzido
antes de ver resultado: 1M reads/run, siCTRL#1 reps 1-2 (SRR8700969,
SRR8700978) vs siVPS4AB#1 reps 1-2 (SRR8700975, SRR8700984). Comparação
só dentro do conjunto, mesma profundidade; critério ≥2,0 e controle
interno inalterados. Demais condições viram exploratórias se executadas.
Plataforma distinta é confundidor declarado: elevação ou ausência aqui
não é comparável em magnitude aos conjuntos Illumina.
