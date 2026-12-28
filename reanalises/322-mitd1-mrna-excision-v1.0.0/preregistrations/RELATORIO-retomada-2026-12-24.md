# 322 — Relatório da retomada pós-restart (2026-12-24)

Nada enviado a parceiro. Sem push. Método e critérios: `PRE-REGISTRO-recount-subamostra.md`
(incl. Emendas 1 e 2), inalterados na retomada.

## O que faltava e o que foi executado
- A contagem existente era a tentativa abortada pré-Emenda 2 (só run cego A,
  1.223.436 reads, sem exclusão de fronteira de éxon). Arquivada como
  `results/contagem-cega-abortada-pre-emenda2.json`
  (sha256 37da46953f02c2cf40e1a312bf305ad16104a47f8623a4a59bb1b243e538eff3),
  não usada no unblind.
- Executada só a recontagem faltante: 5 runs cegos A–E, primeiros
  2.000.000 reads R1 cada, verificados por contagem; minimap2 2.28
  `-ax sr --secondary=no` contra transcrito protein_coding mais longo por
  gene (Ensembl 112), detector com exclusão ±5 nt de fronteira interna de
  éxon. Retomadas após restart reaproveitaram runs completos e prefixo de
  download já baixado (execução apenas; `recount.py`).
- Contagem congelada antes do unblind: `results/contagem-cega.json`
  sha256 29f943cafd793dcb1233c529a3cf5e0468177f9d1bf9b6cb29648ae6c7444059.
  Depois `unblind.py` → `results/resultado.json`.
- Limite de cegamento, honesto: procedural, não de pessoa (já declarado no
  pré-registro); além disso o arquivo `results/mapa-cego.json` existia em
  disco e foi lido no inventário da retomada, antes da recontagem. Nenhum
  limiar, detector ou painel foi alterado depois disso; os critérios são os
  pré-registrados. Tratar como auditoria com cegamento fraco, não cego forte.

## Números (painel top-2000 genes por média nos 5 runs; ~66,7% dos mapeados)
| condição | run | mapeados MAPQ≥30 | reads painel | sítios motivo painel | taxa motivo/M painel | sítios controle painel | taxa controle/M | reads MITD1 |
|---|---|---|---|---|---|---|---|---|
| BLANK | SRR12504982 | 1.581.465 | 1.053.952 | 154 | 146,1 | 210 | 199,3 | 43 |
| NC | SRR12504981 | 1.579.662 | 1.054.939 | 154 | 146,0 | 254 | 240,8 | 45 |
| MITD1si1 | SRR12504980 | 1.579.679 | 1.056.964 | 148 | 140,0 | 230 | 217,6 | 20 |
| MITD1si2 | SRR12504979 | 1.579.959 | 1.060.659 | 127 | 119,7 | 230 | 216,8 | 8 |
| MITD1si3 | SRR12504978 | 1.581.709 | 1.054.393 | 112 | 106,2 | 209 | 198,2 | 20 |

Calibração sintética (antes dos runs reais, com exclusão de éxon):
recall motivo 1269/2000 (63,5%), deleção controle classificada motivo
342/2000 (17,1%), intactos 0/2000 falso positivo
(`results/calibracao-sintetica.json`).

## Critério pré-registrado: NÃO reproduz nesta execução
- Razão média siRNA/NC (motivo) = 0,836 (critério ≤ 0,25) — falha.
- Razão média siRNA/BLANK (motivo) = 0,835 (critério ≤ 0,40) — falha.
- Junções controle: si/NC = 0,876 e si/BLANK = 1,058 (faixa 0,5–2,0) — passa.
- NC com 154 sítios motivo no painel (≥ 20): não é subdimensionado/inconclusivo
  pela regra do pré-registro. Taxa NC 146,0/M painel é da ordem da publicada
  (161/M), mas a queda com knockdown não aparece: si fica em 106–140/M.
- Knockdown presente nos dados: reads MITD1 si/NC = 0,355 e si/BLANK = 0,372
  (contagens pequenas: 8–20 vs 43–45 reads), então ausência de queda não se
  explica por knockdown ausente nesta subamostra.

## Dependências e limites
- Isto audita o pipeline no mesmo experimento (SRP278535), subamostra head
  R1 de 2M/run; não é replicação nem held-out. Head não é amostra aleatória.
- O resultado depende das escolhas congeladas: transcrito mais longo por
  gene (isoformas curtas geram deleções aparentes; mitigado, não eliminado,
  pela exclusão ±5 nt), painel top-2000 nosso, motivo com micro-homologia
  0–2 e refinamento de junção. A contaminação de deleções controle
  classificadas como motivo (17,1% nos sintéticos) dilui a razão motivo em
  direção à razão controle; é viés conhecido e não foi corrigido post-hoc.
- Não imputa erro nem má-fé à página: diz que, com este detector e esta
  subamostra, a razão pré-registrada não se reproduz.

## Próximo já executável (sem parceiro)
1. Etapa 1 do pré-registro original: busca registrada de held-out
   MITD1/ESCRT fora do SRP278535 (regra de escolha fixada antes de contar).
2. Se for aprofundar este experimento: emenda pré-registrada nova antes de
   contar, p.ex. profundidade maior/R2 ou referência isoform-aware, com
   critério declarado; não ajustar detector sobre estes números.
3. Exploratório barato sobre a contagem congelada (sem download): sobreposição
   de sítios motivo entre condições; rotulado exploratório, fora do critério.
