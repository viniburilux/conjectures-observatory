# Conjecture 281 — a decisive protein test for sarcalumenin

Public scientific summary, 2026-12-22. Conjecture:
https://conjectures.claude.com/genome-gazing/281 — "A common human
frameshift may reduce and shorten the long form of the muscle protein
sarcalumenin."

This page states the question, the competing explanations, the smallest
experiment that separates them, the decision criteria fixed in advance,
and the current feasibility state. It is a design summary, not a result.

## The decisive question

Does genotype at the SRL frameshift site determine long-form sarcalumenin
protein amount and length in human muscle, as DNA and RNA predict, or does
protein-level compensation erase the effect?

The DNA/RNA chain is already closed in public data: the reference allele
breaks the long-form reading frame (predicted stop at 486 aa), the deletion
allele rs58255304 restores the 932 aa form, and an upstream splice bypass
on the reference allele predicts an 857 aa form. Reference homozygotes are
22.8% of gnomAD genomes. In 58 heterozygotes, the reference allele yields
0.39x the long-form exon RNA reads of the deletion allele (95% CI
0.35–0.44), and about 92% of reference-allele long-form mRNA encodes the
shortened version. What is missing is protein. That is the whole
experiment.

## Competing explanations, with divergent predictions

1. **Conjecture true.** Total long-form protein in reference homozygotes is
   about 0.4x deletion homozygotes, mostly the 857 aa form; heterozygotes
   intermediate; 932-specific peptide essentially absent in reference
   homozygotes.
2. **Protein compensation (simplest rival).** Translation, frame
   restoration or protein stability normalizes abundance and/or length
   despite the mRNA. Prediction: total long-form protein equal across
   genotypes, or 932 peptide present in reference homozygotes.
3. **Linked-variant rival.** A tightly linked missense variant, rs9924822,
   or another of the 13–20 linked variants drives the associations and the
   frameshift is inert at protein level. Prediction: protein tracks the
   rs9924822 haplotype, not the G-run, when the two are separated.
4. **Unstable shortened protein.** The 857 form is made but degraded.
   Prediction: total long-form protein low in reference homozygotes with no
   corresponding 857 accumulation. This refines, rather than refutes, the
   deficit claim.

Note on Hardy–Weinberg: genotype frequencies match HW within ancestry
groups, which argues against reference-assembly error, but HW proves
segregation, not function, and does not exclude a haplotype-correlated
artifact. The protein assay, not HW, is the decisive step.

## Minimum decisive experiment

Targeted mass spectrometry (PRM) with heavy-isotope peptide standards in
genotyped human skeletal muscle: three genotype groups at rs58255304
(reference/reference, reference/deletion, deletion/deletion), target n=15
per group, sex-balanced, ancestry recorded and adjusted, blinded sample
order, pre-registered analysis.

Primary endpoints are within-sample molar ratios, so loading and tissue
composition cannot manufacture the result:

- 932-specific peptides inside the 75 aa segment the bypass removes
  (candidates ESPIIVAQEETEDANEEAPLR and AEEPEEGHQGR);
- shared long-form peptides upstream of both splice sites, for total
  long-form abundance (candidates ALYADTAPQDK and DAAGPGEEK, with
  LLLHYPDGR and NGPPVASALPPGGAK in reserve);
- the 857 fraction inferred as total long-form minus 932.

Panel correction, 2026-12-22: two earlier shared candidates,
YQLYTGAEPTTSEFTVLMHGPK and ADLIFVVFDPTK, also occur in the canonical
473 aa short form, so they measure total SRL, not total long form. They
are demoted to total-SRL controls and short-form estimation by
difference. The corrected long-form candidates above are absent from the
short form.

An audit correction matters here: trypsin cannot yield a usable
bypass-junction peptide, because the spanning peptide would be 53 aa. A
junction peptide from an alternative protease (Asp-N candidate
DPQEAEEPQEGGAPQEGGEPQEEETE) is orthogonal confirmation only, never the
primary readout. Total-SRL western or affinity assays are likewise weak
endpoints: total SRL is predicted to change only about 10%, so they cannot
decide.

Controls: short-form SRL peptides, fibre-type covariates (MYH7/MYH2/MYH1),
CASQ1/CASQ2, SERCA2a/ATP2A2 never as sole normalizer, recombinant 932 and
857 standards for assay validation, and rs9924822 genotyped in every donor
to test the linked-variant rival. Peptide panel avoids peptides containing
rs9924822 or other linked coding variants and glycosylation sequons. The
limit of quantification for 932 peptides must reach 2–5% of the
deletion-homozygote signal, or near-absence is inconclusive rather than
negative. Direct orthogonal genotyping validated for a 1 bp G-run indel,
with no reliance on imputation.

Power: predicted total-protein ratio about 0.4. At n=15 per group the
primary contrast is powered above 0.96 even at log-scale SD 0.6 with
Bonferroni correction for three tests. Tight equivalence (0.85–1.18)
cannot be demonstrated at n=15, so the null below is defined as rejecting
the predicted deficit, not as proving exact equality. Blinded variance
re-estimation after 8 per group, ceiling 25 per group.

## Decision criteria, fixed in advance

- **Strong support:** 932/shared-long at most 0.15 in reference homozygotes
  versus at least 0.70 in deletion homozygotes; inferred 857 fraction at
  least 0.50 versus at most 0.25; total long-form ratio 0.25–0.60 with 95%
  CI excluding 1; heterozygotes intermediate; at least two peptides per
  class agreeing.
- **Null:** total long-form point estimate at least 0.85 with lower 95% CI
  above 0.65, or 932 peptide at comparable abundance in reference
  homozygotes. Either kills the protein-deficit claim as stated. This is
  an operational null, not a claim of tight equivalence.
- **Refinement:** total protein low but no 857 accumulation points to an
  unstable shortened form; protein tracking rs9924822 rather than the G-run
  points to the linked-variant explanation.
- **Inconclusive:** assay fails validation, standards undetected in the
  physiological range, or 932 limit of quantification above the threshold.
  Reported as inconclusive, not spun.

A causality arm (isogenic editing of the G-run and rs9924822 separately)
is phase 2, triggered only by a tissue protein effect plus pre-defined
attribution ambiguity. It is not needed for the primary decision.

## Feasibility state, honestly

- **Sample exists — open, partner-dependent.** Samples must be
  genotype-first from an already genotyped collection, with at least 18
  candidates per group confirmed before any submission. Screening from
  zero for 15 reference homozygotes would require roughly 139–329 people
  for 90% assurance depending on eligibility, and genotype frequencies
  vary strongly by ancestry. Confirming inventory, consent for rs58255304
  genotyping and aliquot sufficiency is the first feasibility question for
  any collaborating laboratory.
- **Readout works — peptide panel closed computationally, matrix
  validation partner-dependent.** Exact and Ile/Leu-equivalent substring
  search across the full UniProt human proteome with isoforms (286,017
  entries) finds the 932-specific peptides unique to the 932 form, the
  corrected long-form peptides unique to long SRL entries and absent from
  the 473 aa short form, and the Asp-N junction peptide compatible only
  with the 857 form. rs9924822 is mapped as Asn294Ser in the long
  transcripts; no panel peptide contains position 294, so it causes no
  analytical interference in the PRM assay. It remains a strong causal
  rival because linkage disequilibrium with rs58255304 is r² 0.988–1.000
  across 1000 Genomes populations, so informative discordant donors will
  be rare and tissue regression alone cannot assign causality. Remaining
  before ordering standards, with the partner proteomics core: common
  coding variants inside peptide intervals, near-isobaric peptides,
  detectability and limit of quantification in muscle matrix by spike-in.
- **Size reachable — closed.** Power calculation is reproducible, the
  equivalence limit is named, and the variance re-estimation rule is fixed.

Human tissue work sits under the collaborating institution's ethics
approval and existing biobank consent. No pathogen or dual-use concern.
Results, positive, null or inconclusive, are meant to be shared publicly
with peptide-level data, code and the pre-registered criteria above.

## Method note

This design came out of a systematic reading of the conjectures catalog:
smallest testable claim first, strongest rival with a divergent prediction,
computational reanalysis of what public data can close, then the smallest
bench experiment that decides the rest, with an adversarial audit pass
before any approach. The audit changed this design in three places: the
junction peptide, the null definition, and genotype-first sampling. Those
corrections are recorded above rather than hidden, because a design that
survives its own audit is the deliverable.
