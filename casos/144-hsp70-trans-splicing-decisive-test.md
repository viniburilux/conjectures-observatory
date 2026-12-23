# Conjecture 144 — a decisive test for HSP70 trans-splicing

Public scientific summary, 2026-12-23. Conjecture:
https://conjectures.claude.com/genome-gazing/144 — "Intronless human
HSP70 mRNAs may be trans-spliced onto transcripts of hundreds of distant
genes."

This page states the question, the evidence, the competing explanations,
the smallest experiment that separates them, the decision criteria fixed
in advance, the limitations, and the current feasibility state. It is a
design summary, not a result. The official page was re-read on
2026-12-23: no Outcome section appears in the extracted text; the
open/closed badge is not exposed in that text, so status must be
confirmed on the live page before any application.

## The decisive question

In stressed human cells, do HSP70 chimeras with distant genes depend
causally on the splice-donor motif at codon 601 of HSPA1A/HSPA1B, or
are they library artifacts, genomic rearrangements, or splicing from
another site? The missing link is donor dependence, seen without
reverse transcription, at a magnitude replicated outside the discovery
laboratory.

What public data already close, with numbers:

- Junctions sit at codon 601, where both HSPA1A and HSPA1B carry
  CAG|GTG (codons 600–602 GAG-CAG-GTG, verified in the Ensembl GRCh38
  CDS, 1,926 nt each). The CAGGT motif also occurs at four other CDS
  offsets (171, 276, 309, 1320), in the same codon phase, so motif
  alone does not explain specificity; the junctions do.
- In hemin-treated K562 cells, a genomic AG precedes 99.7% of 16,650
  codon-601 junctions, versus 13% at control sites in the same mRNA.
  About 1,615 reclassifications would be needed to fall below a
  pre-specified 90% threshold; this is not a borderline signal.
- Direct RNA sequencing, with no reverse transcription, detects 437 of
  about 41,500 reads at codon 601 continuing into a distant gene
  (1.05%), versus 3 of about 575,000 at 20 control sites (0.00052%),
  a rate ratio of about 2,000. About half the junctions lie within
  3 nt of an annotated acceptor (214/437 versus 3.5 expected by
  chance).
- Artifact controls reject reverse-transcription chimeras as the
  general explanation: about 380 mitochondrial junctions would be
  expected under that model, at most 4 are observed; the mate of a
  junction read lies downstream in the partner gene in 979/991 cases.
- Translation is essentially absent: 2 ribosome footprints cross the
  junction versus 20–34 expected. The RNA exists; a protein function
  is open and, on current evidence, unlikely. A splicing by-product
  is the standing reading.
- Magnitude is the open limit: 23–30% of HSP70 mRNA chimeric in
  sorbitol-treated HEK293T cells from one laboratory, versus 0–2.7%
  in other osmotic-stress studies, under 4% in most cell lines, and
  under 0.05% in most solid organs. Blood data (thalassemia,
  sickle-cell disease, erythroid precursors) reach high fractions but
  are confounded by precursor content.

Named public data: SRP644984 and SRP708976 (sorbitol HEK293T/HCT116),
SRP594028 (K562 hemin), SRP585363 (direct RNA, deadenylation-blocked),
SRP600290 (sickle-cell erythroid progenitors), hg38/GENCODE v44.
Our reanalysis so far reproduces the published counts with new
controls and verifies the donor sequence in primary data; it does not
yet reprocess raw RNA-seq, which remains a named next step.

## Competing explanations, with divergent predictions

1. **Donor-dependent trans-splicing.** A synonymous edit that destroys
   the codon-601 donor abolishes or sharply reduces distant-gene
   chimeras without reducing HSP70 itself, in direct RNA and in cDNA,
   under stress and not without stress.
2. **Reverse-transcription or library artifact.** Chimeras fall to
   background in fresh direct RNA, and donor editing does not change
   the cDNA chimera rate.
3. **Genomic rearrangement or read-through.** Junctions concentrate in
   nearby partners or in a rearrangement detectable in the cell line's
   DNA; donor editing does not abolish specific distant partners.
   Nearby partners within 1.5 Mb were already excluded from the main
   counts, which weakens but does not kill this rival for any given
   new cell system.
4. **Leaky donor, no function (the conjecture page's own reading).**
   Chimeras depend on the donor but are not translated and have no
   consequence. A positive result here confirms mechanism and refines
   function to by-product; it does not become a functional discovery.

## Minimum decisive experiment

**The synonymous edit, corrected.** An earlier internal draft proposed
changing codon 602 GTG→GTT (valine→valine) to destroy the donor. That
does not work: the donor GT is the first two bases of codon 602, and
every valine codon is GTx, so GTG→GTT leaves the GT intact. The
synonymous edit that destroys the donor is at codon 601:
**CAG→CAA (glutamine→glutamine)**, which removes the terminal AG of
the exon-side donor consensus (…CAG|GT… → …CAA|GT…). A second
synonymous change, codon 602 GTG→GTT, weakens the +3 donor position
and can be combined with CAG→CAA if a stronger donor knockout is
needed; the two edits must be distinguishable in the design, not
confounded. This correction is recorded here rather than hidden,
because a design that survives its own audit is the deliverable.

Edit both paralogs, HSPA1A and HSPA1B. Their CDSs are 99.79%
identical, differing at only four synonymous positions (CDS offsets
1709, 1859, 1904, 1919), and encode identical protein. The two donor
sites lie about 12.2 kb apart on chr6 (31,817,559 and 31,829,753,
hg38). Simultaneous double-strand breaks at both loci risk deleting
the intervening segment, so base editing or prime editing, which
install point changes without double-strand breaks, is the preferred
route; the CAG→CAA change is a G→A transition on the coding strand.
PAM sites exist within the immediate donor window on both strands
(in silico check on the CDS context); guide/pegRNA design and
off-target analysis across the tandem paralogs and the neighbouring
HSPA1L are required before any bench work. The four synonymous
paralog differences are an asset: direct-RNA reads covering offset
1709 (91 nt upstream of the junction) or 1859 can be assigned to
HSPA1A or HSPA1B, so editing one paralog only is measurable, not
invisible.

System: HEK293T first (the high-magnitude system), K562 with hemin as
the pre-registered fallback. At least 3 independent isogenic clones
per genotype (wild type, donor-edited, and a synonymous control edit
at one of the other CAGGT sites, e.g. offset 1320, to separate
editing/clone effects from donor effects). Verify both loci by
sequencing, copy number across the tandem region, HSP70 protein and
stress induction equal across genotypes. Orthogonal arm without
editing: antisense oligo blocking the codon-601 donor in wild-type
cells, scrambled control.

Conditions: no stress, sorbitol at the published dose, and a lower
dose, two collection times. **Primary readout:** fraction of
HSPA1A/B reads crossing codon 601 into a distant gene in nanopore
direct RNA, normalized by total HSPA reads, edited versus wild type
under stress, genotype blinded during junction calling, analysis
pre-registered. Secondary: same fraction in cDNA RNA-seq with an
independent junction detector, preceding-AG rate among remaining
junctions, recurrent partners, the four control CAGGT sites,
mitochondrial junctions as artifact control, genomic DNA of the
clones for rearrangement, and a synthetic chimera spike-in to measure
pipeline recovery and background.

**Magnitude gate before editing at scale:** reproduce the wild-type
chimera fraction in HEK293T with sorbitol. If wild type is below
0.1% in direct RNA under published conditions, switch once,
pre-registered, to K562 with hemin or adjust dose/time once. If
background persists, the result is "magnitude not replicated", not
eternally inconclusive.

## Decision criteria, fixed in advance

- **Positive (mechanism):** donor-edited clones reduce the
  distant-chimera fraction by at least 80% versus wild type under
  stress in direct RNA, 95% CI of the ratio below 0.5, total HSP70
  and stress induction within 0.8–1.25 of wild type, antisense arm
  in the same direction, synonymous control edit without the effect.
- **Null (no donor dependence):** edited/wild-type ratio between
  0.8 and 1.25 with power to detect a 50% reduction, or direct-RNA
  chimeras at spike-in/control-site background. Either kills the
  codon-601 donor as the cause.
- **Refinement:** donor dependence confirmed without translation in
  targeted ribosome profiling (by-product), or magnitude replicated
  only under extreme conditions (real phenomenon, narrow physiology).
- **Inconclusive:** only one paralog edited without paralog-resolved
  quantification, HSP70 altered by the edit, insufficient HSPA read
  depth, or wild type without signal and the system switch not run.

Power is conditional on magnitude, and that is stated plainly. The
predicted effect is large (≥80% reduction). At a wild-type direct-RNA
fraction of 1%, 20,000 HSPA reads per sample give about 200 wild-type
events versus 40 edited, a comfortable Poisson separation. At 0.1%,
200,000 reads or targeted junction enrichment is required, which is
why minimum depth is a gate, not a detail. Three clones per genotype
and two collections per clone separate clone from genotype. Tight
equivalence is not promised: the operational null rejects a ≥50%
reduction.

## Limitations

- Existence is strong, magnitude and function are open. The 23–30%
  figure is one laboratory, one condition, with a non-time-matched
  control; other osmotic studies give 0–2.7%.
- The two main direct-RNA runs come from deadenylation-blocked cells,
  which may stabilize rare by-products; the wider 40-run survey helps
  but does not fix the fraction.
- High fractions in patient blood may reflect erythroid precursor
  content, not disease; normal precursors reached the patient range
  in two datasets.
- HSPA1A can be spliced internally (exitron), and an annotated
  HSPA1B–SNHG32 read-through transcript contains this donor; nearby
  partners must stay excluded and the read-through quantified
  separately in any new system.
- HEK293T and K562 are aneuploid cancer lines; copy number at the
  tandem HSPA locus must be measured per clone, not assumed diploid.
- A synonymous edit is not automatically neutral: codon usage, mRNA
  structure and splicing enhancers can shift. That is why the design
  carries a synonymous control edit, HSP70 abundance/induction
  equivalence bounds, and the antisense orthogonal arm.
- No raw-data reprocessing has been done by us yet; published counts
  are reproduced and stress-tested, not independently re-derived
  from reads. Reprocessing SRP594028/SRP644984 and an independent
  direct-RNA set with our own junction detector is the next
  computational step.

## Feasibility state, honestly

- **Sample exists — closed.** HEK293T and K562 are common cell lines;
  no biobank, no donor consent. The protected decision is plain
  logistics, and it is satisfied.
- **Readout works — sequence closed, editing design open.** Donor
  sequence verified in both genes; the corrected synonymous edit
  (CAG→CAA) is named; paralog assignment markers are identified.
  Open: guide/pegRNA design that edits both paralogs without
  rearrangement between them, off-targets in HSPA1L and the MHC
  region, and achievable direct-RNA depth per unit cost.
- **Size reachable — conditional, gated.** Power calculation above,
  with wild-type fraction as the variable; the magnitude gate decides
  the system before the larger spend.

Indicative scale: about six months (magnitude gate and guide design;
editing and clone validation; stress, direct RNA and cDNA, antisense;
blinded analysis and open release), within a US$120k envelope with
direct costs itemized in the full design. Human cell-line work, no
pathogen, standard BSL-2 as per institution. Results — positive,
null, refinement or magnitude-not-replicated — are meant to be shared
publicly with junction reads, detector code and the criteria above.

## Method note

Smallest testable claim first, strongest rival with a divergent
prediction, computational reanalysis of what public data can close,
then the smallest bench experiment that decides the rest, with an
adversarial audit pass before any approach. The audit changed this
design in one decisive place: the synonymous edit. GTG→GTT does not
destroy the donor; CAG→CAA does. Recorded above, not hidden.
