# Conjecture 324 — does Tetraneura cassette RNA enter grass root cells?

Public scientific summary, 2026-12-23. Conjecture:
https://conjectures.claude.com/genome-gazing/324 — "Tetraneura aphids
carry chromosomal cassettes whose RNA may enter the root cells of
foxtail millet."

This page states the question, the competing explanations, the staged
test that separates them, the decision criteria fixed in advance, and
the current feasibility state. It is a design summary with one partial
computational run reported honestly below, not a result. No bench
work is claimed here, and the partial Stage 0 run does not yet
validate its own screening method.

## The decisive question

When Tetraneura root aphids feed on a grass root under controlled
conditions, does cassette RNA appear **inside living root cells**, or
only on and around the root surface?

Organism and host, stated once to avoid substitution errors: the
aphids are Tetraneura root aphids; the reference assembly is
*T. akinire* under the name *T. nigriabdominalis*; the primary host
is foxtail millet, *Setaria italica* (painço), not pearl millet,
*Pennisetum glaucum* (the "milheto" of Brazilian agriculture).
Maize and rice are acceptable substitute hosts.

That intracellular step is the missing link. Presence in or on roots
is already strong in public data. In the richest foxtail millet
(*Setaria italica*) root library, 4.8 Gb of a 6.6-Gb library gave
45,392 cassette read pairs and none from other sampled regions of the
aphid genome; one whole-aphid library showed the reverse pattern
(566 cassette against 123,979 other-region read pairs), which argues
against contamination by aphid bodies. In two millet experiments
chosen because they contained cassette RNA, 6 of 15 root libraries
were positive against 0 of 133 other-tissue controls. In an
unselected public index, cassettes occurred alone in 5 of 1,511
grass-root RNA studies, against 0 of 2,642 dicot-root and 0 of 8,527
soil studies. Some cassette reads end in untemplated poly(A) tails,
with the AATAAA signal at aphid-like frequency, indicating RNA rather
than contaminating DNA. Cassette RNA also occurs in some maize and
rice roots, and the millet, rice, sorghum and maize reference genomes
contain no close cassette matches. Twelve Nanopore reads span a
cassette and aphid DNA on both sides, supporting a chromosomal
location in Tetraneura (assembly GCA_021307375.1, *T. akinire*, as
*T. nigriabdominalis*).

What none of this shows is entry into a cell. Roots in the public
data may have been unwashed, and cassettes also occur almost alone in
virus fractions of some bat and bird feces. Function, translation and
benefit to the aphid are later questions and are not part of the
smallest claim.

## Competing explanations, with divergent predictions

1. **Conjecture true.** Live feeding aphids deliver cassette RNA into
   root cells. Prediction: cassette RNA inside washed root
   protoplasts after external RNase treatment, and intracellular
   FISH signal in optical sections, both far above every surface
   control below.
2. **Surface deposit (simplest rival).** RNA arrives in excreta,
   honeydew, stylet sheaths or shed material and stays outside
   cells. Prediction: signal abolished or reduced to the dead-aphid
   level by washing plus external RNase, FISH signal only on the
   root surface and in intercellular spaces, nothing protected
   inside protoplasts.
3. **Aphid-body contamination.** Fragments of aphid tissue ride along
   with the root. Prediction: non-cassette aphid RNA rises together
   with cassette RNA, at whole-aphid ratios. The public data already
   argue against this in roots, but the bench test must keep the
   cassette-to-other-aphid ratio as a built-in control.
4. **Free virus-like element.** A densovirus-like particle, not the
   aphid directly, carries cassette DNA/RNA to the root; cassette
   borders sit beside densovirus capsid and replication genes in the
   aphid genome, and a virus-like hairpin is sometimes joined to
   cassettes. Prediction: cassette signal can appear without live
   feeding, for example across a mesh that blocks aphids but passes
   particles and excreta, and cassette DNA accompanies the RNA.
   If that particle enters cells, cell entry is confirmed and the
   delivery route is refined, not refuted.
5. **Plant-encoded cassette-like loci.** A specific grass cultivar
   carries cassette-like sequence the reference genome lacks.
   Prediction: signal in aphid-free plants of that cultivar, and
   cassette sequence in that cultivar's own DNA. Searches of 12
   *Setaria* genomes and of the Xiaomi/Jingu21 line argue against
   this for millet, but each bench cultivar must be checked.
6. **Library artifact.** Index hopping or cross-sample contamination
   manufactures the pattern. Prediction: the pattern does not
   replicate out of sample under an independent pipeline, and
   reversed-k-mer controls are not clean.

## Stage 0 — computation first, out of sample

Before any bench work, replicate the cassette-versus-rest-of-genome
contrast outside the discovery data, with thresholds registered
before looking:

- **Exclusion list:** every accession named on the conjecture page
  (millet DRP020463, SRP327275, SRP263368, DRR1164434, DRR1164430;
  rice SRP493295; maize SRP227668; proso millet SRP482566, SRP526503;
  turfgrass and maize DNA SRP684233, SRP405339; and the rest) is
  discovery data and cannot count as replication.
- **Replication universe:** grass-root RNA-seq not in that list,
  prioritising (i) libraries deposited after the pre-registration
  date, which are prospective by construction, (ii) held-out grasses
  (sorghum, wheat, barley, sugarcane, *Brachypodium*) and field roots
  from regions where Tetraneura occurs, and (iii) single-cell and
  single-nucleus root atlases, where cassette UMIs inside plant
  barcodes, above ambient-RNA and doublet background, would be
  direct computational evidence of intracellular presence.
- **Independent method:** alignment-based quantification against the
  Tetraneura assembly and the host genome, not only the 24-mer
  screen used in discovery, with reversed-k-mer and non-cassette
  aphid regions as controls in every library.
- **Positive library, fixed in advance:** at least 20 cassette read
  pairs over at least 10 cassette loci in the sampled depth,
  cassette-to-other-aphid ratio above 10, reversed control near
  zero, and, where depth allows, untemplated poly(A) tails as RNA
  evidence.
- **Honest power note:** the unselected rate is low (5 of 1,511
  grass-root studies), so bulk replication needs index-scale
  screening, not a handful of libraries. A null at small scale is
  uninformative and will be reported as such; the informative
  computational results are a replicated ratio pattern in new
  positives, or cassette UMIs inside plant cells in single-cell
  data. Small-RNA 24-nt peaks and CHG/CHH methylation over cassettes
  are secondary signs of plant processing, not primary readouts.

### Stage 0 executed, partial: method not yet validated

A first partial run of the screen has been executed, and its honest
reading is that the method, as run, is not yet validated. No
replication is claimed, and no conclusion about presence or absence
of cassette RNA follows from these numbers.

- **Site count discrepancy, unresolved:** we counted 496 cassette
  sites against 494 on the conjecture page. Which count is right,
  and why they differ, is still to be settled before any screen
  result is interpretable.
- **Setaria root control libraries, counts per 2 million sampled
  read pairs:** ERR5518524 gave cassette 19, control 18, reversed
  control 7. ERR5518542 gave cassette 6, control 10, reversed
  control 2. In both, the cassette count sits at the level of the
  control and reversed-control counts, that is, at the background
  of the screen as run, not above it.
- **Held-out library:** ERR10129742 gave 0 cassette read pairs in
  1,197,023 sampled read pairs. At the low unselected prevalence
  noted above, a single negative library is uninformative on its
  own, and with an unvalidated screen it decides nothing.
- **Positive control still missing:** DRR1164434, a discovery
  library with known cassette signal, still has to be obtained and
  run through the same screen to calibrate sensitivity and
  specificity. Until the screen recovers the known positive while
  keeping controls and reversed controls at background, its counts
  in new libraries cannot support a presence claim, an absence
  claim, or a replication claim.

Next computational gate, in order: obtain and run DRR1164434 as the
positive control, resolve the 496 versus 494 site count, recalibrate
thresholds against control and reversed-control background, and only
then screen at index scale or in single-cell data as designed above.

Stage 0 also selects the bench targets: the two or three cassette
loci most abundant in root reads, with probe and primer sequences
unique against the host genomes and against non-cassette aphid
sequence, avoiding border-only designs, since the shared 60-nt
border is also the virus-associated element.

## Stage 1 — minimum decisive bench experiment

Controlled root feeding: Tetraneura root aphids on grass roots in a
contained system (agar plate, sand or hydroponics) that allows the
root to be washed clean and sectioned. Host is foxtail millet
(*Setaria italica*) where available; maize or rice, both already
cassette-positive in public data, are acceptable substitutes and may
be the practical host where *Setaria* seed or Tetraneura colonies are
limiting. Note that "milheto" in Brazil usually means pearl millet
(*Pennisetum glaucum*), a different species; it is an extension host,
not the primary one.

Arms, randomised and blinded at readout:

1. live aphids feeding on roots;
2. no aphids;
3. dead aphids adhered to roots for the same duration (surface and
   body-contamination control);
4. aphid homogenate or extracted aphid RNA applied to roots
   (surface-deposit control with known input);
5. live aphids separated by mesh (excreta and particles pass,
   feeding does not);
6. live aphids, roots treated with external RNase before harvest
   (protection test).

Primary readout: cassette RNA copies per plant reference transcript
in washed root protoplasts after external RNase and DNase treatment,
by RT-ddPCR or RT-qPCR, with minus-RT controls, spike-in recovery,
and the cassette-to-other-aphid ratio measured in the same extract.
Confirmatory readout: RNA FISH (smFISH or HCR) on root sections with
confocal z-stacks, blinded scoring of intracellular puncta per cell,
sense-probe and RNase-pretreated-section controls, cell-wall or
membrane counterstain, and aphid tissue as positive control. The
plant, not the cell, is the statistical unit.

## Decision criteria, fixed in advance

- **Strong support for cell entry:** protoplast cassette signal in
  the live-feeding arm at least 10x the highest surface control
  (dead aphid, homogenate, mesh), with the 95% CI of the ratio
  excluding 2, minus-RT at background, cassette-to-other-aphid ratio
  above 10, and intracellular FISH puncta in the same direction in
  blinded scoring. Two cassette loci must agree.
- **Null:** live-feeding signal statistically indistinguishable from
  surface controls, with the upper 95% CI of the live-to-control
  ratio below 2 **and** demonstrated assay sensitivity (spike-in
  recovered at or below the live-arm level). Either condition alone
  is not a null. This kills cell entry as stated and leaves surface
  deposit as the explanation of the public data.
- **Refinement:** mesh-separated aphids produce intracellular signal
  (particle or excreta route, rival 4); or entry confirmed but
  cassette DNA, not only RNA, inside cells (delivery of DNA
  alongside RNA); or entry in one host only (host-restricted claim).
- **Inconclusive:** colony fails to feed, cassette targets absent
  from the local aphid population, probe cross-reacts with host,
  protoplast yield or spike recovery inadequate, or FISH background
  too high to score blind. Reported as inconclusive, not spun.

Power: the predicted separation is large (protected intracellular
signal against surface background). Assuming log10-scale SD 0.5
between plants, 8 plants per arm detect a 10x ratio with power above
0.9; a blinded variance check after the first batch can raise this to
12 per arm. FISH uses at least 6 plants per arm and about 100 cells
per plant, analysed hierarchically.

## Feasibility state, honestly

- **Computational screen — executed partially, not validated.** The
  partial Stage 0 run reported above put cassette counts at control
  and reversed-control background in two *Setaria* root control
  libraries (ERR5518524: 19/18/7 per 2 million sampled pairs;
  ERR5518542: 6/10/2), found 0 cassette pairs in 1,197,023 sampled
  pairs in held-out ERR10129742, and left a 496 versus 494 cassette
  site discrepancy unresolved. The positive control DRR1164434
  still has to be obtained and run. Until then the screen supports
  no presence, absence or replication conclusion, and bench target
  selection from root-read abundance remains provisional.
- **Sample exists — open, partner-dependent.** The organism is the
  bottleneck, not sequencing. *T. nigriabdominalis* is recorded in
  Brazil (including Paraná, São Paulo, Santa Catarina and Minas
  Gerais trap records) and has been reared in the laboratory on rice,
  maize, sorghum and *Eleusine* roots, and root aphids generally can
  be kept on grass roots in agar systems. But no standing Tetraneura
  colony, and no confirmation that a local population carries the
  same cassettes, is in hand. Species identity and cassette presence
  in the actual colony (PCR and sequencing of target loci) are the
  first gate, because the reference assembly is *T. akinire* under
  the name *T. nigriabdominalis* and taxonomy in this genus is not
  trivial. Live aphids should be sourced locally or under quarantine
  permit, never informally imported.
- **Readout works — design closed, validation partner-dependent.**
  Target loci, uniqueness checks and probe design are computational
  and can be finished before approaching a laboratory, once the
  Stage 0 screen is validated against its positive control. FISH in root
  tissue, protoplast isolation from grass roots, and ddPCR are
  standard capacities, but each needs validation in the actual host:
  probe specificity against host transcriptome, RNase-protection
  recovery, and FISH background in root sections.
- **Size reachable — closed conditionally.** The calculation above
  holds if between-plant variance is near the assumption; the
  blinded variance check is part of the design.

Contained greenhouse or growth-chamber work only, no field release,
waste autoclaved; Tetraneura is a plant pest and the virus-like
element is uncharacterised, so the collaborating institution's plant
containment rules govern. No human or animal pathogen concern.
Results, positive, null or inconclusive, are meant to be shared
publicly with counts, images, code and the pre-registered criteria.

## Method note

This design came out of a systematic reading of the conjectures
catalog: smallest testable claim first, strongest rival with a
divergent prediction, computational replication out of sample before
bench work, then the smallest experiment that decides the rest. The
partial Stage 0 run is reported above with its controls because a
screen that has not yet recovered its own positive control is a
method problem to fix, not evidence for either side. The
two corrections that shaped it: presence in roots is not entry into
cells, so the primary readout is protection inside washed
protoplasts plus intracellular imaging, not another bulk RNA-seq;
and the low unselected prevalence means computational replication
must be index-scale or single-cell, because a few negative libraries
would decide nothing.
