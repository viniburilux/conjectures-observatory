# Relatórios da rodada 2026-12-24 / Round reports, 2026-12-24

Relatórios completos dos casos citados na nota de etapa 2. Método, critérios, resultados e limites por caso. Nenhum parceiro novo foi abordado nesta rodada.

## 101 Toxoplasma

## 101 — Relatório da retomada pós-restart (2026-12-24)

Nada enviado a parceiro. Sem push. Método e critérios:
`PRE-REGISTRO-heldout.md`, inalterados na retomada.

### O que faltava e o que foi executado
- Estado ao retomar: taquizoíto rep1 completo a 2M no `results/scan_run_log2.txt`;
  rep2 com head já baixado em `work/head.fq.gz` (2.012.553 reads
  descomprimíveis, header SRR40174704 conferido); demais amostras faltantes.
  O log da primeira tentativa (`scan_run_log.txt`) tinha reads parciais
  (1.181.388 e 666.890) e crash 403; não foi usado, exceto como registro.
- Executado só o faltante via `executar_faltante.py` (mesmos alvos 28-mer,
  classes e contagem de `scan_heldout.py`; salvamento incremental):
  rep2 contado do head existente, taquizoíto rep3 e bradizoíto rep1–rep3
  baixados por ranges do ENA. Todas as 6 amostras fecharam em exatamente
  2.000.000 reads R1 contados, header conferido por amostra.
- `results/scan_heldout.json` sha256
  f9cb5613b080b19612fb05e984eef6c7d3fd8ca3c3e4b64ef7a3359940d4a6f7;
  agregação por `agrega.py` → `results/agregado.json` sha256
  8d856f5f62bec9171a84b2074d99a881f06d9d390c35e4c8890d1887f2ddb555.

### Números (junção/fronteira, fração junção)
| amostra | curto 50–70 | longo 90–99 | longo 150–300 |
|---|---|---|---|
| taquizoíto rep1 SRR40174705 | 0/1660 (0,000) | 1702/344 (0,832) | 45446/5999 (0,883) |
| taquizoíto rep2 SRR40174704 | 0/1642 (0,000) | 1711/335 (0,836) | 46488/6044 (0,885) |
| taquizoíto rep3 SRR40174703 | 0/1661 (0,000) | 1700/327 (0,839) | 45444/5833 (0,886) |
| bradizoíto rep1 SRR40174702 | 0/2539 (0,000) | 1301/517 (0,716) | 39269/7535 (0,839) |
| bradizoíto rep2 SRR40174701 | 0/2529 (0,000) | 1445/522 (0,735) | 40057/7635 (0,840) |
| bradizoíto rep3 SRR40174700 | 0/2570 (0,000) | 1322/494 (0,728) | 39854/7754 (0,837) |

Agregado por estágio: taquizoíto curto 0/4963 (0,000), longo 150–300
137378/17876 (0,885); bradizoíto curto 0/7638 (0,000), longo 150–300
119180/22924 (0,839).

### Critério pré-registrado: APOIA a generalização do lado negativo
- Nos dois estágios: curto ≤ 0,20 com denominador ≥ 50 (0,000; 4963 e 7638)
  E longo 150–300 ≥ 0,80 (0,885 e 0,839). `apoia_generalizacao: true`.
- Não enfraquece: nenhum estágio com curto ≥ 0,50; na verdade zero reads de
  junção curta em 12M reads, com fronteira abundante e junção longa alta,
  ou seja, o ensaio detecta splicing onde ele existe e não detecta nos
  íntrons curtos nem em bradizoíto, estágio assexuado não testado antes.

### Dependências e limites
- Held-out em relação ao nosso scan de 2026-12-23 e extensão de estágio
  (bradizoíto); os 31 runs assexuados da página não são nomeados, logo não
  há garantia de que este estudo (PRJNA1513076) esteja fora deles.
- Só o lado negativo foi testado: não há braço oocisto/esporozoíto
  independente no ENA (busca registrada no pré-registro), portanto nada
  aqui testa o lado positivo da página.
- Primeiros 2M reads R1 por run (head, não amostra aleatória), 28-mers
  exatos; íntrons CDS da referência ME49 GCF_000006565.2, classes e limiares
  congelados antes do scan.

### Próximo já executável (sem parceiro)
1. Busca registrada do braço positivo fora do ENA (SRA/outros arquivos,
   termos oocisto/esporozoíto/sexual) com regra de escolha pré-fixada;
   é a dependência que falta para testar a página inteira.
2. Sensibilidade pré-registrada sobre este mesmo estudo (profundidade maior
   ou R2) só se houver pergunta nova; para o critério atual, denominadores
   já são milhares e o curto é zero nas 6 amostras.

## 101 etapa 2 — busca do braço positivo fora do ENA + scan do único candidato (2026-12-24)

Nada enviado a parceiro. Sem push/spine. Pré-registro:
`PRE-REGISTRO-etapa2-braco-positivo.md` (+ emenda de triagem). Busca registrada:
`results/etapa2-busca-registrada.json`. Scan: `scan_etapa2.py` →
`results/etapa2-scan-braco-positivo.json`
(sha256 5ca70e27f97bd4d6e8c8e027208da96d905931fe6b1c1adea87fadc4267a40c3).

### Busca registrada (GEO, SRA, BioStudies/ArrayExpress)
Termos Toxoplasma gondii + oocyst/sporozoite/sexual stage/sporulation.
GEO: 45/28/17/6 hits por termo; SRA: 0/0/0/4; BioStudies: milhares de hits
dominados por literatura (S-EPMC), sem dataset novo de oocisto.
Triagem por metadados:
- GSE206344/PRJNA850353 (oocisto não esporulado/esporulando/esporulado) é o
  próprio SRP382267 da página (SRR19733948-53): excluído pela regra.
- GSE32427 e GSE61963: microarray de oocisto, sem reads de junção: excluídos.
- GSE108740: estágio enteroepitelial de gato, misto hospedeiro/parasita, não
  oocisto/esporozoíto: excluído. E-MTAB-550: taquizoíto VEG: excluído.
- **Não há dataset público independente de oocisto inicial/esporozoíto puro
  com FASTQ fora do SRP382267 nesta busca.** Essa ausência é o resultado
  principal da etapa: o braço positivo segue sem held-out público.

### Único candidato executável: esporozoíto-derivado (exploratório)
GSE218921/PRJNA906132, "T. gondii in vitro control conditions" rep1-3
(SRR22434246/45/44, cepa VEG): esporozoítos excistados cultivados 2 dias +
3 dias em condição controle até a coleta. Não é esporozoíto puro na coleta;
pela emenda pré-scan, fração baixa não enfraquece a página e o critério
binário não se aplica. Mesmo scan congelado, 2.000.000 reads R1/run:

| amostra | curto 50-70 junção/fronteira | longo 90-99 | longo 150-300 |
|---|---|---|---|
| rep1 SRR22434246 | 0/8 (0,000) | 8/0 (1,000) | 109/14 (0,886) |
| rep2 SRR22434245 | 0/9 (0,000) | 4/0 (1,000) | 143/12 (0,923) |
| rep3 SRR22434244 | 0/5 (0,000) | 11/1 (0,917) | 121/11 (0,917) |
| agregado | 0/22 (0,000) | 23/1 (0,958) | 373/37 (0,910) |

### Leitura honesta: inconclusivo para o braço positivo
- Denominador curto agregado = 22 reads informativos, abaixo do mínimo
  pré-registrado de 50; zero junções curtas aqui não apoia nem enfraquece.
- Contagens ~100x menores que no taquizoíto/bradizoíto da etapa 1 (longo
  150-300: ~124 junções/2M reads aqui vs ~45 mil/2M lá), compatível com
  cultura dominada por hospedeiro e/ou cepa VEG contra referência ME49 com
  28-mers exatos. O controle longo (0,910) mostra que o scan enxerga
  splicing onde há read do parasita, mas o material informativo é escasso.
- Estágio na coleta é cultura derivada de esporozoíto após 5 dias, onde
  diferenciação para taquizoíto é esperada; mesmo com denominador, retenção
  aqui seria o esperado, não refutação.

### Próximo, sem parceiro
1. Profundidade maior neste mesmo braço (runs têm 23-25M reads) só com
   emenda pré-registrada e pergunta nova; para o critério binário, o
   gargalo é estágio puro, não profundidade.
2. Monitorar GEO/SRA por oocisto novo; sem isso, braço positivo só fecha na
   bancada (repórter em taquizoíto já desenhado) ou com parceiro de oocisto.

## 112 cavalo, mimetismo de IgA

## 112 rodada 2026-12-24: janelas exatas IgA/pIgR em MAGs equídeos vs controles e códons

Executado (não só desenhado): busca computacional em dado público, critério pré-registrado em `PRE-REGISTRO.md`. Sem contato com parceiro.

### Pergunta menor
Os MAGs equídeos nomeados na página da conjectura contêm janelas peptídicas exatas de 12 aa de IgA/pIgR de cavalo acima de controles embaralhados/reverso/outro hospedeiro e de genomas bacterianos controle, com códons distintos dos do cavalo (rival: contaminação com DNA de cavalo prevê ~90-100% de códons iguais; mimetismo prevê ~28%, nível de acaso)?

### Método
- Alvos: IgA de cavalo traduzida do CDS de AY247966.1 (343 aa) e pIgR NP_001271468.2 (762 aa; CDS NM_001284539.2:226..2514, tradução conferida idêntica à proteína). Janelas únicas de 12 aa, sem X/* e sem >=6 resíduos iguais: busca cega no sentido de que todas as janelas dos alvos entram, nenhuma escolhida pelo resultado.
- Genomas (NCBI Datasets, FASTA genômico): MAGs equídeos GCA_045600945.1 (1,86 Mb, Lachnospiraceae) e GCA_045639825.1 (1,53 Mb, Anaerovoracaceae); controles E. coli K12 GCF_000005845.2 (4,64 Mb) e Bacteroides thetaiotaomicron GCF_000011065.1 (6,29 Mb).
- Tradução nos 6 quadros; contagem de janelas distintas e ocorrências; identidade de códons contra o CDS de cavalo nos hits.
- Controles: 20 embaralhamentos dos alvos concatenados (seeds 112-131), sequência reversa, pIgR bovino UniProt P81265.
- Código: `analise_112.py`; resultados: `results/results.json`. Cache de downloads em `~/.cache/conjectures-exp112` (não versionado).

### Resultado
| Genoma | Janelas IgA | Janelas pIgR | Embaralhado (máx/20) | Reverso | pIgR bovino |
|---|---|---|---|---|---|
| MAG GCA_045600945.1 | 0 | 0 | 0 | 0 | 0 |
| MAG GCA_045639825.1 | 0 | 6 | 0 | 0 | 0 |
| E. coli K12 | 0 | 0 | 0 | 0 | 0 |
| B. thetaiotaomicron | 0 | 0 | 0 | 0 | 0 |

- As 6 janelas são sobrepostas e formam um único locus de 17 aa idêntico a pIgR de cavalo: KLIIQGTTQTEFFFVID, 1 ocorrência por janela, só no MAG GCA_045639825.1.
- Códons: 26/72 iguais (36%) contando janelas sobrepostas; no locus único, ~6/17, longe dos 90-100% do controle de contaminação citado na página e perto dos 28% de acaso. DNA do locus difere do CDS de cavalo em sinônimos ao longo de todo o trecho.
- Critério pré-registrado (>=3 janelas distintas, acima do máximo embaralhado, códons <60%): atingido para especificidade+códons neste par de MAGs.

### Leitura honesta
- Isto NÃO é replicação independente de prevalência: os dois MAGs são bins de descoberta nomeados na própria página, e um deles deu 0. O que fecha aqui é o teste de especificidade/contaminação num locus concreto: fragmento exato de pIgR com DNA sinônimo-distinto, ausente em controles maiores e em 20 embaralhamentos.
- IgA deu 0 nos dois MAGs; o sinal desta rodada é só pIgR e só um locus. Não mostra produção/exportação do peptídeo, nem função decoy.
- Janelas sobrepostas inflam a contagem de "6": o objeto real é 1 fragmento de 17 aa. Contagens futuras devem colapsar por locus.

### Dependências e próximo já executável
- Próximo sem parceiro: replicação de prevalência com seleção cega por metadado: escolher runs de metagenoma fecal equídeo de BioProjects fora dos 14 estudos de descoberta (ENA, só por metadado de hospedeiro/material), congelar lista e limiar, e buscar as mesmas janelas colapsadas por locus em reads brutas (streaming, sem baixar run inteira), com runs não equídeas pareadas por tamanho como controle e exclusão de reads com 25-mer idêntico ao genoma de cavalo. Dependência: nenhuma externa; só tempo de máquina.
- Depois: contexto genômico do locus no MAG GCA_045639825.1 (leader dupla-glicina a montante? contig, genes vizinhos) para testar a parte "exportado" da afirmação.

## 163 YgiC/YjfC

## 163 — YgiC/YjfC: re-search de espectros públicos held-out, rodada 2026-12-24

Experimento rodado (não nota): busca direcionada com massa variável em
espectros públicos de um dataset que a página oficial não usou, com 400
massas controle e controle de detectabilidade. Pré-registro:
`PRE-REGISTRO.md` (+ hash). Código: `analise_163.py`. Resultados:
`results/results.json` (manifesto com SHA-256 dos .mgf, candidatos com
íons casados), log em `results/run_log.txt`. Sem contato com parceiro.

### Dataset e alvos
PXD051418 (PRIDE), E. coli K-12, digestão tríptica em banda de gel,
Q-Exactive HF. Três menores .mgf pela regra pré-registrada:
Q26389_MS20-016_Ecoli_I-t10 (62.176 espectros),
Q26393_MS20-016_Ecoli_M-t14 (62.969), Q26394_MS20-016_Ecoli_E-t15 (63.448);
total 188.593 espectros MS/MS. Tamanhos conferem byte a byte com a API do
PRIDE. Condição de tratamento não consta no SDRF: nenhuma leitura por condição.
Alvos primários: SATGTSSRSMGG (YgiB C-terminal, 1 missed) e SSSARGHWGG
(YjfM C-terminal, 1 missed) com +856,62 e +1.099,78 Da no C-terminal;
precursor |erro|<=0,03 Da, fragmentos b/y |erro|<=0,02 Da, candidato =
>=5 fragmentos e >=10% da intensidade.

### Resultado: zero modificado, com YgiB detectável sem modificação
- Primários: 0 espectros candidatos nos 4 alvos. Precursores compatíveis:
  YgiB+856,62 teve 3 espectros no precursor, melhor com 1 fragmento casado
  (0,49% da intensidade); YgiB+1.099,78, YjfM+856,62 e YjfM+1.099,78 tiveram
  0 precursores compatíveis em 188.593 espectros.
- Controles: 400 massas arbitrárias sobre os mesmos peptídeos deram
  0 candidatos (p empírico do alvo verdadeiro = 1,0, porque o alvo é zero);
  peptídeos C-terminais de YgiC/YjfC/Gss com as massas verdadeiras: 0.
- Rival químico +127,15 (espermidina única): 0 candidatos nos dois
  peptídeos (melhor espectro: 3 fragmentos).
- Detectabilidade: YgiB está presente e o método enxerga. Seis peptídeos
  internos de YgiB passaram o critério, 22 espectros candidatos no total,
  melhor com 25 íons casados e 37% da intensidade. Mais importante: o
  próprio peptídeo C-terminal de YgiB sem modificação
  (SATGTSSRSMGG) passou em 5 espectros. Ou seja, neste dataset a cauda de
  YgiB é detectável na forma não modificada e a forma +856,62/+1.099,78
  não aparece.
- YjfM: nenhum peptídeo interno e nem o C-terminal sem modificação passaram
  o critério. Para YjfM o resultado é inconclusivo por detectabilidade,
  não negativo.

### Leitura honesta
Isto não refuta a página: lá a massa foi vista em proteína não digerida de
ATCC 25922 em acetato e nos primeiros 2,5 min de runs trípticos de outras
cepas. Aqui é K-12, banda de gel, condição desconhecida, e um peptídeo
modificado com cadeia de poliamina pode eluir no void, ionizar diferente ou
estar em estequiometria baixa. O que a rodada fecha: em 188.593 espectros
trípticos held-out com YgiB comprovadamente detectável (inclusive a cauda
sem modificação), a cauda modificada não está acima do fundo das 400 massas
controle, porque está em zero. Qualquer afirmação de generalidade da
modificação precisa de condição/cepa especificadas; e o teste causal
continua sendo deleção + complementação + PRM desenhado na onda anterior.

### Próximo, sem parceiro
1. Re-search nos datasets nomeados pela página com o mesmo código e
   controles (MSV000091610 undigested, formas de 38/44 resíduos), quando o
   acesso aos arquivos brutos fechar; MassIVE não respondeu nesta rodada.
2. Varredura de outros datasets trípticos públicos de E. coli em acetato/
   fase estacionária, onde a condição se aproxima da original.
3. Bancada decisiva já desenhada: ΔygiC/ΔyjfC + complementação WT vs mutante
   catalítico + PRM Lys-C. Dependência: parceiro de microbiologia +
   proteômica; nada computacional bloqueia essa conversa.

## 163 etapa 2 — retry MassIVE + datasets da página no PRIDE (2026-12-24)

Nada enviado a parceiro. Sem push/spine. Pré-registro:
`PRE-REGISTRO-etapa2-massive.md` (+ emenda de rota). Inventário e alvos:
`results/etapa2-inventario-e-proteoformas.json`. Código: `etapa2_massive_pride.py`.

### MassIVE: continua inacessível nesta máquina
Retry registrado dos 3 datasets da página (MSV000091610 não digerido,
MSV000085258, MSV000096603): FTP `massive-ftp.ucsd.edu/v01/...` sem resposta
(0 bytes, também via ftp:// e v02/ccms_peak), página e API GNPS/MassIVE com
HTTP 500 (exceção no dataset.jsp), busca PRIDE sem equivalente para
MSV000091610/MSV000085258; para MSV000096603 retorna PXD081190 (TreeMS2,
reanálise que cita o MSV, não o dataset). Nenhum espectro MassIVE foi aberto;
a rota segue não executável daqui, não é ausência de dado.

### Rota executada: PRIDE, datasets top-down da página
PXD017265 (11 .raw de 2,1-2,9 GB), PXD071282 (~46 .raw de 1-1,9 GB) e
PXD018248 (.raw + listas) não têm .mgf: re-search de espectros brutos não
executável nesta máquina sem conversão pesada, declarado sem fingir busca.
PXD018248 traz 3 listas E. coli de proteoformas identificadas (TopPIC):
1.357 + 879 + 786 = 3.022 proteoformas listadas (arquivos com sha256 no
inventário). Procura por YgiB/YjfM/P0ADT2/P39295 em todas as células:
**0 ocorrências**. Massas-alvo calculadas para referência: YgiB C-terminal
38 aa 3.814,87 (+856,62 = 4.671,49; +1.099,78 = 4.914,65), YjfM C-terminal
44 aa 4.616,19 (+856,62 = 5.472,81; +1.099,78 = 5.715,97), inteiras
23.464,18/23.337,13 (+856,62/+1.099,78 no inventário).

### Leitura honesta
Isto não testa a massa nos espectros: testa se YgiB/YjfM aparecem entre as
proteoformas identificadas de um dataset top-down da página, e não aparecem
nem sem modificação. Sem detectabilidade da proteína na lista, ausência da
forma modificada ali é inconclusiva, no mesmo sentido do YjfM da etapa 1.
O que a etapa fecha: (1) MassIVE segue fora de alcance daqui em 2026-12-24,
com rotas e erros registrados; (2) nos datasets da página acessíveis via
PRIDE não há .mgf para re-search, só .raw top-down; (3) a lista de
proteoformas do PXD018248 não contém YgiB/YjfM.

### Próximo, sem parceiro
1. Retry MassIVE em outra janela/rede; se abrir, executar o pré-registro
   etapa 2 como está (até 3 menores .mgf/dataset; alvos 38/44 aa no
   MSV000091610).
2. Conversão de 1 .raw top-down pequeno (PXD071282, ~1 GB) para mzML/mgf com
   ferramenta adequada, se houver disco/tempo, com emenda pré-registrada.
3. Bancada decisiva já desenhada segue igual: ΔygiC/ΔyjfC + complementação +
   PRM Lys-C. Dependência: parceiro; nada computacional bloqueia a conversa.

## 166 musgos, gasdermina

## 166 rodada 2026-12-24: co-ocorrência gasdermina + fusão caspase-NLR em painel de proteomas

Executado (não só desenhado): busca de sequência phmmer (pyhmmer) em proteomas públicos UniProt, critério pré-registrado em `PRE-REGISTRO.md`. Sem contato com parceiro.

### Pergunta menor
Gasdermina-like e fusão caspase-NLR co-ocorrem em musgos e faltam em liverworts/planta com semente, acima de controles embaralhados e do rival metacaspase/completude de anotação? É o primeiro passo rodável rumo ao teste de perdas independentes do inventário: sem painel com presença/ausência confiável, perda independente não é contável.

### Método
- Painel congelado: 4 musgos (Ceratodon purpureus, Physcomitrium patens, Sphagnum jensenii, S. troendelagicum), 4 liverworts (Marchantia polymorpha, M. paleacea, Riccia fluitans, R. sorocarpa), Arabidopsis thaliana.
- Queries: gasdermina bacteriana P0DV46, gasdermina de Ceratodon A0A8T0G7X4 (auto-hit excluído), caspase humana P29466, NB-ARC ZAR1 Q38834, embaralhadas seed 166. Limiar E<=1e-5. Fusão = mesma proteína atingida por caspase e NB-ARC.
- Controles de anotação: contagens Pfam PF00656 (C14), PF01412 (ARF-GAP), PF26164 (gasdermina bacteriana) por organismo.
- Desvios registrados: accession ZAR1 corrigido antes da corrida; proteomas não-referência com stream vazio baixados por organism_id; Marchantia paleacea retornou só 28 proteínas por organism_id (proteoma da linhagem não recuperado), portanto é dado faltante, não negativo.
- Código: `analise_166.py`; resultados: `results/results.json`; cache em `~/.cache/conjectures-exp166`.

### Resultado
| Espécie | Proteínas | Hits gasdermina (query Ceratodon) | Fusão | PF26164 anotado | C14 anotado | ARF-GAP |
|---|---|---|---|---|---|---|
| Ceratodon purpureus | 36.497 | 0 (auto-hit excluído; PF26164=1) | 0 | 1 | 8 | 14 |
| Physcomitrium patens | 47.782 | 2 (melhor E=1,3e-30) | 0 | 0 | 6 | 26 |
| Sphagnum jensenii | 28.014 | 8 (melhor E=8,3e-41) | 0 | 3 | 1 | 16 |
| Sphagnum troendelagicum | 23.964 | 5 (melhor E=2,1e-42) | 0 | 2 | 2 | 14 |
| Marchantia polymorpha | 22.017 | 0 | 0 | 0 | 3 | 14 |
| Marchantia paleacea | 28 (faltante) | 0 | 0 | 0 | 0 | 0 |
| Riccia fluitans | 29.203 | 0 | 0 | 0 | 4 | 8 |
| Riccia sorocarpa | 27.518 | 1 (A0ABD3HH77, E=1,2e-31) | 0 | 0 | 7 | 8 |
| Arabidopsis thaliana | 39.144 | 0 | 0 | 0 | 3 | 31 |

- Queries embaralhadas: 0 hits no painel inteiro. NB-ARC ZAR1 atingiu 43-254 proteínas por espécie com proteoma completo (pipeline sensível para NLR).
- Query gasdermina bacteriana P0DV46: 0 hits em todas as espécies. Query caspase humana P29466: 0 hits em todas, inclusive onde C14/metacaspase anotado existe. Ou seja, as duas queries distantes são insensíveis neste limiar; a fusão não foi testada de fato, foi não detectada por instrumento cego para caspase.
- Critério pré-registrado (>=3/4 musgos gasdermina, >=2/4 fusão, 0/5 controles com ambos): NÃO atingido (3/4, 0/4, 0/5). Sem mover limiar depois.

### Leitura honesta
- Parte que avança: gasdermina-like detectável por sequência em 3/4 musgos sem contar o auto-hit de Ceratodon (4/4 contando a proteína PF26164 dele), com E-values muito fortes, inclusive em Physcomitrium onde a anotação Pfam não marca PF26164. Ausente em Marchantia polymorpha, Riccia fluitans e Arabidopsis, com ARF-GAP presente (não é proteoma vazio).
- Parte que complica: Riccia sorocarpa (liverwort) tem um hit forte A0ABD3HH77 (350 aa, sem Pfam anotado). Ou gasdermina-like é mais ampla que musgos/antóceros, ou é subfamília controle (tipo CHAT) que a query de Ceratodon não distingue. Isso precisa de classificação de subfamília antes de qualquer contagem de perdas.
- Parte que não fechou: fusão caspase-NLR. Caspase humana não serve de query para C14 de planta neste limiar. O resultado 0/4 é insensibilidade do instrumento, não evidência contra a fusão, que na anotação Pfam aparece em Ceratodon (PF00931+PF00656 na mesma proteína, piloto divulgado no pré-registro).
- Perdas independentes: ainda não contáveis. Painel de 4 musgos sem espécie de perda confirmada e com um controle faltante não sustenta teste filogenético.

### Dependências e próximo já executável
- Próximo sem parceiro, nesta ordem: (1) trocar query de caspase por caspase de musgo (proteína de fusão de Ceratodon A0A8T0HXA8 e C14 de Sphagnum A0ABP0WF31) e repetir fusão no mesmo painel congelado, com o mesmo limiar; (2) classificar A0ABD3HH77 e os hits de musgo contra perfis Asp-type vs subfamília controle via alinhamento/HMM construído das sequências já baixadas; (3) expandir painel por organism_id para todas as briófitas com >=15 mil proteínas no UniProt e só então contar co-ausências como candidatas a perda independente, com ARF-GAP como filtro de completude. Dependência: nenhuma externa; pyhmmer em venv local (ver README).
- Adjacência genômica (gasdermina a <=30 kb da caspase) fica para depois da fusão detectável: exige GFF dos genomas anotados (Ceratodon GCA_014871845.1, Physcomitrium GCF_000002425.5).

## 217 planta, SLATT

## 217 — PF14476 de planta x SLATT bacteriana: homologia remota recíproca por perfis, rodada 2026-12-24

Experimento rodado (não nota): perfis Pfam públicos pontuando conjuntos
públicos UniProt nas duas direções, com controles embaralhados e rival de
membrana. Pré-registro: `PRE-REGISTRO.md` (+ hash). Código: `analise_217.py`
(pyhmmer 0.12.3). Resultados: `results/results.json`, log em
`results/run_log.txt`, sequências e HMMs em `data/`. Sem contato com parceiro.

### Conjuntos
- PF14476 (planta): 2.357 membros UniProt (xref Pfam).
- SLATT: 4.511 proteínas na união das 7 famílias (PF18142 1.780, PF18160 361,
  PF18169 105, PF18181 904, PF18183 953, PF18184 587, PF18186 400).
  Sobreposição PF14476 x SLATT: 0.
- Rival de membrana: 2.000 proteínas bacterianas revisadas anotadas
  transmembrana (50-250 aa, amostra determinística de um pool de 6.000).
- Fundo vegetal: 16.205 proteínas revisadas de Arabidopsis sem PF14476.
- Controles embaralhados: reverso + 5 embaralhamentos em janelas de 20 aa
  de cada sequência alvo (27.066 SLATT embaralhadas; 14.142 PF14476 embaralhadas).
- Controles positivos: cada perfil recupera 100% dos próprios membros como
  reportados e, no limiar GA, PF14476 2.357/2.357; SLATT entre 373/400
  (PF18186) e 105/105 (PF18169). O pipeline enxerga o que deve enxergar.

### Resultado principal: sinal recíproco abaixo do limiar, zero cruzamento de GA
Nenhuma proteína cruzou o gathering threshold na direção cruzada:
- Direção A (perfil PF14476, GA 25 bits, sobre SLATT): 0/4.511 acima de
  25 bits; melhor score 19,83 bits (A0A917YE26). Embaralhados: 0/27.066,
  melhor 16,88. Rival transmembrana: 0/2.000 e nenhum sequer reportado
  pelo pipeline HMMER.
- Direção B (perfis SLATT sobre PF14476): 0/2.357 acima do GA em cada uma
  das 7 famílias; melhores scores 24,81 bits (PF18186, GA 27) e 24,48
  (PF18142, GA 26,5), perto mas abaixo.

Abaixo do limiar, o sinal é recíproco e específico. Taxa de sequências
reportadas pelo pipeline HMMER (passam os filtros internos; scores abaixo
disso não são devolvidos, por isso a AUC abaixo é condicional aos reportados):
- A: SLATT 19/4.511 (0,42%) vs embaralhados 23/27.066 (0,08%) vs rival
  0/2.000. AUC condicional vs embaralhados 0,77, p=0,0014.
- B, por família (alvo PF14476 vs embaralhado vs fundo Arabidopsis):
  PF18142 8,74% vs 3,34% vs 0,02%; PF18181 2,80% vs 0,17% vs 0,04%;
  PF18184 5,60% vs 0,06% vs 0%; PF18186 5,35% vs 0,01% vs 0%.
  AUC condicional vs embaralhados: 0,57 (p=0,003), 0,79 (p=1,3e-5),
  0,69 (p=0,027) e 0,64 (p=0,25), respectivamente.
- Três famílias não mostram sinal nenhum nesta direção: PF18160, PF18169 e
  PF18183 têm 0 reportados sobre PF14476. A parentesco, se existe, não é
  com "SLATT" em bloco: concentra-se em PF18142/PF18181/PF18184/PF18186.

### Leitura contra o critério pré-registrado
Critério era: positivo recíproco = duas direções acima dos dois controles
(AUC>0,5, p<0,01) E enriquecimento acima do limiar GA. Resultado: parcial
forte, não positivo fechado. As duas direções superam embaralhado e rival/
fundo em taxa reportada, mas (i) zero cruzamentos de GA nos conjuntos
UniProt, e (ii) nem toda família SLATT participa. Isto é compatível com a
página oficial (14 de 14.287 SLATT-like metagenômicas cruzaram 25 bits por
pouco; aqui, membros curados de família no UniProt não cruzam) e mantém
vivas as duas leituras: homologia remota fraca ou convergência de hélices
de membrana que o embaralhamento em janelas de 20 aa não apaga por completo
(o rival transmembrana genérico, porém, pontuou zero, o que enfraquece a
convergência genérica simples).

### Limitações honestas
- Membros UniProt definidos por xref Pfam: conjunto diferente do
  metagenômico da página; proteínas de unidade única podem estar
  sub-representadas aqui.
- AUC condicional aos reportados pelo HMMER, não sobre todas as sequências.
- Perfil de família inteira (duas unidades em PF14476) contra famílias de
  unidade única dilui sinal; perfil por unidade é o próximo passo óbvio.
- HHpred (perfil-perfil) e Foldseek (estrutura) nomeados no inventário não
  rodaram nesta rodada; rodou a homologia remota recíproca por perfis.

### Próximo, sem parceiro
1. Perfis por unidade (metade N e metade C de PF14476) contra as 4 famílias
   com sinal, mesmos controles.
2. HHpred perfil-perfil PF14476-unidade vs SLATT e Foldseek com AlphaFold DB,
   controles embaralhados e rival de membrana de duas hélices.
3. Repetir direção A sobre conjunto metagenômico de unidade única, onde a
   página achou os 14 cruzamentos, com os mesmos controles desta rodada.
Dependência para fechar ancestralidade vs convergência: estrutura/perfil-perfil
e, no limite, bancada de permeabilização. Nada aqui depende de parceiro para
os itens 1-3.

## 26 RNase L

## 26 — RNase L: detector de deleção em 3 laboratórios, rodada 2026-12-24

Experimento rodado (não nota): detector próprio de junções de deleção
limitadas por TT/TA (UU/UA) em RNA-seq público A549 WT vs RNase L KO
estimulados, um par por laboratório, com motivos rivais e controle
deslocado. Pré-registro: `PRE-REGISTRO.md` (+ correção registrada durante a
execução). Código: `analise_26.py`. Resultados: `results/results.json`,
painel em `results/painel_top500.json`, log em `results/run_log.txt`.
Sem contato com parceiro. Ribo-seq fora desta rodada.

### Desenho executado
- 3.000.000 reads R1 por run (prefixo do FASTQ público do ENA):
  lab1 PRJNA510831 SRR8356477 WT poly(I:C) vs SRR8356471 KO poly(I:C);
  lab2 PRJNA1021271 SRR26186551 WT polyIC vs SRR26186558 KO polyIC;
  lab3 SRP587888 SRR33713782 WT poly(I:C) 4sU vs SRR33713780 KO poly(I:C) 4sU.
- Referência GENCODE v44, 19.061 transcritos protein_coding MANE_Select;
  painel = top 500 mRNAs por reads mapeados (minimap2) no lab1 agrupado.
- Detector por âncoras exatas de 18 nt: deleção interna 4-400 nt, flancos
  >=20 nt, <=3 mismatches, corte a >5 nt de fronteira de éxon, read não
  explicável colinearmente. Motivo primário TT/TA antes dos dois cortes;
  rivais GG/GA e CC/CA; controle deslocado TT/TA a +5 nt.

### Resultado: sinal misto, critério pré-registrado não fechado
Junções distintas TT/TA por milhão de reads (WT vs KO):
lab1 136,7 vs 95,0; lab2 20,0 vs 15,7; lab3 8,3 vs 9,3.
Excesso de junções distintas sobre o controle deslocado (TT/TA menos +5 nt):
lab1 WT +32 vs KO +2; lab2 WT +10 vs KO +32; lab3 WT +11 vs KO +7.
Motivos rivais têm contagens distintas maiores que TT/TA em todos os WT
(ex.: lab1 WT GG/GA 902 e CC/CA 1.361 contra TT/TA 410), então a segunda
parte do critério pré-registrado (taxa TT/TA WT acima dos rivais) falha.
A primeira parte (WT>KO em >=2 labs) passa em lab1 e lab2, não em lab3.

O fundo é alto e tem nome: deleções recorrentes em genes repetitivos e
isoformas aparecem em WT e KO (ex.: deleção de 228 nt em UBC/UBB, unidade
de repetição de ubiquitina; C15orf40 recorrente nos três labs e nas duas
condições). Reads com âncora no painel variam muito entre runs
(lab1 WT 637 mil vs KO 1.039 mil; lab2 WT 192 mil vs KO 34 mil;
lab3 WT 447 mil vs KO 435 mil), o que compromete normalização simples por
read e torna o lab2 especialmente frágil: lá o KO tem 5,6x menos reads
ancorados que o WT, e mesmo assim excesso sobre deslocado maior.

### Leitura honesta
Não fecha e não refuta. O padrão mais limpo é o lab1 (TRIzol, painel
derivado dele): excesso sobre deslocado só no WT (+32 vs +2), na direção da
página oficial. Lab3 (4sU, reads longos) tem contagens baixas e WT<=KO em
junções distintas. Lab2 é inconclusivo por denominador. Limitações desta
rodada: subamostra de 3M reads R1 do início do arquivo, flancos de 20 nt
(mais estritos que os 14 nt da página), painel único derivado do lab1,
conjuntos de junções distintas não salvos (só contagens e exemplos), o que
impede interseção WT-menos-KO pós-hoc.

### Próximo, sem parceiro
1. Salvar conjuntos de junções e contar WT-exclusivas vs KO, excluindo
   genes repetitivos (UBC/UBB) e junções presentes em KO/mock.
2. Profundidade total ou subamostra maior e aleatória, painel por laboratório,
   flancos de 14 nt como na página, réplicas adicionais dos 3 labs.
3. Ribo-seq e RNA direto (PRJNA1269731) com o mesmo detector adaptado.
Dependência para fechar religação dentro da célula: continua sendo o
desenho com ligase (RTCB) e controles de lise da ficha; computação aqui
só aperta o detector.

## 26 etapa 2 — conjuntos WT-exclusivos, 6M reads, painel por lab (2026-12-24)

Nada enviado a parceiro. Sem push/spine. Pré-registro: `PRE-REGISTRO-etapa2.md`
(+ emenda técnica de fita). Código: `analise_26_etapa2.py`. Resultados:
`results/etapa2-results.json`
(sha256 43ec7de3f810f5e43aff7ee5a60cc60b964786e04e5b9ad643a576369d84e27e),
painéis `results/etapa2-painel-lab{1,2,3}.json`, conjuntos completos de
junções distintas `results/etapa2-conjunto-{lab}-{WT,KO}-{motivo}.json`
(24 arquivos, com nº de reads por junção).

### Desenho executado
Mesmos 3 labs/runs da etapa 1, primeiros 6.000.000 reads R1/run (dobro;
head, não aleatório), painel top-500 MANE por lab (500 mil WT+KO daquele
lab), detector idêntico (âncoras 18 nt, deleção 4-400, flancos ≥20,
≤3 mismatches, >5 nt de fronteira de éxon com ordem por fita corrigida,
não explicável colinearmente). Leitura primária: WT-exclusivas vs
KO-exclusivas TT/TA sem UBC/UBB, por milhão de reads com âncora.

### Números
Junções distintas TT/TA (WT vs KO): lab1 558 vs 381 (âncoras 1.276k vs
2.080k); lab2 41 vs 21 (363k vs 66k); lab3 76 vs 142 (1.101k vs 1.060k).

Exclusivas sem UBC/UBB (WT-excl / KO-excl / compartilhadas; excesso
WT/M âncoras − KO/M âncoras):
| lab | TT/TA | deslocado +5 | GG/GA rival | CC/CA rival |
|---|---|---|---|---|
| lab1 | 346/164/186; **+192,4** | 320/142/189; +182,6 | 488/183/512; +294,6 | 1025/387/766; +617,5 |
| lab2 | 37/17/4; **−156,0** | 47/12/2; −52,6 | 59/18/12; −110,6 | 68/28/10; −237,5 |
| lab3 | 33/99/43; **−63,5** | 20/87/28; −63,9 | 115/228/145; −110,7 | 87/154/149; −66,3 |

### Critério pré-registrado: NÃO apoia (1 de 3 labs)
Apoio exigia excesso TT/TA >0 e maior que o deslocado em ≥2 labs. Só lab1
passa, e por margem estreita sobre o deslocado (+192,4 vs +182,6), com
excessos rivais ainda maiores (GG/GA +294,6, CC/CA +617,5): no lab1 o
excesso WT-exclusivo é genérico, não específico do motivo TT/TA. Lab2 e
lab3 têm excesso negativo em todos os motivos, inclusive o primário.

### Leitura honesta
Com conjuntos salvos, profundidade dobrada e painel por lab, o padrão da
etapa 1 não se fortalece: o único lab na direção da página (lab1) mostra o
mesmo excesso nos motivos rivais, assinatura de fundo/denominador (âncoras
WT 1,6x menores que KO no lab1; contagem de distintas satura com
profundidade, então normalizar distintas por âncora penaliza o braço mais
profundo). Lab2 segue frágil por denominador (KO com 5,5x menos âncoras).
Lab3 (4sU, âncoras equilibradas) é o mais limpo dos três nesta leitura e
vai na direção contrária: KO com mais junções TT/TA distintas e exclusivas
que WT (142 vs 76; exclusivas 99 vs 33). Isso não refuta religação
dependente de RNase L (flancos 20 nt vs 14 da página, head R1, painel
top-500, sem mock, 1 réplica/lab), mas computação nestes dados não fecha o
sinal; o fundo de deleções recorrentes domina.

### Próximo, sem parceiro
1. Réplicas adicionais dos 3 labs com o mesmo desenho (conjuntos já salvos
   permitem interseção entre réplicas sem recontar a etapa 2).
2. Flancos de 14 nt como na página, com emenda pré-registrada, se a pergunta
   for sensibilidade do detector.
3. Ribo-seq/RNA direto (PRJNA1269731) com detector adaptado.
Dependência para fechar: desenho com ligase (RTCB) e controles de lise da
ficha; parceiro, nada enviado.

## 322 MITD1

## 322 — Relatório da retomada pós-restart (2026-12-24)

Nada enviado a parceiro. Sem push. Método e critérios: `PRE-REGISTRO-recount-subamostra.md`
(incl. Emendas 1 e 2), inalterados na retomada.

### O que faltava e o que foi executado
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

### Números (painel top-2000 genes por média nos 5 runs; ~66,7% dos mapeados)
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

### Critério pré-registrado: NÃO reproduz nesta execução
- Razão média siRNA/NC (motivo) = 0,836 (critério ≤ 0,25) — falha.
- Razão média siRNA/BLANK (motivo) = 0,835 (critério ≤ 0,40) — falha.
- Junções controle: si/NC = 0,876 e si/BLANK = 1,058 (faixa 0,5–2,0) — passa.
- NC com 154 sítios motivo no painel (≥ 20): não é subdimensionado/inconclusivo
  pela regra do pré-registro. Taxa NC 146,0/M painel é da ordem da publicada
  (161/M), mas a queda com knockdown não aparece: si fica em 106–140/M.
- Knockdown presente nos dados: reads MITD1 si/NC = 0,355 e si/BLANK = 0,372
  (contagens pequenas: 8–20 vs 43–45 reads), então ausência de queda não se
  explica por knockdown ausente nesta subamostra.

### Dependências e limites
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

### Próximo já executável (sem parceiro)
1. Etapa 1 do pré-registro original: busca registrada de held-out
   MITD1/ESCRT fora do SRP278535 (regra de escolha fixada antes de contar).
2. Se for aprofundar este experimento: emenda pré-registrada nova antes de
   contar, p.ex. profundidade maior/R2 ou referência isoform-aware, com
   critério declarado; não ajustar detector sobre estes números.
3. Exploratório barato sobre a contagem congelada (sem download): sobreposição
   de sítios motivo entre condições; rotulado exploratório, fora do critério.

## 322 etapa 2 — held-out MITD1 fora do SRP278535: busca registrada + execução (2026-12-24)

Nada enviado a parceiro. Sem push/spine. Pré-registro:
`PRE-REGISTRO-etapa2-heldout.md` (+ triagem). Busca: `results/etapa2-busca-registrada.json`.
Execução: `executar_etapa2.py` (detector congelado da etapa 0) →
`results/etapa2-contagem.json` (sha256 305ef0c83eea448e7bc09247b61cb29f7b74e282ea84fce83a234efef7a1b1ba)
e `results/etapa2-resumo.json`.

### Busca registrada (ENA, SRA, GEO)
16 termos (MITD1, IST1, VPS4A/B, CHMP1A-7, ESCRT), humano RNA-seq.
- MITD1 ENA: 9 runs em 2 estudos. PRJNA658813 é a descoberta SRP278535
  (mesmos runs): excluído. **PRJNA886429 elegível e topo pela regra**:
  786-O (ccRCC), siMITD1 rep1-3 (SRR21782184/83/82) vs sicontrol rep1-3
  (SRR21782187/86/85), bulk paired, ~22-23M reads/run, first_public 2025-10-23.
- ESCRT elegíveis registrados, não executados: PRJNA526245 (siVPS4A/B/AB),
  PRJNA734156 (sg/shCHMP2A), PRJNA476335 (CHMP1A null), PRJNA889413 (CHMP2B).
  IST1: hits são TWIST1/MIST1/GIST1 por substring, nenhum IST1 real.
  CHMP1B/3/4A/4B/4C/5/6 e ESCRT: 0 runs ENA.

### Execução no held-out (mesmo detector, 2M reads R1/run)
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

### Critério pré-registrado: NULO INFORMATIVO (não apoia held-out)
- RR motivo si/controle = **1,01** (critério de apoio ≤0,5) — falha, no meio
  da faixa 0,5-1,5 definida antes como "nulo informativo contra efeito
  grande fora de T24".
- RR junções controle = 0,93, dentro de 0,67-1,5: biblioteca comparável.
- Controle com 47-59 sítios motivo/réplica (≥20): não é subdimensionado.
  Taxa controle ~48-61/M painel, mesma ordem da etapa 0 em T24 (NC 146/M,
  si 106-140/M com nosso detector), ou seja o ensaio enxerga sítios-motivo
  em 786-O e eles não caem com knockdown de MITD1 verificado.

### Leitura honesta
Segundo contexto independente sem queda: K562 CRISPRi da página (RR 0,78) e
agora 786-O siRNA com 3 réplicas (RR 1,01), somados à etapa 0 onde a razão
pré-registrada também não se reproduziu no próprio SRP278535 com nosso
detector. Isso não prova que scars não existam nem que MITD1 nunca participe
(linhagem, siRNA único sem rescue, head R1 2M, detector com contaminação
conhecida de 17% controle→motivo diluindo razões), mas efeito grande e geral
de MITD1 sobre sítios-motivo fica sem apoio fora de T24. Não imputa erro nem
má-fé à página.

### Próximo, sem parceiro
1. ESCRT held-out já triado: PRJNA526245 siVPS4A/B/AB com o mesmo detector
   (direção secundária pré-registrada), emenda de execução antes de contar.
2. Bancada decisiva segue a desenhada (linhagem limpa, rescue WT vs mutante
   catalítico); dependência é parceiro, e o held-out nulo muda o peso da
   conversa: replicar T24 limpo vem antes de mecanismo.
