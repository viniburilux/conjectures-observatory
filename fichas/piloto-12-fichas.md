# Observatório de Conjecturas, piloto: fichas de pesquisa (Research Agent)

Data: 2026-12-22. Fonte de cada ficha: página oficial em conjectures.claude.com/genome-gazing/<id>, lida via browser.search/open em 2026-12-22 (crawl da página no mesmo dia). Protocolo: ~/workspace/proactivity/conjectures-observatorio-protocolo-v2-2026-12-22.md. Varredura prévia: ~/workspace/proactivity/anthropic-conjectures-varredura-2026-12-22.md.

Nota de status, vale para as 12: nenhuma página exibiu seção "Outcome" (sendo testada / suportada experimentalmente) no texto extraído, ao contrário de entradas já em teste no catálogo. O badge de status não aparece no texto extraído, então "Open" fica marcado como não verificado no texto, a conferir ao vivo na página antes de qualquer envio, porque uma vaga por conjectura fecha rápido. Para a 233, a varredura de 2026-12-22 já registrava Open nessa data.

Correção de seleção: o ID 112 não é "genes de defesa" em sentido estrito. É mimetismo de anticorpo do hospedeiro por bactérias do intestino de equídeos (fragmentos de IgA e pIgR exportados). Continua no estrato microbioma, mas a hipótese é decoy/sinalização no muco, não sistema de defesa antifago. A conjectura vizinha de defesa no intestino de equídeo seria a 95 (retroelemento gerador de diversidade reescrevendo peptídeos), fora da seleção. Os outros 11 IDs batem com o tema anunciado.

---

## 233. Campo neuronal e fase de MRI no sono

- Título exato: "Magnetic fields from neuronal currents may directly shift MRI phase during human sleep slow waves"
- URL: https://conjectures.claude.com/genome-gazing/233
- Status: sem Outcome no texto; Open registrado na varredura de 2026-12-22, conferir ao vivo.
- Menor afirmação testável: em sono NREM humano, a fase do sinal de MRI acompanha, com atraso zero, o campo magnético previsto a partir das ondas lentas do EEG, com inclinação de regressão maior que zero e brilho da imagem perto de zero; o efeito cresce com o tempo de eco e mantém o sinal ao inverter a direção de codificação de fase.
- Evidência e amostra: dataset público de EEG simultâneo a MRI de 3 teslas; 15 dormidores no total (10 originais, 5 adicionais com análise inalterada), 52 horas de sono N2 e N3. Inclinação fase sobre campo previsto: 0,65 (modelo frontal) e 1,37 (modelo detalhado), cada um ± 0,11 de erro padrão, nos 15. Brilho: -0,03 ± 0,04 nos 10 originais. Efeito de cerca de 0,01 grau, cerca de 20 picotesla, pico sem atraso mensurável (11 ± 12 ms no modelo frontal). Com EEG trocado do mesmo ponto de outro ciclo cardíaco e respiratório, a inclinação cai para 0,01 ± 0,02.
- Limitação reconhecida: resultado depende do modelo de fonte; fluxo e movimento podem, no pior caso, explicar a maior parte ou tudo; os dois modelos foram escolhidos pelo ajuste e as inclinações provavelmente estão altas; tudo veio de um scanner e um tipo de sequência (tempo de eco fixo de 36 ms), sem replicação em sítio independente; o modelo frontal falhou em seis controles, incluindo um em que correntes de matéria branca explicaram a maior parte da inclinação nos held-out, restando 0,10 ± 0,11.
- Dado público nomeado: OpenNeuro ds005127 (EEG de 61 canais e MRI de 3 teslas simultâneos, fase reconstruída de dado bruto de bobina); também ds005237 para o modelo detalhado.
- Hipóteses alternativas: movimento de tecido e fluxo de sangue e líquor travados à onda lenta; permissividade e condutividade; artefato que varia entre batimentos e respirações ou travado à onda lenta, que os controles de brilho e EEG trocado não excluem; escolha de modelo de fonte inflando o ajuste.

## 239. Bactérias de raiz que transformam fungos (rede USP agro)

- Título exato: "Some root bacteria may use T-DNAs tipped with telomere repeats to transform fungi in nature"
- URL: https://conjectures.claude.com/genome-gazing/239
- Status: sem Outcome no texto; Open não verificado no texto extraído.
- Menor afirmação testável: uma linhagem portadora do T-DNA com repetições teloméricas TTAGGG transfere esse DNA para um fungo receptor em co-cultura ou na natureza, e o inserto aparece no cromossomo fúngico, com íntron removido por splicing fúngico.
- Evidência e amostra: busca em 28.950 montagens de alfaproteobactérias achou 30 linhagens de Agrobacterium e parentes de raiz com T-DNA terminado em TTAGGG (33 bordas esquerdas, arranjos de 3 a 17 repetições; nenhum com TTTAGGG, a repetição da maioria das plantas). Alguns T-DNAs têm íntrons curtos previstos de 45 a 74 nucleotídeos. Em RNA de caules mortos de colza ricos em fungo, um íntron de T-DNA foi removido em 1.869 pares de leitura e mantido em 47 a 100. Entre genomas com genes de T-DNA, 47 de 55 de fungos casam melhor com a classe de ponta telomérica, contra 0 de 43 de plantas terrestres; um cogumelo, Butyriboletus roseoflavus, tem inserto parecido com T-DNA com repetições teloméricas nas duas pontas.
- Limitação reconhecida: TTAGGG também capa cromossomos de muitos animais e plantas, então não prova entrega a fungo; splicing sozinho não prova expressão em fungo, porque célula de planta também remove íntron de T-DNA; o contraste fungo contra planta não foi significativo em genomas mais novos; o organismo que fez o splicing nos caules não foi identificado e outros íntrons candidatos ficaram majoritariamente sem remoção.
- Dado público nomeado: GTDB release 232 (genomas bacterianos), PLSDB, EukProt e MMETSP, RNA-seq público no SRA e ENA (por exemplo PRJEB39308, caules de colza), Logan.
- Hipóteses alternativas: transferência só para plantas, com splicing feito pela planta; genes compartilhados vindos de transferência fungo para bactéria ou de cópias antigas herdadas, sem transferência ativa; telomerase fúngica acrescentando as repetições depois de um inserto comum.

## 324. RNA de pulgão em raiz de gramínea (rede USP agro)

- Título exato: "Tetraneura aphids carry chromosomal cassettes whose RNA may enter the root cells of foxtail millet"
- URL: https://conjectures.claude.com/genome-gazing/324
- Status: sem Outcome no texto; Open não verificado no texto extraído.
- Menor afirmação testável: RNA transcrito dos cassetes cromossômicos de Tetraneura aparece dentro de células de raiz de milheto (não só sobre a raiz), em experimento controlado com pulgão presente contra ausente.
- Evidência e amostra: cassetes são segmentos curtos flanqueados por borda compartilhada de 60 nucleotídeos, 494 sítios candidatos no genoma do pulgão, 12 leituras Nanopore atravessando cassete e DNA de pulgão dos dois lados. Na biblioteca de raiz de milheto mais rica, 4,8 Gb de uma biblioteca de 6,6 Gb deram 45.392 pares de leitura de cassete e nenhum de outras regiões amostradas do genoma do pulgão; na biblioteca de pulgão inteiro, o padrão inverte (566 de cassete contra 123.979 das outras regiões). Em dois experimentos de milheto escolhidos por conter RNA de cassete, 6 de 15 bibliotecas de raiz positivas contra 0 de 133 controles de outros tecidos. RNA de cassete também em raízes de milho e arroz; genomas de milheto, arroz, sorgo e milho sem matches próximos aos cassetes.
- Limitação reconhecida: detecção em raiz não prova entrada em célula, o pulgão pode só depositar o RNA ali; cassetes também apareceram quase sozinhos em frações virais de fezes de morcego e ave; um elemento livre tipo densovírus poderia carregar DNA e RNA de cassete até a raiz; raízes possivelmente não lavadas; cerca de 90 a 310 dos 494 sítios candidatos podem ser match de motivo por acaso.
- Dado público nomeado: RNA-seq público de raiz de milheto (DRP020463, SRP327275, SRP263368), arroz (SRP493295), milho de campo (SRP227668), genoma de Tetraneura GCA_021307375.1 e de milheto GCF_000263155.2.
- Hipóteses alternativas: depósito superficial de RNA ou de partículas virais sem entrada celular; vírus relacionado distante carregando os cassetes; origem em gramínea com divergência posterior, já que a busca genômica cobriu só quatro gramíneas; contaminação de biblioteca, que o controle de pulgão inteiro enfraquece mas não elimina para todos os datasets.

## 25. LINC03112, peptídeo escondido em RNA não codificante humano (humano, vizinhança cerebral)

- Título exato: "The human noncoding RNA LINC03112 may encode a peptide conserved across jawed vertebrates"
- URL: https://conjectures.claude.com/genome-gazing/25
- Status: sem Outcome no texto; Open não verificado no texto extraído.
- Menor afirmação testável: células humanas (cérebro ou retina) traduzem a ORF de 42 códons de LINC03112 e produzem o peptídeo previsto, detectável de forma específica, além de qualquer papel regulatório sobre DHRSX.
- Evidência e amostra: ORF de 42 códons em éxon alternativo de LINC03112; em 706 espécies não primatas com ORF intacta, 595 codificam exatamente o peptídeo humano previsto. Em loci de bacalhau e enguia que perderam o gene vizinho dhrsx, quase nenhuma mudança de aminoácido (0 em seis pares de espécies de bacalhau contra 43 previstas pela divergência do DNA vizinho; 3 contra 46 em enguias e parentes). RNA-seq de cérebro humano coloca o éxon em transcrito separado do mRNA de DHRSX, com mais de 99% das leituras de junção ligando ao último éxon de LINC03112 e nenhuma direto a DHRSX. Pegadas de ribossomo no quadro de leitura em neurônios de rato: 87% de 217 pegadas em quadro, contra 82% em genes conhecidos.
- Limitação reconhecida: conservação não implica peptídeo estável, a cadeia nascente pode só regular a tradução de DHRSX; em primatas as pegadas favorecem uma ORF sobreposta em outro quadro (7 de 32 em quadro em um macaco; 47 de 124 em linhagens humanas), então não está estabelecido que primatas façam o peptídeo; pegada sozinha não demonstra função, RNA não codificante é traduzido de forma pervasiva.
- Dado público nomeado: GTEx release 10, recount3, genomas e registros NCBI, Ensembl e UniProt, gnomAD, dados de ribosome profiling públicos (por exemplo SRP264878, SRP211959).
- Hipóteses alternativas: ORF conservada só como elemento regulatório em cis de DHRSX; tradução incidental sem peptídeo estável ou funcional; em primatas, a ORF sobreposta é a traduzida de fato e a de 42 códons é resíduo evolutivo.

## 217. Proteínas de planta parentes de SLATT (defesa de planta)

- Título exato: "Some land-plant proteins induced by microbes may be related to bacterial SLATT anti-phage proteins"
- URL: https://conjectures.claude.com/genome-gazing/217
- Status: sem Outcome no texto; Open não verificado no texto extraído.
- Menor afirmação testável: uma proteína PF14476 de planta, expressa e ativada em contexto de infecção, permeabiliza membrana (de cloroplasto ou modelo) como se propõe para SLATT bacteriana.
- Evidência e amostra: família PF14476 em 118 de 134 espécies de plantas terrestres e em nenhuma de 70 fora delas; duas unidades previstas em dobra tipo SLATT, cada uma com arginina conservada, alinhadas em 394 de 441 pareamentos contra 23 de 441 no controle embaralhado. De 14.287 proteínas microbianas com sequência tipo SLATT, 14 passam por pouco o limiar que define PF14476, contra nenhuma de 85.722 controles embaralhados. Micróbios induzem 5 de 10 genes PF14476 na hepática Marchantia e os dois genes em Arabidopsis, estes em 30 minutos, entre os mais induzidos de 25.320 genes.
- Limitação reconhecida: a similaridade fraca de sequência pode ser convergência entre proteínas de membrana de duas hélices, não ancestralidade comum; o vínculo não foi confirmado por teste mais estrito, busca em genomas procarióticos nem comparação perfil-perfil; indução pode ser resposta imune genérica, sem papel tipo SLATT em morte celular; localização em cloroplasto disputada, preditores divididos entre cloroplasto e mitocôndria.
- Dado público nomeado: Pfam-A 38.2, clusters de proteínas metagenômicas (busca sobre 1.939.222.789 proteínas de genomas e metagenomas), ortogrupos de plantas publicados, transcriptomas públicos de infecção de Marchantia e Arabidopsis, proteoma de cloroplasto de Marchantia.
- Hipóteses alternativas: convergência estrutural sem parentesco; PF14476 como proteína de membrana de organela com função outra, induzida como parte da resposta imune geral; fusão de duas unidades SLATT distintas em vez de duplicação interna, que a página não exclui.

## 144. HSP70, trans-splicing humano (humano computacional)

- Título exato: "Intronless human HSP70 mRNAs may be trans-spliced onto transcripts of hundreds of distant genes"
- URL: https://conjectures.claude.com/genome-gazing/144
- Status: sem Outcome no texto; Open não verificado no texto extraído.
- Menor afirmação testável: em célula humana estressada, mutar o motivo doador no códon 601 de HSPA1A/HSPA1B elimina as quimeras HSP70 com genes distantes, provando trans-splicing dependente daquele doador.
- Evidência e amostra: RNA-seq público de linhagens humanas estressadas mostra quimeras entre mRNA de HSP70 e centenas de genes distantes, junção no doador do códon 601. Em K562 tratada com hemina, um AG genômico precede 99,7% de 16.650 junções, contra 13% em sítios controle no mesmo mRNA. Genes parceiros vistos mais de uma vez: 189 em HEK293T com sorbitol e 2.255 em K562 com hemina. Sequenciamento direto de RNA, sem transcrição reversa, também detecta: 437 de cerca de 41.500 leituras no códon 601 continuam para gene distante, contra 3 de cerca de 575.000 nos 20 sítios controle. Ribosome profiling quase não mostra tradução das quimeras.
- Limitação reconhecida: mesmo spliced, as quimeras podem ser subproduto sem função de um doador vazante; a fração alta em HEK293T com sorbitol (cerca de 23 a 30%) vem de um laboratório só, outros estudos de estresse osmótico deram 0 a 2,7%; bloquear desadenilação pode ter estabilizado subprodutos raros nas corridas de RNA direto; proporções altas em pacientes podem refletir precursores de hemácia, não doença.
- Dado público nomeado: RNA-seq SRP644984, SRP708976 (sorbitol), SRP594028 (K562 hemina), RNA direto SRP585363, referências hg38 e GENCODE v44, ribosome profiling público.
- Hipóteses alternativas: artefato de transcrição reversa criando quimeras, enfraquecido pelo RNA direto e pelo controle mitocondrial mas não zerado para todo dataset; read-through e splicing dentro de um transcrito para parceiros próximos, excluídos da contagem principal; subproduto de splicing sem função nem tradução, que é a leitura da própria página.

## 26. RNase L, religação de mRNA humano (humano computacional)

- Título exato: "Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L"
- URL: https://conjectures.claude.com/genome-gazing/26
- Status: sem Outcome no texto; Open não verificado no texto extraído.
- Menor afirmação testável: em célula humana com RNase L ativa, uma ligase específica (candidata RTCB) é necessária para as junções de deleção entre dois sítios de corte UU/UA; derrubar a ligase derruba as junções sem derrubar o corte.
- Evidência e amostra: RNA-seq de A549 de três laboratórios mostra deleções em mRNAs limitadas por motivos de corte da RNase L e dependentes da enzima; em um laboratório, duas corridas wild-type excederam o fundo em 154 e 203 junções por 100 milhões de posições, knockouts ficaram no fundo. Sequenciamento direto de RNA: 703 junções distintas em sequências codificantes após ativação da RNase L contra 26 sem ativação, uma biblioteca por condição. Pegadas de ribossomo atravessando junções, com códons de parada criados pela junção no sítio A em 57 de 63 pegadas (90%) contra 29 de 123 (24%) para códons sense controle, em três estudos de um laboratório.
- Limitação reconhecida: knockout testa o corte, não a junção; as junções podem refletir ligação após a lise ou template switching da transcriptase reversa; RNA purificado cortado com RNase A atingiu as taxas das amostras A549; knockdown não replicado de RTCB reduziu as junções não mais que outros tipos de junção; análises cegas mostraram enriquecimento mais fraco (78% contra 36% e 63% contra 42%).
- Dado público nomeado: PRJNA510831, PRJNA1021271, SRP587888 (A549 RNA-seq), PRJNA1269731 (RNA direto e ribosome profiling), GENCODE v44.
- Hipóteses alternativas: ligação durante ou após a colheita, fora da célula viva; artefato de biblioteca e template switching explicando parte das junções em cDNA; junções reais mas sem tradução relevante, peptídeos de junção ainda não detectados.

## 281. Sarcalumenina, frameshift humano comum (humano computacional)

- Título exato: "A common human frameshift may reduce and shorten the long form of the muscle protein sarcalumenin"
- URL: https://conjectures.claude.com/genome-gazing/281
- Status: sem Outcome no texto; Open não verificado no texto extraído.
- Menor afirmação testável: pessoas homozigotas para o alelo de referência de SRL têm menos proteína sarcalumenina de forma longa, e majoritariamente na versão encurtada de 857 resíduos, em músculo cardíaco ou esquelético, medido em proteína e não só em mRNA.
- Evidência e amostra: alelo de referência tem uma base extra que desloca o quadro no éxon exclusivo da forma longa; tradução computacional para em 486 resíduos, enquanto o alelo de deleção rs58255304 codifica os 932 resíduos. No gnomAD, 22,8% dos genomas carregam duas cópias do alelo de referência (17.298 de 75.984 participantes). Em RNA-seq de coração e músculo esquelético de 58 heterozigotos, o alelo de referência rende 0,39 vez as leituras do éxon da forma longa em relação ao alelo de deleção (intervalo de 95%: 0,35 a 0,44). Em RNA longo de coração e músculo adultos, 695 de 759 mRNAs da forma longa vindos do alelo de referência (92%) codificam a versão encurtada ou similar.
- Limitação reconhecida: frameshift previsto não prova perda de proteína, a célula pode restaurar o quadro; um marcador missense fortemente ligado pode explicar parte da queda de mRNA; qualquer uma de 13 a 20 variantes ligadas pode estar por trás das associações cardíacas; estudos maiores com ensaios de afinidade acharam mais sarcalumenina no plasma, não menos, com alelos parcialmente ligados.
- Dado público nomeado: gnomAD v4.1.1, GTEx (v8 QTLs, v10 splicing), GENCODE, UniProtKB, RefSeq, Open Targets Platform, UK Biobank e estatísticas de GWAS de duração do QRS.
- Hipóteses alternativas: efeito dirigido por variante ligada, não pelo frameshift; compensação em proteína que apaga o déficit de mRNA; versão encurtada funcionalmente equivalente, sem consequência fisiológica.

## 36. Rotíferos bdeloides via shiquimato (evolução)

- Título exato: "Some bdelloid rotifers may make chorismate through a complete shikimate pathway encoded in their own genomes"
- URL: https://conjectures.claude.com/genome-gazing/36
- Status: sem Outcome no texto; Open não verificado no texto extraído.
- Menor afirmação testável: rotífero bdeloide cultivado sem fonte externa produz corismato ou aminoácido aromático marcado a partir de precursor marcado, e a produção some ao silenciar um gene da via.
- Evidência e amostra: montagens de três gêneros bdeloides codificam os sete passos da via do shiquimato; em Adineta ricciae, três genes em um cluster dão conta de tudo, com leituras de DNA ligando o cluster ao DNA rotífero vizinho (58 e 43 leituras atravessando as duas junções, dentro da faixa de 33 a 134 em 40 sítios controle). O cluster é fracamente transcrito e tem íntrons removidos por splicing: 107 leituras de RNA spliced contra 7 unspliced. As enzimas previstas dos três gêneros retêm pelo menos 91 de 92 resíduos de sítio ativo quase invariantes.
- Limitação reconhecida: os genes podem ser de contaminante fúngico ou protista, embora as leituras desfavoreçam; o cluster parece dispensável, ausente em A. steineri e em um haplótipo de A. ricciae; transcrição sozinha não mostra produção de corismato; expressão dos genes não covariou em A. ricciae como se esperaria de via corregulada; sequência sozinha não mostra enzima ativa.
- Dado público nomeado: montagens GenBank de bdeloides (por exemplo GCA_900240375.1, GCA_905249995.1, GCA_022393275.1), leituras SRA (ERR2135445 a ERR2135447), RNA-seq PRJEB39927, Swiss-Prot, TrEMBL, UniRef50.
- Hipóteses alternativas: contaminação eucariótica nas montagens; genes horizontais presentes mas inativos ou usados para outra coisa que não síntese de corismato; via completa só em parte das linhagens, em perda evolutiva, como sugere Rotaria com AROM interrompido por códons de parada.

## 188. Repetições peptídicas de Bifidobacterium, código de pareamento (código genético, em sentido amplo)

- Título exato: "Peptide repeats in a Bifidobacterium protein family may pair by a one-to-one code, like DNA bases"
- URL: https://conjectures.claude.com/genome-gazing/188
- Status: sem Outcome no texto; Open não verificado no texto extraído.
- Menor afirmação testável: peptídeos sintéticos dos dois braços pareiam fisicamente só quando a ordem de um braço é o complemento reverso do outro pelo código de tipos, e permutar a ordem quebra o pareamento.
- Evidência e amostra: genomas de três espécies de Bifidobacterium mostram família de beta-hairpins previstos cujos braços misturam tipos de repetição em ordem irregular, mas cada tipo enfrenta quase sempre o mesmo parceiro. Em B. stellenboschense, todos os 23 pares de repetição de oito e sete resíduos casam, contra média de 8,6 ao permutar tipos; permutação mais estrita média 17,9 e chega a 23 em 0,3% das tentativas. Em B. jacchi, 19 de 20 pares localizáveis casam. Preditor de estrutura ESMFold2 pareia 24 de 24 desenhos totalmente casados como duas cadeias e 5 de 24 controles com ordem permutada, todos fora de registro.
- Limitação reconhecida: o espelhamento pode surgir sem pareamento por tipo se os dois braços cresceram por duplicação em tandem de poucos pares casados; simulações desse modelo casaram todos os 23 pares em até 23% das tentativas. Pareamento pode ser artefato de preditor de estrutura, que erra com confiança em repetições e tolera mismatch; fora da família Bifidobacterium, só 1 de 50 mudanças de tipo entre homólogos próximos foi espelhada no outro braço.
- Dado público nomeado: montagens Bifidobacteriaceae (GCF_000741785.1, GCF_010667685.1, GCF_009078285.1), GTDB release 232, modelos AlphaFold DB, proteínas metagenômicas e UniRef50.
- Hipóteses alternativas: duplicação em tandem gerando espelhamento sem código de pareamento; alinhamento por comprimento de repetição e um tipo comum por hairpin explicando a maioria dos matches em outras famílias; artefato de preditor de estrutura.

## 166. Musgos que matam células infectadas (defesa de planta)

- Título exato: "Most mosses and some hornworts may have an inflammasome-like module in which an NLR-fused caspase cleaves gasdermin"
- URL: https://conjectures.claude.com/genome-gazing/166
- Status: sem Outcome no texto; Open não verificado no texto extraído.
- Menor afirmação testável: a caspase fundida a NLR de um musgo cliva a gasdermina vizinha após o aspartato do linker, in vitro ou em célula, e o fragmento abre poros ou mata a célula.
- Evidência e amostra: genomas de 193 espécies de musgo: 147 codificam caspase intacta fundida a NLR, com resíduos catalíticos e de bolso de substrato de caspases animais. Gene de gasdermina a até 30 kb de 138 de 168 loci de caspase (82%), contra 19 de 17.037 outros loci NLR (0,1%). O aspartato do linker da gasdermina é conservado: as 8 substituições de códon o mantêm, contra cerca de 70 de 302 nos aspartatos controle. O par de genes e o aspartato recorrem em duas de cinco famílias de antóceros.
- Limitação reconhecida: os dois genes podem ser vizinhos só por ordem gênica herdada, os loci de musgo descendem de um locus ancestral; um gene ARF-GAP sem relação vizinhou a caspase quase tão seguido quanto a gasdermina; aspartato conservado sozinho não prova clivagem; modelos de estrutura colocaram o aspartato no sítio ativo em só 4 de 11 pares; em antóceros sem caspase-NLR intacta o aspartato persiste, então outra protease pode clivar.
- Dado público nomeado: montagens GenBank de musgos (por exemplo GCA_014871845.1, GCA_050083955.1), montagens e leituras SRA de antóceros, genomas de plantas com semente, Swiss-Prot para sítios de caspase.
- Hipóteses alternativas: vizinhança por herança de ordem gênica sem relação funcional; gasdermina clivada por outra protease, não pela caspase fundida; módulo presente mas sem papel em morte de célula infectada, ou resíduo evolutivo em perda.

## 112. Bactérias do intestino de cavalo e fragmentos de anticorpo (microbioma) — correção de tema

- Título exato: "Horse gut bacteria may use distinct DNA sequences to encode near-exact fragments of host antibodies"
- URL: https://conjectures.claude.com/genome-gazing/112
- Status: sem Outcome no texto; Open não verificado no texto extraído.
- Correção: não é conjectura de genes de defesa antifago. É mimetismo: bactérias residentes do intestino de equídeos codificariam e exportariam fragmentos quase exatos de proteínas do hospedeiro, sobretudo IgA e seu receptor de transporte pIgR, como possíveis decoys ou sinais no muco rico em IgA.
- Menor afirmação testável: bactéria do intestino de equídeo produz e exporta o fragmento previsto de IgA ou pIgR, detectável como peptídeo no conteúdo intestinal ou em cultura, com a sequência de DNA distinta da do cavalo.
- Evidência e amostra: metagenomas de intestino de equídeos de 14 estudos: de 9.830 peptídeos bacterianos previstos após sinal de exportação, 45 casam com proteínas de cavalo, 13 em motivos universalmente conservados e 32 em proteínas secretadas (anticorpos, pIgR, apolipoproteína A-I); controles invertido e embaralhado deram 1 e 3 matches. Um fragmento é idêntico a 32 resíduos do alelo de IgA mais comum em cavalos domésticos. Em 697 resíduos idênticos aos de anticorpos ou pIgR do cavalo, os genes compartilham 194 códons (28%) com o cavalo, contra 204 esperados por acaso e 90 a 100% no controle de contaminação. Em 11 corridas, 75 leituras brutas atravessam a junção entre sinal de exportação e fragmento.
- Limitação reconhecida: os peptídeos podem ser pedaços de proteínas abundantes do intestino, não mímicos do hospedeiro, muitos casaram com proteínas microbianas; matches com proteínas de cavalo excederam os de outros hospedeiros só 1,7 a 3,5 vezes, não as 10 esperadas; DNA sozinho não mostra que a bactéria produz ou exporta os fragmentos; fragmentos apareceram em pelo menos oito amostras registradas como não equídeas.
- Dado público nomeado: bins genômicos de intestino de equídeos, metagenomas de equídeos no SRA (por exemplo PRJEB47977), genomas de cavalo GCF_041296265.1 e GCA_002863925.1, genoma de rinoceronte negro GCF_020826845.1 como outgroup.
- Hipóteses alternativas: contaminação com DNA de cavalo, enfraquecida pelo teste de códons mas não excluída para cópias antigas capturadas; fragmentos como subproduto de proteínas bacterianas abundantes sem função de mimetismo; origem por captura antiga de sequência do hospedeiro em vez de evolução de novo, questão que a página deixa aberta.

---

## Divergências e observações para a seleção

1. ID 112 fora do rótulo "genes defesa": é mimetismo de anticorpo. Se o estrato desejado era defesa bacteriana, a vizinha 95 (retroelemento gerador de diversidade em bactérias do intestino de equídeo reescrevendo peptídeos, com papel de defesa proposto) encaixa melhor; manter a 112 vale se o estrato é microbioma e interação hospedeiro-microbioma.
2. ID 188 é "código" de pareamento de repetições peptídicas, não código genético no sentido de códon. Encaixa no estrato se a intenção era código de pareamento tipo DNA; se era código genético estrito, trocar.
3. Nenhuma das 12 mostrou seção Outcome no texto extraído em 2026-12-22. Status Open não verificado no texto para 11 delas (233 registrada Open na varredura do mesmo dia). Conferir badge ao vivo antes de qualquer decisão de candidatura.
4. Padrão útil para o piloto: as fichas humanas computacionais (144, 26, 281, 25) e a 233 têm dado público nomeado e reanalisável já; 239, 324, 217, 166, 36, 188 e 112 dependem de bancada ou coleta para a afirmação menor, com computação como refinamento e desenho do teste.
