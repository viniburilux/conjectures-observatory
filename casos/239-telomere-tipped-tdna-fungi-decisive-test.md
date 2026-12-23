# Conjecture 239 — a decisive test for telomere-tipped T-DNA transfer to fungi

Public scientific summary, 2026-12-23. Conjecture:
https://conjectures.claude.com/genome-gazing/239 — "Some root bacteria may
use T-DNAs tipped with telomere repeats to transform fungi in nature."

This page states the question, the competing explanations, the smallest
staged experiment that separates them, the decision criteria fixed in
advance, and the current feasibility state, including a first computational
reanalysis (Stage 1, partial) executed on 2026-12-23.

## The decisive question

Does a natural carrier of a telomere-tipped T-DNA transfer that DNA to a
fungus under ecologically plausible conditions, in a vir- and
border-dependent way, with the telomere tip conferring persistence — or is
this the already-known laboratory transformation of fungi by
Agrobacterium, plus plant splicing, assembly contamination, and fungal
telomerase adding repeats after an ordinary insert?

That framing matters. Agrobacterium-mediated transformation of fungi
(ATMT) has been a standard laboratory tool since the 1990s, and fungal
transformants have been obtained on wounded plant tissue without added
acetosyringone (Knight et al. 2010). A co-culture that merely yields
transformants therefore decides nothing. The conjecture claims a distinct
class: T-DNAs ending in TTAGGG repeats (3–17 repeats in telomere
orientation at the left border), sometimes carrying short introns of
fungal-typical length (45–74 nucleotides), in strains whose VirA lacks
the phenol-sensing domain found in most plant-targeting plasmids.

What public data already show, from the conjecture page: 33 left borders
with TTAGGG arrays in 30 strains across six genera among 28,950
alphaproteobacterial assemblies (GTDB release 232), and none with the
plant repeat TTTAGGG; arrays confirmed in raw reads for Agrobacterium,
Neorhizobium and Shinella, unconfirmed for Rhizobium, Ensifer and
Mesorhizobium. In fungus-rich dead rapeseed stems (PRJEB39308), one
48-nucleotide T-DNA intron was spliced in 1,869 read pairs and unspliced
in 47–100; introns that short are common in filamentous fungi and rare in
flowering plants. Among genomes carrying T-DNA genes, 47 of 55 fungal
assemblies best match the telomere-tipped class versus 0 of 43 land
plants, although that contrast was not significant in newer genomes. One
mushroom, Butyriboletus roseoflavus (GCA_019364595.1), carries a 17.2 kb
T-DNA-like insert with partly degenerate repeats at both ends, junctions
checked in long reads (SRR39176181). One Fusarium piperis assembly
(GCA_027886205.1) has an insert collinear over 8.4 kb with a telomere-tipped
T-DNA of Agrobacterium larrymoorei SORGH_AS_0974 (GCF_031453325.1) ending
at a fungal telomere. Ant-farmed fungi carry T-DNA genes, in four cases on
34–66 kb linear chromosomes capped by telomeres at both ends, without
T-DNA borders (PRJNA1050796). The page's own limitations stand: TTAGGG
also caps chromosomes in many plants and animals, plant cells can splice
a T-DNA intron, the splicing organism in the stems is unidentified, and
shared genes alone do not prove T-DNA transfer.

## Competing explanations, with divergent predictions

1. **Conjecture true.** A natural telomere-tipped donor transforms a
   fungus without exogenous acetosyringone under root-exudate, dead-stem
   or wounded-tissue conditions; transfer requires vir genes and borders;
   the tip increases persistence without selection and/or is extended by
   fungal telomerase; further clean inserts exist in fungal genomes.
2. **Plants only (simplest rival).** The class targets plants — TTAGGG is
   also an ancestral plant telomere repeat — or another eukaryote, and
   the rapeseed splicing was plant or inherited copies. Prediction: no
   fungal transfer above background without acetosyringone, generic ATMT
   with it, no tip advantage, no new clean fungal inserts.
3. **Assembly contamination.** Fungal "inserts" are mis-binned bacterial
   contigs. Prediction: insert coverage, GC and tetranucleotide
   composition are outliers against the fungal nucleus, junctions lack
   long reads spanning into unique fungal DNA, bacterial housekeeping
   genes sit on the contig.
4. **Fungal telomerase after an ordinary insert.** Transfer happened, but
   the fungus added the repeats. Prediction: a tip-less control insert
   gains TTAGGG ends and persists at the same rate as the telomere-tipped
   design.
5. **Reverse direction or shared ancestry.** Shared genes moved from
   fungus to bacterium, or are old copies. Prediction: expanded
   phylogenies do not nest fungal copies inside the bacterial
   telomere-tipped class, and no live transfer is detectable.
6. **Transient chromosome (refinement).** A T-DNA with repeats at both
   ends replicates without integrating and is lost without resupply, as
   telomere-ended linear plasmids do in Candida albicans and Fusarium
   oxysporum. Prediction: early transformants lose the insert at a
   measurable rate without selection, with a detectable linear element
   and no chromosomal junction.

## Staged decisive test, computation first

**Stage 1, computation, pre-registered (3–6 weeks).** (a) Audit the donor
catalog: reconfirm all 33 arrays in the assemblies named on the conjecture
page against raw reads, score vir integrity, VirA phenol domain, predicted
introns and opine genes, and rank donors by availability from public
culture collections. Agrobacterium arsenijevicii NCPPB 4602, a type strain
in a public collection (GCF_000949895.1), is the shortest path; note that
the sequenced A. larrymoorei strain SORGH_AS_0974 is not the type strain,
whose plasmid content must be verified before ordering. (b) Scan public
long-read fungal genomes, outside the discovery set where possible, for
clean inserts. A candidate must pass all of: at least two telomere-class
genes collinear, or an opine/acs gene sharing intron position; TTAGGG at
both flanks within 200 bp or an insert at a chromosome end; at least five
raw long reads spanning each junction into unique fungal DNA; insert
coverage 0.5–2x the nuclear median; composition inside the host genome
distribution; no bacterial housekeeping gene or 16S on the contig.
Controls: plant genomes through the same pipeline, shuffled proteins, and
simulated bacterial contamination of fungal assemblies to measure the
false-clean rate. (c) Reanalyze the rapeseed and flax RNA-seq for spliced
versus unspliced counts with taxonomic markers, declared in advance as
supporting evidence only, since public RNA cannot identify the splicing
cell. (d) Design the selectable marker in silico: a resistance/reporter
gene interrupted by a short fungal intron, so the bacterium cannot
express it and only eukaryotic splicing counts.

**Stage 2, bench pilot (months 1–4).** Primary recipients are BSL-1,
transformable, TTAGGG-telomere fungi: Trichoderma atroviride or
T. reesei and Aspergillus nidulans. An ecologically matched recipient
such as Leptosphaeria maculans or Fusarium oxysporum is secondary and
only where a partner already holds plant-pathogen containment and
permits. Arms, three biological replicates, blinded counting, viable
propagules counted: natural donor with the intron marker inserted into
its T-DNA without touching borders or tip, under ecological conditions
without acetosyringone; the same with acetosyringone; isogenic
delta-virD2 or delta-virB donor; tip-scrambled donor of identical length
and GC; a classic Ti donor with a classic marked T-DNA as ATMT positive
control; fungus alone, bacterium alone, purified donor DNA, and killed
donor. Because the natural VirA lacks the phenol-sensing domain,
acetosyringone may not induce this donor at all, so vir expression is
measured in every condition (root exudates, dead stem, fungal
co-culture, acidic pH). If vir never induces, a separate mechanistic arm
with heterologously induced vir tests transfer competence and tip
function, declared in advance not to count as natural transfer.

**Stage 3, molecular confirmation and persistence (months 4–7).**
Single-spore purification, bacterial elimination verified by 16S PCR and
plating, then junction PCR and Sanger, copy-number ddPCR, RT-PCR across
the spliced intron, and long-read whole-genome sequencing of at least 12
independent transformants per positive arm: integrated versus autonomous
linear element, repeat-array length against the donor's 3–17 repeats,
left- versus right-border truncation. Serial passage without selection
for at least five rounds measures loss rate, tip versus scrambled
control. A final unmarked arm co-cultures the wild-type donor and screens
purified clones for native T-DNA genes, the arm that speaks to nature
rather than to a marked construct.

## Stage 1 reanalysis, executed 2026-12-23 (partial)

Pre-registered definitions, code and results were produced before any bench
work. What ran, and what it gave:

- **Donor catalog confirmed at assembly level.** All 32 assemblies listed on
  the conjecture page were re-audited with the page's own method (border core
  CAGGATATAT with at most one mismatch, array of at least three repeats within
  160 nucleotides, both strands). Result: 42 border-plus-array loci, at least
  one in every assembly, repeat counts 3-17 as reported. The 32 assemblies are
  30 unique strains (two duplicates). Negative controls were all zero: plant
  repeat TTTAGGG/CCTAAA arrays, reversed arrays, and 20 shuffled-genome
  replicates of the primary donor. One listed accession, GCF_040719245.2, is
  absent from NCBI's current lists (as the page notes); its GenBank counterpart
  GCA_040719245.2, the complete genome of the type strain Agrobacterium
  arsenijevicii NCPPB 4602, was used instead.
- **Primary donor locus confirmed in raw reads.** In a partial prefix of the
  NCPPB 4602 Illumina run SRR29474887 (258,737 reads), 23 reads contained exact
  31-mers spanning the border-array junction and 57 contained locus-flank
  k-mers, against 23 for a random control locus of the same length and 0 for
  shuffled k-mers. The telomere array in this donor is not an assembly
  artifact. A new structural detail: the locus sits on plasmid CP166109.1
  (134 kb), which annotates only part of a vir system, while the complete vir
  system sits on the Ti plasmid CP166107.1 — transfer of this T-DNA, if it
  occurs, likely depends on vir functions in trans, and a delta-vir control
  must target both replicons.
- **Reported fungal inserts survive assembly-level audit, with one caveat.**
  Butyriboletus roseoflavus contig JAHRGV010000001.1 has GC 49.0% against
  49.02% genome-wide, a 16-repeat TTAGGG telomere at the contig end and five
  short 3-repeat arrays clustered in the preceding ~20 kb, consistent with the
  reported insert; no bacterial housekeeping genes. Fusarium piperis contig
  RZGM01000183.1 ends in a 4-repeat TTAGGG array 3 bp from the contig end,
  with a fungal-GC central segment flanked by AT-rich subtelomeric sequence;
  that assembly carries no annotation, so gene-level audit was not possible
  there. Coverage and junction checks in long reads, and the broad scan of
  fungal genomes, did not run: the scan requires the set of 226 T-DNA proteins
  used on the conjecture page, which the page does not enumerate, and no
  silent proxy was substituted.
- **Rapeseed RNA: metadata confirmed, recount blocked.** PRJEB39308 holds 80
  runs in ENA and the eight cited runs exist; an exact spliced/unspliced
  recount needs the 48-nucleotide intron sequence, which the page does not
  enumerate. By design this evidence supports and never decides the organism.
- **Selectable marker closed in silico.** A real hph coding sequence
  (K01193.1, 341 aa) interrupted after codon 100 by a synthetic 48-nucleotide
  fungal intron (GT-AG ends, branchpoint, in-frame stops): after splicing the
  sequence is identical to the original; without splicing translation stops
  at codon 103, so the bacterium cannot express a functional marker. Four
  primers (intron flanks, splice junction, intron-internal) have zero exact
  matches on both strands of the primary donor and of the Trichoderma
  atroviride and Aspergillus nidulans reference genomes.

Against the pre-registered Stage 1 gate: an obtainable confirmed donor, yes;
marker design closed, yes; a new clean insert or both reported inserts
surviving with read-level checks, not yet evaluated. The bench stage is
therefore not yet unlocked by the stated criterion, and the next computational
steps are the long-read junction checks and a broad fungal scan with a
reconstructed, pre-registered T-DNA protein set.

## Primary readout and decision criteria, fixed in advance

Primary readout: stable, molecularly confirmed transformants per 10^7
viable propagules, natural ecological arm versus delta-vir background,
and persistence without selection, tip versus scrambled. Counts are
Poisson or negative-binomial with replicate as a random effect. The
classic ATMT control calibrates scale first, under a pre-registered rule:
propagules are scaled until the positive control yields at least 30
events or a ceiling of 3x10^7 propagules per arm. Zero events at that
ceiling gives a 95% upper bound near 1x10^-7 per propagule — an
operational null stated as a frequency bound, not as "never happens."
Detecting 50% versus 10% loss over five passages needs about 20
independent clones per arm; if frequency yields fewer, persistence is
descriptive and frequency alone is primary.

- **Strong support:** ecological arm at least 10x the delta-vir
  background with the 95% CI of the ratio excluding 1, at least three
  independent transformants with sequenced junctions and confirmed fungal
  splicing, and a tip advantage in persistence or repeat extension over
  the scrambled control.
- **Mechanistic refinement:** transfer only with acetosyringone or
  heterologous vir and no tip advantage (generic ATMT, no demonstrated
  function for the class), or transfer with rapid loss and a linear
  element (transient chromosome, largely invisible in genomes).
- **Null:** natural arms at delta-vir background in both recipients with
  the classic control working and vir induction confirmed somewhere,
  plus no new clean insert in the Stage 1 scan. This kills competence of
  the tested donor and frequent natural occurrence, not all 30 carriers,
  and is reported as such.
- **Inconclusive:** vir never induced and the heterologous arm not run,
  donor not obtainable, high selection background, or transformants not
  clonally purified or carrying residual bacteria. Reported as
  inconclusive, not spun.

## Feasibility state, honestly

- **Sample exists — partly open.** NCPPB 4602 is a sequenced type strain
  in a public collection; other carriers are ranked in Stage 1. Import
  of a plant-pathogenic bacterium and work with an engineered donor sit
  under local quarantine and GMO rules (in Brazil, MAPA plant quarantine
  and CTNBio/CIBio approval), and that timeline is the main schedule risk
  for a Brazilian bench. Recipients are common collection fungi.
- **Readout works — designed, partner-dependent.** The intron-interrupted
  marker separates fungal expression from bacterial contamination by
  construction; junction long reads and splicing are established ATMT
  readouts. Open items for a collaborating laboratory: marker insertion
  site in the natural T-DNA, recipient selection background, and above
  all whether and how the natural donor's vir system is induced.
- **Size reachable — closed conditionally.** The Poisson calculation and
  calibration rule above are fixed; tight equivalence is not promised.

Budget within the program ruler: US$100k direct (personnel 32k; strains,
import and permits 6k; constructs 10k; co-culture and selection 12k;
long-read sequencing of transformants 18k; ddPCR/RT-PCR 6k; computation
and open data/code 6k; biosafety and management 3k; open dissemination
2k; explicit contingency 5k) plus up to US$20k indirect. Timeline:
computation weeks 0–6, strains and constructs months 0–2, pilot months
2–4, confirmation and persistence months 4–7, public sharing of interim
results by month 6, second recipient or unmarked validation months 7–9
triggered by a positive or refinement result. No human or animal work, no
environmental release; plant-pathogen recipients only under a partner's
existing containment and permits, never on the critical path. Results,
positive, null or inconclusive, are meant to be shared publicly with the
pre-registered criteria, scan code, per-arm frequencies including zeros,
junction sequences and transformant genomes.

## Method note

Smallest testable claim first, strongest rival with a divergent
prediction, computational reanalysis of what public data can close, then
the smallest bench experiment that decides the rest. For this conjecture
the audit step changed the design in one essential place: because fungal
ATMT is already known, the decisive comparison is not transfer versus no
transfer, but natural-donor transfer without exogenous inducer, and tip
versus scrambled tip, against a delta-vir background.
