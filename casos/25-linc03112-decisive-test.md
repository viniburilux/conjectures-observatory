# Conjecture 25 — a decisive test for a hidden peptide in LINC03112

Public scientific summary, 2026-12-23. Conjecture:
https://conjectures.claude.com/genome-gazing/25 — "The human noncoding RNA
LINC03112 may encode a peptide conserved across jawed vertebrates."

This page states the smallest claim, the competing explanations, what public
data can still settle, the smallest bench experiment that decides the rest,
and the decision criteria fixed in advance. It is a design summary with one
computational reanalysis round and a partial stage 0 re-search executed on
2026-12-23. Stage 0 found no peptide evidence, and that absence does not
refute the claim, for the digest and sensitivity reasons stated below. The
endogenous tag plus PRM bench test remains the decisive step.

## The smallest claim

Human neural or retinal cells that express the alternative LINC03112 exon
translate its 42-codon ORF (GRCh38 chrX:2,584,026–2,584,154, minus strand,
identical on Y in PAR1) and produce the predicted 42 aa peptide
`MQSLISPVTKAILVALFIFAILLILYVILWYICRDVDCDHGI` as a stable, specifically
detectable molecule — beyond any cis-regulatory role of the ORF on the
neighbouring gene DHRSX.

Function (for example a SERCA-like membrane partner, by analogy with DWORF
and pTUNAR) is explicitly not part of this claim. Existence and stability
come first; a peptide can exist and still have redundant or conditional
function, consistent with viable mice apparently lacking the gene.

What is already closed in public data: in 706 nonprimate species with an
intact ORF, 595 encode exactly this peptide; at cod and eel loci that lost
the adjacent dhrsx, amino acid changes are 0 and 3 against 43 and 46
expected from neighbouring DNA divergence; over 99% of human brain junction
reads join the exon to the last LINC03112 exon and none directly to DHRSX;
ribosome footprints are in frame in rat neurons (87% of 217) and span the
mouse ORF, but primate footprints partly favour an overlapping ORF and do
not establish that primates make the peptide. That primate gap is the
experiment.

## Reanalysis round 1 (2026-12-23): sequence, digest, uniqueness

Code and results are kept with the observatory reanalyses. Findings:

- Sequence confirmed from Ensembl; X and Y copies identical. Kozak context
  `GGGGCC|ATGC`. The 400 nt upstream are 83% GC, a real constraint for guide
  and primer design.
- The overlapping rival ORF is named: an ATG 106 nt upstream, frame +2,
  encoding a 73 aa product. Any decisive test must separate the two frames,
  not just detect "translation at the locus".
- Tryptic digestion is the analytical bottleneck. Only three peptides:
  `MQSLISPVTK` (aa 1–10, the one good observable), a 24 aa ultra-hydrophobic
  membrane stretch (aa 11–34), and `DVDCDHGI` (aa 35–42, 8 aa, one
  cysteine; corrected 2026-12-23, an earlier draft said two). Standard
  shotgun proteomics therefore has essentially one peptide to find. Absence in public datasets is weak evidence by design.
- Uniqueness is closed: exact and Ile/Leu-equivalent substring search across
  the full UniProt human proteome with isoforms (349,203 entries) finds zero
  hits for the full peptide, all three tryptic peptides, the Met-cleaved
  form, and missed-cleavage products. They are unique, and the peptide is
  annotated nowhere in human UniProt. Predicted GenBank entries in other
  species with the exact sequence are annotation propagation, not detection.
- Public proteomics inventory: human brain PXD007160 (TMT) and PXD010138,
  brain DIA PXD034525 (Panorama Public), human retina PXD001242 and
  PXD008462. Raw files run to tens of GB per dataset.

## Competing explanations, with divergent predictions

1. **Stable peptide (conjecture).** Endogenous tag knocked into the 42-codon
   ORF is detected in membrane fractions, signal abolished by mutating its
   ATG, DHRSX RNA and protein unchanged; targeted MS finds `MQSLISPVTK`
   co-eluting with a heavy standard.
2. **Cis-regulatory nascent chain only (simplest rival).** The ORF is
   translated to regulate DHRSX; no stable product accumulates. Prediction:
   ATG mutation changes DHRSX output, while tag signal stays at background
   even when the exon RNA is abundant and assay controls work.
3. **Overlapping ORF is the primate product.** The 73 aa frame is translated
   instead of, or much more than, the 42 aa frame in human cells.
   Prediction: tag in the overlapping frame signals, tag in the 42 frame
   does not; mutating the upstream ATG removes footprints assigned to the
   locus.
4. **Pervasive translation, unstable peptide.** Ribosomes translate the ORF
   but the product is rapidly degraded. Prediction: footprints and possibly
   proteasome-inhibitor rescue, but no steady-state tag or PRM signal above
   a stated limit of quantification.
5. **DNA/RNA element conservation.** Selection acts on splicing or RNA
   structure, not the peptide. Prediction: synonymous disruption of the
   element changes exon inclusion or DHRSX, while peptide-frame mutations
   that preserve the element do nothing; no peptide is detected.

## Stage 0 executed (partial, 2026-12-23)

Stage 0 is the no-bench re-search of public data. It was executed partially
on 2026-12-23, and the honest state is: no peptide evidence found, and the
absence does not bound a plausible microprotein abundance, so it does not
refute the claim. What was run, and what was not:

- **Retina PXD001242, sample 6939:** 78,144 MS2 spectra re-searched against
  the pre-defined bar for `MQSLISPVTK` (and its Met-cleaved form). Zero hits.
- **Aggregators and the second retina dataset:** PeptideAtlas, EBI, ncORF,
  Panorama Public and PXD008462 all returned zero evidence for the peptide.
- **Original brain search:** the target peptide was not in the FASTA used by
  the original brain search, so that search could not have found it either
  way. DHRSX, the neighbouring gene, also returned zero protein groups
  there, which marks that dataset as uninformative for a low-abundance
  membrane peptide rather than evidence of absence.
- **Not executed:** a full OpenProt check, PepQuery-type spectrum-level
  validation, and complete RAW re-searches of the brain and retina datasets
  (PXD007160, PXD010138, PXD034525, PXD001242, PXD008462) were not run, due
  to access and bandwidth limits. They remain open stage 0 items, together
  with human Ribo-seq reprocessing scoring the 42-codon frame against the
  overlapping 73 aa frame, and the exon junction atlas across candidate
  cell systems.
- **What the absence means:** with one good tryptic peptide, a short 8 aa
  second peptide (`DVDCDHGI`, one cysteine) and an ultra-hydrophobic
  membrane stretch, standard shotgun data are expected to miss a
  microprotein present at a plausible 10^2 to 10^4 copies per cell. The
  zero hits above therefore do not limit abundance in that range and do
  not refute the conjecture. The pre-defined positive bar is unchanged:
  `MQSLISPVTK` in at least two independent datasets with spectrum-level
  validation would largely close existence; anything less is provisional.

Conclusion of stage 0 so far: public data have not settled existence in
either direction. The decisive test is the bench experiment below:
endogenous tag knock-in with an ATG-mutant control, read out in membrane
fractions and confirmed by PRM against a heavy standard.

## Stage 1 — minimum decisive bench experiment

System: the human neural system with the highest measured exon junction
expression among iPSC-derived neurons (H9 evidence exists), retinal
organoids, and a screened cell line panel. Expression is confirmed by
junction ddPCR before any editing; a system without the exon decides
nothing.

Editing, all isogenic, at least three independent clones per genotype:

- **C-terminal small tag knock-in** (HiBiT or HA) immediately before the
  42-ORF stop codon. Because the locus is in PAR1 with identical X and Y
  copies, edit fraction is quantified over total copies by amplicon
  sequencing and cell sex/copy number recorded.
- **ATG-mutant control**: same tag allele with the 42-ORF start codon
  mutated. This is the control that kills the signal without removing the
  RNA; exon RNA and DHRSX are measured in every arm.
- **Overlapping-frame arm**: tag in the 73 aa frame, and/or mutation of its
  upstream ATG, to give rival 3 its own chance to signal.
- Untagged wild type and a tag-positive control locus for assay validity.
  If the C-terminal tag is silent while RNA is intact, an N-terminal tag arm
  is the pre-registered fallback, since a tag on a 42 aa membrane peptide
  can plausibly destabilize it or block insertion.

Primary readout: tag signal (luminescence or immunoblot) in membrane-enriched
fractions, ATG-dependent, normalized to exon RNA; confirmed orthogonally by
targeted PRM for `MQSLISPVTK` against a heavy-isotope standard with
spike-in limit of quantification in the same matrix. DHRSX RNA/protein is a
guard readout in all arms: an edit that moves DHRSX outside 0.8–1.25× wild
type cannot cleanly separate peptide existence from cis-regulation.

## Decision criteria, fixed in advance

- **Strong support:** tag signal at least 10× the ATG-mutant arm and at
  least 5 SD above untagged background in at least three clones, exon RNA
  and DHRSX within 0.8–1.25× wild type, and PRM co-elution of endogenous
  `MQSLISPVTK` with the heavy standard. Either readout alone with the ATG
  control is support; both together close the claim.
- **Operational null:** exon RNA confirmed abundant, tag assay validated at
  the control locus, PRM spike-in limit of quantification stated in copies
  per cell, and still no ATG-dependent signal. This bounds steady-state
  peptide below that limit in that system; it does not prove the peptide
  never exists in any human cell, and it is reported as a bound, not spun.
- **Refinement:** signal only in the overlapping frame (rival 3 wins in
  human cells); signal only after proteasome inhibition (unstable product,
  rival 4); ATG mutation moves DHRSX without stable peptide (cis-regulatory
  rival 2); synonymous element disruption moves splicing/DHRSX while
  peptide mutations do not (rival 5).
- **Inconclusive:** exon not expressed in the chosen system, edit fraction
  over PAR1 copies unquantified, tag arm silent without the N-terminal
  fallback run, or PRM limit of quantification above the plausible range
  set by detection controls.

## Feasibility state, honestly

- **Sample exists — open, measurable cheaply.** Brain and retina expression
  and H9-neuron spliced RNA are documented; expression in a specific
  editable line is not yet measured. Junction ddPCR screening is days of
  work and gates everything else.
- **Readout works — uniqueness closed, detectability open.** Peptides are
  unique across the human proteome; the digest leaves one good tryptic
  peptide (`MQSLISPVTK`), an ultra-hydrophobic 24 aa stretch, and an 8 aa
  C-terminal peptide with one cysteine (`DVDCDHGI`, corrected 2026-12-23),
  so PRM with heavy standard and membrane enrichment, plus the tag arm,
  carry the decision. Spike-in in matrix sets the real limit. The partial
  stage 0 re-search (78,144 MS2 spectra in PXD001242 sample 6939, plus
  aggregator checks, all zero hits) does not bound a plausible abundance
  of 10^2 to 10^4 copies per cell and does not refute the peptide; it only
  confirms that shotgun absence was the expected outcome.
- **Size reachable — closed.** The predicted effect is signal versus
  background, not a small ratio; three clones per genotype across three
  differentiations separate clone effects from genotype. The null is a
  quantified bound, not an equivalence claim.

Human cell work sits under the collaborating institution's ethics and
biosafety approvals; no pathogen or dual-use concern. Results — positive,
null bound, or refinement — are meant to be shared publicly with peptide-level
data, code and these pre-registered criteria, within six months.

## Method note

Smallest testable claim first, strongest rival with a divergent prediction,
computational reanalysis of what public data can close, then the smallest
bench experiment that decides the rest. Round 1 changed the design in one
place: the digest analysis demoted public proteomics absence from evidence
against the peptide to a bounded, expected outcome, and promoted the
ATG-controlled endogenous tag to the decisive readout. The partial stage 0
execution on 2026-12-23 confirmed that expectation empirically: zero hits
where the search could see the target, one brain search that never
contained the target in its FASTA, and the full RAW, OpenProt and PepQuery
checks still open for access and bandwidth reasons.
