# Conjecture 233: Did MRI phase track the timing of EEG slow waves?

[English](#english) · [Português](#português)

## English

**Exploratory check, 22 December 2026.** We aligned EEG to the acquisition time of each MRI slice in two public human sleep recordings. The association was strongest at zero shift in one run and at +0.5 s in the other. This is a check on timing and on the usefulness of a simple correlation, not a replication or a test of the full source model.

### Question and data

[Anthropic's Claude Conjecture 233](https://conjectures.claude.com/genome-gazing/233) proposes that magnetic fields produced by neuronal currents during slow waves in human NREM sleep can shift MRI phase directly, with no measurable delay. It predicts a spatial pattern and sign as well as timing. We asked a narrower question: with timing reconstructed per slice, does a simple measure of phase–EEG association consistently peak at zero shift?

We used complex MRI and corrected EEG from [OpenNeuro ds005127](https://github.com/OpenNeuroDatasets/ds005127), release 2.0.3. The two runs were `sub-00047/ses-2`, acquisition `20160630T0600` (A), and `sub-00056/ses-2`, acquisition `20160921T2336` (B). In a preliminary audit of one sleep run per participant, 12 of 16 runs had one more scanner pulse than MRI volumes; four had fewer pulses than volumes. Pulse counts alone cannot establish the pairing. This audit does not show that the analysis on the conjecture page used the wrong alignment.

### Method

- Both selected runs had 108 volumes and 109 scanner pulses. The probe used the first 108 raw EEG `R128` trigger times as volume starts; intervals were about 3 s. The maximum difference between raw and corrected-EEG trigger times was 3.8 ms (A) and 2.2 ms (B). Agreement between marker streams does not independently prove that the first trigger is the first volume's start.
- The probe accounted for the sequence's 50 slices in the documented interleaved order, 60 ms apart (2.94 s between the first and last slices), using the midpoint of each slice's phase-sensing window. The frontal EEG proxy averaged F3/Fz/F4 relative to the two mastoid-region reference channels and used a 0.3–2.5 Hz band-pass. The MRI probe calculated relative phase in bright 8 × 8 tiles and removed a spatial plane per slice and volume.
- Per slice, we kept the same eligible N2/N3 volumes for all five comparisons. A positive shift samples EEG later than the corresponding MRI slice time. The statistic is the median absolute Pearson correlation across eligible tiles, not a signed field estimate or an inferential test.

| Run | Median eligible volumes across slices | −3 s | −0.5 s | 0 s | +0.5 s | +3 s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 48 | 0.0977 | 0.1263 | 0.1043 | **0.1349** | 0.0984 |
| B | 65 | 0.0924 | 0.1101 | **0.1220** | 0.1184 | 0.1143 |

### What would make the next test decisive?

A nonzero correlation can appear away from the proposed timing. Two runs, a frontal EEG proxy and an unsigned tile statistic cannot tell us whether the predicted field is present. This analysis neither confirms nor refutes the conjecture and did not fit a spatial current model or fully control for motion, respiration or cardiac effects. The next test should predefine the expected position, sign and timing of the phase pattern; compare against magnitude and physiologically matched EEG controls as well as time shifts; and check that the result holds in independent recordings with motion and physiological signals accounted for.

## Português

**Teste exploratório, 22 de dezembro de 2026.** Alinhamos o EEG ao horário de aquisição de cada fatia da ressonância em dois exames públicos de sono humano. A associação foi maior no atraso zero em um exame e a +0,5 s no outro. O teste avalia a sincronização e o que uma correlação simples consegue distinguir. Não é uma replicação nem um teste do modelo completo de fontes neuronais.

### Pergunta e dados

A [Conjectura 233 da Anthropic](https://conjectures.claude.com/genome-gazing/233) propõe que campos magnéticos gerados por correntes neuronais durante ondas lentas do sono NREM humano podem mudar diretamente a fase da ressonância, sem atraso mensurável. A hipótese prevê onde e com que sinal a mudança deve aparecer, além de quando. Fizemos uma pergunta mais estreita: alinhando o relógio por fatia, a associação simples entre fase e EEG tem seu máximo de forma consistente no atraso zero?

Usamos imagens complexas e EEG corrigido do [OpenNeuro ds005127](https://github.com/OpenNeuroDatasets/ds005127), versão 2.0.3. Os dois exames foram `sub-00047/ses-2`, aquisição `20160630T0600` (A), e `sub-00056/ses-2`, aquisição `20160921T2336` (B). Na checagem preliminar de um exame de sono por participante, 12 de 16 exames tinham um pulso do scanner a mais que volumes de ressonância; os outros quatro tinham menos pulsos que volumes. Contar pulsos por si só não determina o pareamento. Essa checagem não mostra que a análise na página da conjectura usou o alinhamento errado.

### Método

- Cada exame selecionado tinha 108 volumes e 109 pulsos. Usamos os horários dos primeiros 108 marcadores `R128` do EEG bruto como início dos volumes, com intervalos de cerca de 3 s. A diferença máxima entre os horários dos marcadores no EEG bruto e no corrigido foi de 3,8 ms (A) e 2,2 ms (B). A concordância entre as séries não comprova, de forma independente, que o primeiro pulso abre o primeiro volume.
- O teste seguiu a ordem intercalada documentada das 50 fatias, espaçadas por 60 ms (2,94 s entre a primeira e a última), usando o ponto médio da janela sensível à fase de cada fatia. A medida de EEG frontal foi a média de F3/Fz/F4 com referência aos dois canais na região das mastoides e filtro passa-faixa de 0,3 a 2,5 Hz. Na ressonância, calculamos a fase relativa em blocos claros de 8 × 8 e removemos uma tendência espacial plana por fatia e volume.
- Para cada fatia, mantivemos o mesmo conjunto de volumes elegíveis de N2/N3 nas cinco comparações. Um deslocamento positivo amostra o EEG depois do horário correspondente da fatia. A medida foi a mediana do valor absoluto da correlação de Pearson entre os blocos elegíveis, não uma estimativa do campo com sinal nem um teste inferencial.

| Exame | Mediana de volumes elegíveis entre fatias | −3 s | −0,5 s | 0 s | +0,5 s | +3 s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 48 | 0,0977 | 0,1263 | 0,1043 | **0,1349** | 0,0984 |
| B | 65 | 0,0924 | 0,1101 | **0,1220** | 0,1184 | 0,1143 |

### O que tornaria o próximo teste decisivo?

Uma correlação pode aparecer fora do horário previsto. Dois exames, uma medida frontal de EEG e uma correlação em valor absoluto por bloco não permitem dizer se o campo previsto está presente. A análise não confirma nem refuta a conjectura: não ajustou um modelo espacial das correntes nem controlou por completo movimento, respiração ou efeitos cardíacos. No próximo teste, vale definir de antemão a posição, o sinal e o horário esperados do padrão de fase; comparar com a magnitude da ressonância e com controles de EEG pareados pela fisiologia, além dos deslocamentos de tempo; e testar se o padrão se mantém em gravações independentes, levando em conta o movimento e os sinais fisiológicos.
