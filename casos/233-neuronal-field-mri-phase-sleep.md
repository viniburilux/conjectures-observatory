# Conjecture 233 — does the neuronal magnetic field shift MRI phase in sleep?

Public scientific summary, updated 2026-12-23. Conjecture:
https://conjectures.claude.com/genome-gazing/233 — "Magnetic fields from
neuronal currents may directly shift MRI phase during human sleep slow
waves."

This page states the question, the evidence as published on the conjecture
page, an independent exploratory alignment check, the competing
explanations, and the measurement design that separates them. It is a
design summary, not a confirmation. The honest headline is: the effect is
interesting, model-dependent, and not yet separable from movement and flow
in the existing data. What can be sold to a collaborating laboratory is a
well-posed measurement problem, not a slope to defend.

## The decisive question

During human non-REM sleep, does MRI phase contain a component that (a)
tracks the magnetic field predicted from slow-wave EEG at zero delay,
(b) grows in proportion to echo time (TE), and (c) keeps its sign when the
phase-encoding direction is reversed — as a neuronal magnetic field must —
or is the apparent shift produced by movement, blood/CSF flow, breathing,
cardiac artefacts, or pulse-to-volume misalignment, which predict
different TE and encoding behaviour?

TE scaling plus encoding reversal is the discriminating core. A magnetic
field accumulates phase in proportion to TE. Flow, tissue velocity,
conductivity and permittivity effects generally do not grow with TE in
the same way, and reversing phase encoding flips the contribution of
sideways flow while leaving a true field shift's sign unchanged. A
component that fails either test is not the conjectured field, whatever
its correlation with EEG.

## Evidence so far, with its limits attached

From the conjecture page (read 2026-12-23; numbers below are the page's
current version, which supersedes earlier summaries):

- OpenNeuro ds005127: simultaneous 61-channel EEG and 3 T MRI, phase
  reconstructed from raw coil data, gradient-echo EPI, TE 36 ms, 52 hours
  of N2/N3 sleep in 15 sleepers (10 original, 5 additional analysed
  unchanged).
- Regressing phase on the EEG-predicted field: slope 0.65 ± 0.11 (SE) for
  a fixed frontal source model and 1.37 ± 0.11 for a detailed
  network-based source model, across all 15 sleepers. A slope of 1 would
  require exact source and head modelling, so the two values bracket
  model uncertainty rather than measure a constant of nature.
- Image brightness (magnitude) control: −0.03 ± 0.04 in the 10 original
  sleepers, as expected for a weak field. With EEG swapped in from the
  same point of another cardiac and respiratory cycle, a reanalysis slope
  fell from 0.59 (95% interval 0.43–0.76) to 0.01 ± 0.02.
- Peak shift about 0.01°, roughly 20 pT, with no measurable delay
  (11 ± 12 ms, frontal model) — the right order of magnitude for slow-wave
  physiology, and far below single-voxel detection limits, which is why
  hours of averaging are needed.
- Recognised limitations on the page itself: both source models were
  chosen for their fit, so slopes are probably too high; the frontal model
  failed six controls, including one in which smooth white-matter currents
  explained most of its held-out slope (leaving 0.10 ± 0.11); flow could at
  worst explain most or all of the shift, and moving tissue or permittivity
  half or more; everything comes from one scanner, one sequence, one fixed
  TE, with no independent-site replication. A second, unexplained spatial
  pattern, about half as strong and a quarter-cycle out of step with the
  EEG, is also present and could be movement, flow or breathing.

## Independent exploratory check: alignment is a first-order problem

An exploratory reanalysis of ds005127 (v2.0.3) run for this observatory
found a problem that precedes interpretation:

- In one run from each of the 16 participants, the count of scanner
  pulses (R128 markers) in the EEG never matched the count of MRI volumes:
  12 runs had one extra pulse, 4 were missing pulses. Pairing EEG to
  volumes by record order alone can therefore place the measurement at the
  wrong instant. Any replication must reconstruct alignment from the
  pulses themselves and freeze, in advance, the rule for including volumes
  with missing or extra pulses (including the buffer-overflow gaps the
  conjecture page's appendix describes).
- In two runs analysed slice-by-slice (50 slices, 60 ms apart, interleaved
  order), correlating cleaned phase with frontal EEG (0.3–2.5 Hz, no
  source model, no physiological confound removal) gave median |r| by lag:
  run A (median 48 N2/N3 volumes) −3 s 0.098, −0.5 s 0.126, 0 s 0.104,
  +0.5 s 0.135, +3 s 0.098; run B (median 65 volumes) −3 s 0.092,
  −0.5 s 0.110, 0 s 0.122, +0.5 s 0.118, +3 s 0.114. A zero-lag peak did
  not repeat consistently: run A peaked at +0.5 s, run B at 0 s by a small
  margin.
- Two external sleep EEG–fMRI datasets checked for an external phase
  replication (ds003768, ds003574; 207 EEG acquisitions) provided
  magnitude without the phase this conjecture needs. No external
  phase/complex replication dataset was identified in those two.

This check neither confirms nor refutes a neuronal origin: it used raw
frontal EEG instead of a source-model field prediction and did not remove
movement, respiratory or cardiac confounds. What it does is weaken the
simple version of the claim ("phase correlates with EEG at zero lag, just
replicate it") and strengthen the design below: alignment reconstruction,
a frozen spatial pattern, and physiological controls are prerequisites,
not refinements.

## Competing explanations, with divergent predictions

1. **Neuronal magnetic field (conjecture).** Phase component at zero delay
   relative to the slow wave, spatial pattern matching the frozen source
   model, amplitude proportional to TE, sign preserved under reversed
   phase encoding, magnitude near zero, abolished by swapped-EEG control.
2. **Head/brain movement locked to slow waves.** Phase changes scale with
   the static field's spatial gradient and with measured displacement;
   broader motion corrections remove a large fraction; TE scaling is not
   proportional in the same way, and the spatial pattern follows field
   inhomogeneity rather than the predicted current field. The frontal
   model already shows some of this signature.
3. **Blood/CSF flow.** Delayed by seconds for the haemodynamic/CSF wave
   that follows slow waves; neighbouring-voxel and white-matter tests
   attribute part of the shift to flow; sideways-flow contributions flip
   sign under reversed phase encoding.
4. **Breathing / B0 fluctuation.** Tracks respiratory belt and depth,
   including the deeper breaths that follow K-complexes; field-monitoring
   or belt regression removes it; spatial pattern is smooth and
   slice-wide.
5. **Cardiac / ballistocardiogram artefact.** Locked to heartbeat phase;
   persists under the swapped-EEG control if identical every beat (it did
   not), but beat-to-beat varying artefacts are not excluded by that
   control.
6. **Conductivity/permittivity changes.** Phase effects that do not grow
   with TE as a field does; permittivity fitted as well as currents in one
   published test.
7. **Alignment artefact.** Apparent lag structure shifts or vanishes when
   pulse-to-volume pairing is reconstructed instead of assumed by order;
   slice-timing correction erases the effect (as the conjecture page
   notes), which is itself diagnostic of a genuinely fast signal — or of
   a timing-sensitive artefact.
8. **Source-model selection.** Slopes shrink toward the held-out values
   when the spatial pattern is frozen before seeing the new data; other
   fixed sources that match scalp EEG equally well gave slopes from
   −0.17 to 0.32 in the original analysis.

## Minimum decisive measurement design

**Phase 0 — computational gate, before any scanner time.** Reconstruct
R128 pulse alignment for every usable ds005127 run; publish the
inclusion rule for missing/extra pulses and buffer gaps; freeze the
spatial pattern (detailed model as primary, since the frontal model fails
controls; frontal as secondary), the sign convention, the confound set
(motion, respiration, cardiac phase, magnitude as covariate) and the
analysis code, with held-out splitting by sleeper. Deliverable is a
pre-registered analysis that a new dataset can be fed into unchanged.
If alignment cannot be reconstructed unambiguously for a run, that run
is excluded by rule, not by judgement.

**Phase 1 — phantom calibration.** A known current in a phantom, scanned
with the exact sequence planned for sleep: verifies sign, timing
(pulse-to-slice), TE proportionality and encoding-reversal behaviour of
the measurement chain itself, at field strengths bracketing ~20 pT.
A design that cannot recover a known field cannot interpret an unknown
one.

**Phase 2 — independent acquisition.** New site and scanner, simultaneous
EEG–MRI during sleep, complex (phase + magnitude) data saved at several
echo times with phase-encoding direction alternated across runs, plus
ECG/pulse, respiratory belt, and head-motion tracking (and field
monitoring where available). Sleep staging blinded to the phase analysis.
The conjecture page estimates roughly ten sleepers for two whole nights
each to detect the shift at the original noise level; splitting time
across echo times and encoding directions reduces per-condition hours,
so the final n must come from a simulation using ds005127 noise levels
before submission, not from that headline number.

**Primary readout, named in advance:** the TE-scaling component of the
phase slope on the frozen predicted field — i.e. slope estimated jointly
across echo times with the constraint that a field's contribution grows
proportionally to TE — required to keep its sign under reversed phase
encoding. Secondary readouts: zero-lag peak, magnitude slope, swapped-EEG
slope, and the movement/flow/respiration-adjusted slope.

**Decision criteria, fixed in advance:**

- **Support:** TE-scaling component positive with 95% interval excluding
  zero, same sign in both encoding directions, magnitude and swapped-EEG
  controls compatible with zero, and the component survives the frozen
  motion/respiration/cardiac confound set.
- **Null:** 95% interval for the TE-scaling component lies entirely below
  a pre-registered equivalence bound set well under the predicted slope
  (the bound, e.g. 0.25 of prediction, must be justified by the Phase 0
  simulation and frozen before acquisition), or the component flips sign
  with encoding direction as flow predicts. Either kills the conjecture
  as stated and is a publishable result: it would bound direct neuronal
  field detection by ordinary sequences.
- **Refinement:** a real zero-lag component that does not scale with TE
  points to conductivity/permittivity or velocity effects; a component
  explained by measured displacement or belt signal quantifies the
  artefact that future EEG–fMRI sleep studies must remove.
- **Inconclusive:** phantom calibration fails, alignment QC excludes too
  much data, usable N2/N3 hours fall below the simulated floor, or complex
  data at multiple echo times cannot be saved. Reported as inconclusive,
  not spun.

An opposite-polarity magnet test (the field effect should reverse,
displacement/flow/breathing effects should not) is the strongest further
discriminator and a natural phase 3, triggered only by a Phase 2 support
result; it is not required for the primary decision and no site is
assumed to offer it.

## Feasibility state, honestly

- **Sample exists — open, partner-dependent.** Healthy sleepers willing to
  sleep two nights in a scanner with EEG, recruited and staged by the
  collaborating laboratory. No cohort is in hand.
- **Readout works — partly closed computationally, partner-dependent in
  acquisition.** The analysis chain exists and its failure modes are
  named; what must be verified with a partner is whether their sequence
  can save complex data at multiple echo times with alternating encoding
  direction, MR-compatible EEG with scanner-pulse recording, and
  physiological/motion monitoring, at a noise level where the Phase 0
  simulation says the design decides.
- **Size reachable — open until simulated.** The ten-sleepers-two-nights
  estimate is for detecting the original single-TE slope; the decisive
  TE-scaling readout needs its own power/precision simulation, including
  dropout and unusable sleep.

Human sleep recording sits under the collaborating institution's ethics
approval. No pathogen or dual-use concern. Results — support, null,
refinement or inconclusive — are meant to be shared publicly with data,
code, alignment rules and the pre-registered criteria above, within six
months of acquisition.

## Method note

Smallest testable claim first, strongest rivals with divergent
predictions, computational reanalysis of what public data can close
(including the alignment audit above, whose negative result changed the
design), then the smallest acquisition that decides the rest. The
deliverable at this stage is the measurement design and its decision
criteria, offered for criticism by laboratories that run simultaneous
EEG–fMRI in sleep — especially on whether TE scaling plus encoding
reversal is sufficient, and what else would kill the artefact rivals.
