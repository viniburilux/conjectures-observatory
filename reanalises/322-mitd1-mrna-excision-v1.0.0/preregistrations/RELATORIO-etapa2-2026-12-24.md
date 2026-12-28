# 322 etapa 2 — held-out MITD1 fora do SRP278535: busca registrada + execução (2026-12-24)

Nada enviado a parceiro. Sem push/spine. Pré-registro:
`PRE-REGISTRO-etapa2-heldout.md` (+ triagem). Busca: `results/etapa2-busca-registrada.json`.
Execução: `executar_etapa2.py` (detector congelado da etapa 0) →
`results/etapa2-contagem.json` (sha256 305ef0c83eea448e7bc09247b61cb29f7b74e282ea84fce83a234efef7a1b1ba)
e `results/etapa2-resumo.json`.

## Busca registrada (ENA, SRA, GEO)
16 termos (MITD1, IST1, VPS4A/B, CHMP1A-7, ESCRT), humano RNA-seq.
- MITD1 ENA: 9 runs em 2 estudos. PRJNA658813 é a descoberta SRP278535
  (mesmos runs): excluído. **PRJNA886429 elegível e topo pela regra**:
  786-O (ccRCC), siMITD1 rep1-3 (SRR21782184/83/82) vs sicontrol rep1-3
  (SRR21782187/86/85), bulk paired, ~22-23M reads/run, first_public 2025-10-23.
- ESCRT elegíveis registrados, não executados: PRJNA526245 (siVPS4A/B/AB),
  PRJNA734156 (sg/shCHMP2A), PRJNA476335 (CHMP1A null), PRJNA889413 (CHMP2B).
  IST1: hits são TWIST1/MIST1/GIST1 por substring, nenhum IST1 real.
  CHMP1B/3/4A/4B/4C/5/6 e ESCRT: 0 runs ENA.

## Execução no held-out (mesmo detector, 2M reads R1/run)
Ensembl 112, transcrito protein_coding mais longo/gene, minimap2 sr,
exclusão ±5 nt de fronteira de éxon, painel top-2000 por média nos 6 runs
(~68% dos mapeados), sítio único/run.

| condição | run | mapeados MAPQ≥30 | reads painel | sítios motivo painel | taxa motivo/M | sítios controle | taxa controle/M | reads MITD1 |
|---|---|---|---|---|---|---|---|---|
| siMITD1 rep1 | SRR21782184 | 1.443.151 | 991.649 | 54 | 54,5 | 114 | 115,0 | 15 |
| siMITD1 rep2 | SRR21782183 | 1.443.342 | 989.797 | 67 | 67,7 | 143 | 144,5 | 7 |
| siMITD1 rep3 | SRR21782182 | 1.440.292 | 987.205 | 44 | 44,6 | 117 | 118,5 | 9 |
| sicontrol rep1 | SRR21782187 | 1.426.806 | 967.024 | 53 | 54,8 | 143 | 147,9 | 36 |
| sicontrol rep2 | SRR21782186 | 1.428.464 | 966.790 | 59 | 61,0 | 127 | 131,4 | 49 |
| sicontrol rep3 | SRR21782185 | 1.429.413 | 969.367 | 47 | 48,5 | 122 | 125,9 | 29 |

Knockdown presente: reads MITD1 médios 10,3 (si) vs 38,0 (controle), razão
0,27, contagens pequenas mas consistentes nas 3 réplicas.

## Critério pré-registrado: NULO INFORMATIVO (não apoia held-out)
- RR motivo si/controle = **1,01** (critério de apoio ≤0,5) — falha, no meio
  da faixa 0,5-1,5 definida antes como "nulo informativo contra efeito
  grande fora de T24".
- RR junções controle = 0,93, dentro de 0,67-1,5: biblioteca comparável.
- Controle com 47-59 sítios motivo/réplica (≥20): não é subdimensionado.
  Taxa controle ~48-61/M painel, mesma ordem da etapa 0 em T24 (NC 146/M,
  si 106-140/M com nosso detector), ou seja o ensaio enxerga sítios-motivo
  em 786-O e eles não caem com knockdown de MITD1 verificado.

## Leitura honesta
Segundo contexto independente sem queda: K562 CRISPRi da página (RR 0,78) e
agora 786-O siRNA com 3 réplicas (RR 1,01), somados à etapa 0 onde a razão
pré-registrada também não se reproduziu no próprio SRP278535 com nosso
detector. Isso não prova que scars não existam nem que MITD1 nunca participe
(linhagem, siRNA único sem rescue, head R1 2M, detector com contaminação
conhecida de 17% controle→motivo diluindo razões), mas efeito grande e geral
de MITD1 sobre sítios-motivo fica sem apoio fora de T24. Não imputa erro nem
má-fé à página.

## Próximo, sem parceiro
1. ESCRT held-out já triado: PRJNA526245 siVPS4A/B/AB com o mesmo detector
   (direção secundária pré-registrada), emenda de execução antes de contar.
2. Bancada decisiva segue a desenhada (linhagem limpa, rescue WT vs mutante
   catalítico); dependência é parceiro, e o held-out nulo muda o peso da
   conversa: replicar T24 limpo vem antes de mecanismo.
