# Conjecture 188: discriminating a pairing code from duplication and composition

2026-12-22. Independent reanalysis of "Peptide repeats in a Bifidobacterium
protein family may pair by a one-to-one code, like DNA bases"
(https://conjectures.claude.com/genome-gazing/188), using the published
numbers, the public UniProt sequence A0A087DMX0, and seeded simulations.
Code: discriminacao_188.py in this folder.

## Question
Three models can produce facing repeat types that match:
1. a specific one-to-one pairing code, order irregular, partner fixed;
2. growth by duplication of a few already-matching founder pairs, in tandem,
   in mirrored blocks, or dispersed;
3. compositional structure: repeat length plus one common type per hairpin.

Match count alone cannot separate model 1 from model 2. Order can.

## Results
- Permutation / iid composition: mean 8.57 of 23 matches, exact
  P(23/23) = 1.2e-9. A synthetic negative control with no code by
  construction behaves identically, and shuffling the protein sequence
  while preserving composition does not fabricate the repeat motifs.
- Stricter published permutation, near-identical types merged: mean 17.9,
  P(23/23) = 0.3%. Length and composition explain most matches; a small
  residual remains.
- Adjacent tandem duplication from three distinct matched founders, no
  mutation: 23/23 always, but the type order is clustered, runs = 3.0,
  P(runs >= 10) = 0. With 5% type mutation per copy: mean 20.4 matches,
  P(23/23) = 0.26, mean runs 4.0.
- Dispersed duplication from three matched founders mimics code-like order:
  mean runs 13.0, joint probability of matches and type counts 0.31
  without mutation.
- Mirrored block duplication: 23/23, mean runs 20.8, but only 5.4 distinct
  adjacent type pairs (bigrams), against 8.1 for a code with random order
  and mean runs 15.4.
- B. jacchi, 19 of 20 pairs: p = 9.1e-8 against a per-pair match rate of
  0.37, but p = 0.18 against 0.85, the rival duplication range. Related
  species with types defined in the family: not an independent holdout.
- Outside Bifidobacterium, the page's own numbers reject generality:
  always choosing the commonest type scores 349 against the code's 345 in
  other families, and only 1 of 50 repeat-type changes between close
  homologs was mirrored on the other arm.

## Interpretation
The sequence signal in Bifidobacterium is real against permutation and
unresolved against dispersed or block duplication and against type
circularity: types and register were chosen in exploratory analysis, not
derived blind. Adjacent tandem duplication is strained by the irregular
order described on the page, but the observed order sequence itself has
not yet been rederived blind from the public assemblies
(GCF_000741785.1, GCF_010667685.1, GCF_009078285.1, GCA_059728725.1,
GCA_033127725.1), which is the decisive cheap test: define types from one
arm of B. stellenboschense only, extract runs and bigrams, and predict
partners in the other species. Physical pairing remains untested; matched
versus order-permuted synthetic peptides are the decisive experiment if
the blind sequence test survives.

## Method note
This investigation was run with a 60-question conditional protocol covering
the claim, existing data, computational resolution, decisive experiment,
evidence provenance, and residual asset. The questions that changed the
decision were the ones forcing named rival models, divergent predictions,
negative results, and blind validation. Duplicated and inapplicable
questions are being merged or made conditional in the protocol.
