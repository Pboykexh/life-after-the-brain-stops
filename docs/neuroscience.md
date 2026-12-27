# Neuroscience: what happens when the brain stops

Three different questions are often merged into one. Keeping them
apart is most of the clarity this project can offer:

1. **Medical:** when is a person dead, and how is that determined?
2. **Neuroscientific:** what does brain activity do as it fails, and
   what could a person experience during that process?
3. **Metaphysical/spiritual:** does consciousness continue after the
   brain permanently stops? (See `spirituality.md`.)

Science answers (1) operationally, (2) partially, and (3) — honestly —
not yet in either direction. Anyone who tells you otherwise is
selling certainty the evidence does not contain.

## 1. Brain death is not coma, and neither is "a bit alive"

**Brain death / death by neurologic criteria (BD/DNC)** means the
permanent loss of *all* brain function, including the brainstem,
from a known catastrophic cause. The person cannot breathe
spontaneously, has no brainstem reflexes, and cannot recover. A
ventilator can keep the heart beating and the body warm for a time,
which is why families understandably struggle: the body looks asleep
while the person, by every medical and (in most jurisdictions) legal
criterion, has died.

It is different from:

- **Coma** — no arousal, no awareness, but brainstem function and
  the possibility of recovery remain.
- **Unresponsive wakefulness syndrome** (formerly "vegetative
  state") — eyes open, sleep–wake cycles, reflexes present, no
  reproducible signs of awareness.
- **Minimally conscious state** — fluctuating but reproducible signs
  of awareness.
- **Locked-in syndrome** — awake and aware, almost completely
  paralysed. The warning case for every theory: *no movement does
  not mean no mind.*
- **Circulatory death** — irreversible cessation of circulation and
  breathing, after which brain function is lost within minutes.

### Why the criteria are so strict

Determination follows detailed guidelines (e.g. the 2023
AAN/AAP/CNS/SCCM guideline, Greer et al., *Neurology* 2023). In
outline: a known catastrophic cause; confounders excluded —
sedative drugs, hypothermia, low blood pressure, severe metabolic
derangement, neuromuscular blockade, all of which can *mimic* brain
death; coma with no response; absent pupillary, corneal,
oculovestibular, gag and cough reflexes; and an apnoea test showing
no breathing effort despite a maximal CO₂/pH stimulus. One preserved
reflex or one breath rules the diagnosis out. Ancillary tests
(cerebral blood-flow studies) are used when parts of the examination
cannot be completed — never to bypass the prerequisites.

`life_after_brain/evidence.py` encodes this logic as a teaching
checklist. It is not a diagnostic tool; determination belongs to
qualified clinicians under local law, which varies by country.

## 2. Consciousness: what the brain needs, as far as we can tell

Competing theories — global neuronal workspace (Dehaene), integrated
information (Tononi), recurrent processing (Lamme), higher-order
theories — disagree about mechanism but converge on joint
requirements: **arousal** (brainstem/thalamic wakefulness systems),
**integration** (brain regions influencing each other, especially
posterior "hot zone" and frontoparietal networks) and
**differentiation** (a rich repertoire of possible states, measured
for example by the perturbational complexity index, Casali et al.,
*Science Translational Medicine* 2013). Destroy any one and
reportable consciousness goes with it: deep sleep, anaesthesia,
seizures and coma each break the combination differently.

The project's `consciousness_capacity` proxy is exactly that
convergence, as a geometric mean — bookkeeping for comparing states,
not a meter that reads subjective experience. The hard problem
remains: no current theory explains *why* integrated activity feels
like anything from the inside. That gap is real, and it is also not
evidence for any particular filling of it.

## 3. The dying process: not a simple fade-out

When circulation stops, consciousness is normally lost within
seconds, EEG activity collapses over seconds to minutes, and without
restored circulation injury becomes irreversible. But the process is
not always a smooth dimming:

- **Gamma surges.** In rats after cardiac arrest (Borjigin et al.,
  *PNAS* 2013) and in 2 of 4 comatose dying patients after ventilator
  withdrawal (Xu et al., *PNAS* 2023), gamma power and connectivity —
  patterns associated with conscious processing in life — briefly
  *surged* as oxygen fell. Small numbers, no reports possible from
  those patients, mechanism unsettled. Our E/I model shows one
  physically ordinary candidate mechanism: if inhibitory neurons
  fail faster than excitatory ones, the network disinhibits before
  it collapses. A surge therefore does not, by itself, prove
  heightened experience — nor does a mechanism disprove experience.
- **AWARE-II** (Parnia et al., *Resuscitation* 2023): 567 in-hospital
  cardiac arrests, 28 survivors interviewed, 11 with memories
  suggestive of consciousness during CPR, EEG activity consistent
  with consciousness tens of minutes into CPR in a monitored subset.
  On the objective test, **0 of 28 identified the hidden visual
  image** and 1 of 28 the auditory stimulus. The authors' own
  conclusion: the reality and meaning of the experiences is neither
  proved nor disproved. Both halves of that sentence matter.
- **Near-death experiences** share recurring features (peace, light,
  life review, out-of-body perspective, meeting others) across
  cultures, with cultural variation in interpretation. They also
  occur in non-lethal settings (fainting, extreme acceleration,
  some drugs, temporal-lobe stimulation), which shows the brain
  *can* generate such experiences — without showing that every
  report is so generated, or fixing when during arrest/recovery a
  memory was formed. Timing is the central unsolved problem:
  memories reported afterwards cannot yet be timestamped to the
  period of no measurable brain activity.
- **Terminal lucidity** — unexpected clarity shortly before death in
  some people with severe dementia or brain damage — is documented
  in case literature, poorly quantified prospectively, and
  unexplained. It challenges simple "more damage = less mind"
  linearity; it does not by itself demonstrate survival.

## 4. What would change the picture

Evidence that could move a careful sceptic (see
`research_protocol.md`): preregistered, multi-site, blinded
hidden-target identification during verified cardiac arrest,
replicated, with EEG/cerebral-oxygen timing — hits far above chance.
Evidence that could move a careful believer: large, well-powered
versions of the same protocol with continued null results, plus a
complete mechanistic account of NDE phenomenology and timing.
Until then, the honest position is: **the brain's failure is
well-described; experience during dying is partially described;
continuation after permanent brain failure is unknown to science.**

## References (starting points)

- Greer DM et al. Pediatric and Adult Brain Death/Death by
  Neurologic Criteria Consensus Guideline. *Neurology* 2023.
- Casali AG et al. A theoretically based index of consciousness
  independent of sensory processing and behavior. *Sci Transl Med*
  2013.
- Borjigin J et al. Surge of neurophysiological coherence and
  connectivity in the dying brain. *PNAS* 2013.
- Xu G et al. Surge of neurophysiological coupling and connectivity
  of gamma oscillations in the dying human brain. *PNAS* 2023.
  https://pubmed.ncbi.nlm.nih.gov/37126719/
- Parnia S et al. AWAreness during REsuscitation–II. *Resuscitation*
  2023.
- Mashour GA, Roelfsema P, Changeux JP, Dehaene S. Conscious
  processing and the global neuronal workspace hypothesis. *Neuron*
  2020.
