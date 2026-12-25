# O que erramos / What we got wrong

Correção pública é parte do método. Caso fraco não vai para laboratório, e leitura nossa que não sobrevive ao controle também não.

## 188, a contagem bonita não provava código

A primeira leitura tratou a contagem de pareamentos como evidência forte de código. A reanálise mostrou que duplicação com fundadores combinados produz a mesma contagem. A estatística não separava as explicações. O que separa é ordem, corridas e bigramas, e o teste cego posterior foi inconclusivo no critério pré-registrado. Evidência: [188-discriminacao.md](reanalises/188-discriminacao.md).

## 233, alinhamento antes de entusiasmo

O desenho inicial subestimou o risco de alinhamento entre EEG e MRI e o poder de fluxo e fisiologia imitarem a assinatura esperada. Reconstruir pulsos e tempos de fatia em 234 corridas mudou a pergunta: sem controle independente de fluxo e limite demonstrado de viés, aumentar amostra não decide. O tamanho necessário estimado vai de 76 a 264 participantes conforme o cenário. Evidência: [caso 233](casos/233-neuronal-field-mri-phase-sleep.md).

## 281, painel de peptídeos corrigido pela auditoria

A auditoria adversarial encontrou que peptídeos inicialmente tratados como total da forma longa também estavam na forma curta canônica. Usar aquele painel superestimaria a fração encurtada. O painel foi corrigido e testado contra o proteoma humano antes de qualquer padrão ser encomendado. A junção de 857 também não gera peptídeo tríptico utilizável; a leitura primária virou quantificação molar. Evidência: [caso 281](casos/281-sarcalumenin-decisive-test.md).

## Números que divergiram

Página, institucional, README e dados já mostraram canais abordados diferentes porque texto estático envelheceu enquanto o estado andava. A correção é fonte única: agregados em [dados.json](dados.json), cobertura por ID em [tabela-270.csv](tabela-270.csv), e texto estático sem número que possa apodrecer sozinho. Cobertura dos 270 também foi chamada de triagem sem deixar claro que 203 IDs ainda não têm veredito científico. A tabela nova separa cobertura de veredito.
