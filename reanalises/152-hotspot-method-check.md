# Conjecture 152: Insertion density is not hotspot membership

[English](#english) · [Português](#português)

## English

**Synthetic method check, 23 December 2026.** We compared the window rule in [Claude Conjecture 152](https://conjectures.claude.com/animals-and-humans/152) with the neighbor count in [Levi's public reanalysis](https://github.com/kamenlevi/claude-conjecture-152), at revision `a27f3e80668262f3ef9415b192ea0a506a25e29e`, script `03c_gnomad_score_1000g_and_palsson.py`. The conjecture starts with at least five rare tandem duplications in 1 kb, tests against a shuffled background and merges qualifying windows. The external function counts nearby rare short insertions by length, without checking every counted neighbor against adjacent sequence.

| Synthetic control | Observed result |
| --- | --- |
| 1 kb with ten qualifying 3-base insertions, only one a tandem duplication | The external count was 10, meeting its density threshold. The tandem count was 1, below the conjecture's initial filter. |
| Empty successful query versus an immediate indexed-query error | Both calls returned identical fields and zeros. An isolated zero is not evidence of a successful query. |

The code points to gnomAD `release/4.1` even though its comment and the conjecture cite v4.1.1. The [release note](https://gnomad.broadinstitute.org/news/2026-03-gnomad-v4-1-1) does not show that the relevant sites differ. These controls establish differences between methods. They do not show an error in the published data, reconstruct the original hotspot intervals or test parental origin.

## Português

**Teste sintético do método, 23 de dezembro de 2026.** Comparamos a regra de janelas da [Conjectura 152](https://conjectures.claude.com/animals-and-humans/152) com a contagem de vizinhos da [reanálise pública de Levi](https://github.com/kamenlevi/claude-conjecture-152), na revisão `a27f3e80668262f3ef9415b192ea0a506a25e29e`, script `03c_gnomad_score_1000g_and_palsson.py`. A conjectura parte de pelo menos cinco duplicações raras em tandem em 1 kb, testa contra um fundo embaralhado e une as janelas qualificadas. A função externa conta inserções curtas e raras por comprimento, sem verificar se cada vizinho contado copia a sequência adjacente.

| Controle sintético | Resultado observado |
| --- | --- |
| 1 kb com dez inserções elegíveis de três bases, só uma em tandem | A contagem externa foi 10, atingindo o corte de densidade. A contagem de duplicações em tandem foi 1, abaixo do pré-filtro da conjectura. |
| Consulta bem-sucedida e vazia contra erro imediato de consulta indexada | As duas chamadas devolveram os mesmos campos e zeros. Um zero isolado não prova que a consulta funcionou. |

O código aponta para `release/4.1` do gnomAD, embora o comentário no código e a conjectura citem v4.1.1. A [nota da versão](https://gnomad.broadinstitute.org/news/2026-03-gnomad-v4-1-1) não demonstra diferença nos sítios relevantes. Os controles estabelecem diferenças de método. Não mostram erro nos dados publicados, não reconstroem os intervalos originais e não testam origem parental.
