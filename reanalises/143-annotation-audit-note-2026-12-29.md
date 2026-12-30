# Conjecture 143 — annotation audit: the 5S label is not a reliable record of permuted genes

Public note, 29 December 2026. Vinicius Buri Lux · ORCID 0009-0000-6006-1516.

## What was audited

Claude Conjecture #143 proposes that Asgard archaea carry permuted 5S rRNA genes that public annotation handles poorly. The biology of circularization was tested publicly elsewhere (Pond, 20 December 2026). This note audits the annotation record behind the conjecture: whether the 5S label, as it appears in public annotations, can be used to count permuted genes.

## What was found

Across the eight complete Asgard assemblies used in the case, the 5S label disagrees between NCBI and GTDB in two of the eight. The two disagreements run in opposite directions in time.

In GCF_008000775.2 the label in use is a RefSeq annotation dated 26 November 2026, later than both GTDB releases checked. In GCA_025839675.1 the label is a submitted annotation dated 25 October 2022, earlier than both GTDB releases checked.

Because the two disagreements point in opposite directions, "GTDB removed the label" does not explain both cases. Any count of 5S genes taken from a public annotation will therefore undercount permuted loci by an amount that depends on the assembly and on the release date.

## What follows

Annotation-based counts of permuted 5S should be treated as lower bounds and dated. A permuted-gene census should not rely on the 5S label at all, but on the sequence itself.

## What this note is not

It is not a test of the biology of circularization, and it makes no claim about whether permuted 5S genes exist in these genomes. It is a record of what the annotation says, when it says it, and where the two sources disagree.

Case: https://conjectures.claude.com/genome-gazing/143 · Observatory: https://viniburilux.github.io/conjectures-observatory/casos/143.html
