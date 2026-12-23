# Conjecture 233 / Conjectura 233: multi-echo design simulation, v1.0.0

[EEG–MRI reanalysis in English and Portuguese / Reanálise EEG–MRI em inglês e português](../233-eeg-mri-sleep.md).

## English

This directory contains the simulation code, the signed-effect decision rule and the aggregate outputs discussed on the reanalysis page. The tables are from 5,000 simulations per scenario and sample size. They are design sensitivities, not estimates of a human multi-echo effect or fixed recruitment targets. Apparent support is not evidence of neuronal origin if the experiment cannot distinguish it from a physiological source.

- `power.py` and `requirements.txt`: Monte Carlo model and pinned dependencies. `python power.py RESULTS_DIR` expects `RESULTS_DIR/participantes.csv` with `n_ER_both_modalities_reviewable` (the strict eligibility count) and `n_magnitude` (total magnitude volumes) for each participant. Exact reproduction requires regenerating those input counts from the source alignment. Participant-level calibration rows are not included.
- `margem.py`: independent decision rule for one prespecified signed effect. It takes nested 90% and 95% confidence intervals and a justified bias bound in pT; `--controles-validados` must be supplied only when the independent controls have passed.
- `poder_*.csv`: simulation grid, sample-size summaries, retention, rank checks and margin/bias sensitivity. `poder_parametros_publicos.json` omits the participant-level retention draws; the other model parameters are unchanged. `SHA256SUMS` verifies the public code and tables.

## Português

Esta pasta contém o código da simulação, a regra de decisão para o efeito com sinal e as saídas agregadas descritas na página da reanálise. As tabelas vêm de 5.000 simulações por cenário e tamanho amostral. São análises de sensibilidade do desenho, não estimativas de efeito humano multi-eco ou metas fixas de recrutamento. Suporte aparente não indica origem neuronal se o experimento não consegue distinguir uma fonte fisiológica equivalente.

- `power.py` e `requirements.txt`: modelo Monte Carlo e dependências. `python power.py PASTA_RESULTADOS` espera `PASTA_RESULTADOS/participantes.csv` com `n_ER_both_modalities_reviewable` (contagem do filtro estrito) e `n_magnitude` (total de volumes de magnitude) para cada participante. Para reproduzir os números exatos é preciso regenerar essas contagens a partir do alinhamento da fonte. As linhas de calibração por participante não acompanham a publicação.
- `margem.py`: regra de decisão independente para um efeito com sinal pré-especificado. Recebe ICs aninhados de 90% e 95% e um limite de viés justificado em pT. Use `--controles-validados` só se os controles independentes tiverem passado.
- `poder_*.csv`: grade da simulação, amostra, retenção, posto da matriz e sensibilidade à margem e ao viés. `poder_parametros_publicos.json` retira as frações de retenção por participante; os demais parâmetros são os mesmos. `SHA256SUMS` permite conferir o código e as tabelas públicas.

Data source / Fonte dos dados: Picchioni, Duyn and de Zwart, [OpenNeuro ds005127 v2.0.3](https://doi.org/10.18112/openneuro.ds005127.v2.0.3), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The derivative reported here is aggregate; no individual recordings are redistributed. / O material derivado publicado aqui é agregado; nenhuma gravação individual é redistribuída.
