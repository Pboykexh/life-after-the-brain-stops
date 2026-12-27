# Life After the Brain Stops

**What happens when the brain stops — and how should we understand
spirituality and the possibility of life after death?**

A research-and-teaching project combining neuroscience, a runnable
model of the dying brain, transparent evidence appraisal, and
Bayesian reasoning about the honest unknown.

> **Honest scope, up front.** This project does **not** prove or
> disprove an afterlife, a soul, resurrection, reincarnation, or any
> religious claim — and it is suspicious of anyone who says a study
> or a simulation has. What it does: explain what medicine means by
> brain death, model what brain activity does as it fails, grade the
> quality of the evidence people cite, and show exactly how much
> that evidence should move a reasonable person. Faith remains
> faith; scepticism remains a judgement call; the unknown is
> labelled unknown. See [`docs/spirituality.md`](docs/spirituality.md).

## The three questions, kept apart

1. **Medical** — when is a person dead? Brain death (BD/DNC) is the
   permanent loss of all brain function including the brainstem,
   determined under strict guidelines with confounders excluded.
   It is not coma, not unresponsive wakefulness, and not locked-in
   syndrome. → [`docs/neuroscience.md`](docs/neuroscience.md)
2. **Neuroscientific** — what does the dying brain do? Consciousness
   in life needs arousal + integration + differentiation; as oxygen
   fails, activity usually collapses, but gamma surges are recorded
   in some dying brains (Xu et al., *PNAS* 2023: 2 of 4 patients),
   and some cardiac-arrest survivors report profound experiences
   (AWARE-II: 11 of 28 interviewed; 0 identified the hidden visual
   target). Timing — *when* a reported memory was formed — is the
   central unsolved problem.
3. **Spiritual/metaphysical** — does consciousness continue after
   permanent brain failure? Unknown to science. Traditions answer
   from revelation, philosophy and experience; materialists answer
   from brain–mind dependence. This repo maps the claims fairly and
   refuses to fake a verdict.

## What the code does

| Module | What it is |
|---|---|
| `life_after_brain/model.py` | Wilson–Cowan E/I dying-brain simulation; consciousness-capacity proxy; Bayesian prior-sensitivity engine |
| `life_after_brain/evidence.py` | Teaching checklist for brain-state classification (not a diagnostic tool); 0–10 study-design evidence scorer with worked examples |
| `simulations/run_simulations.py` | Regenerates all CSVs and plots in `results/` (seeded) |
| `docs/` | Neuroscience, spirituality, and a research protocol for evidence that could actually settle sub-claims |
| `tests/` | 10 tests, all passing |

## Findings from the simulations

Seeded and reproducible (`results/data/summary.csv`):

1. **A dying-brain surge needs a specific mechanism — it is not
   automatic.** With excitatory and inhibitory neurons equally
   vulnerable to oxygen loss, gamma proxy simply decays
   (peak/baseline **0.96**). Only if inhibition fails much faster
   than excitation does the network briefly disinhibit: gamma proxy
   peaks at **1.14× baseline** about 1.3 s after arrest in the
   model, then collapses; capacity proxy falls below 0.01 by
   ~31 s (arrest at 10 s). So a recorded surge is physically
   explicable without new physics — and a mechanism neither proves
   nor disproves that anyone experiences it.
   → `results/plots/01_dying_brain.png`
2. **No movement ≠ no mind.** The capacity proxy (geometric mean of
   arousal, integration, differentiation) puts locked-in syndrome
   at **0.87** and unresponsive wakefulness at **0.29**, with brain
   death at exactly **0** — if any leg is zero, capacity is zero.
   Values are illustrative teaching numbers, not measurements.
   → `results/plots/02_state_table.png`
3. **Weak evidence barely moves anyone — that is arithmetic, not
   stubbornness.** Evidence with a likelihood ratio of 2 moves a
   10% prior for survival to **18%**; a 50% prior to 67%. Only
   strong evidence (ratio 100: replicated, blinded, veridical
   identification) moves a 10% prior to **92%**. Most public
   argument is really disagreement about priors and evidence
   strength, conducted as if it were about facts alone.
   → `results/plots/03_bayes_sensitivity.png`
4. **Design quality separates testimony from evidence.** On the
   transparent 0–10 scorer: retrospective testimony **0.5**
   (anecdote), Xu et al. gamma study **2.0** (n=4, no reports
   possible), AWARE-II **6.0** (prospective, objective targets,
   null visual result), a hypothetical preregistered multi-site
   replicated trial **10.0** — what decisive evidence would have to
   look like. → `results/data/evidence_scores.csv`

## Run it

```bash
pip install -r requirements.txt
python examples/quickstart.py
python simulations/run_simulations.py
python tests/test_model.py        # or: python -m pytest tests/
```

## How to use this well

- **Learning:** read `docs/neuroscience.md`, then
  `docs/spirituality.md`, then argue with the Bayesian plot using
  your own priors.
- **Evaluating a claim** (video, book, testimony, headline): run it
  through the checklist in `docs/research_protocol.md` before
  believing or dismissing it.
- **At a bedside or in grief:** close the repo. Presence, prayer and
  care first; philosophy later. Nothing here is medical advice, and
  brain-death determination belongs to qualified clinicians under
  local law.

## Limitations

- The E/I model is a two-population caricature with schematic
  parameters; its timings and surge size are illustrative, not
  fitted to patient EEG. CPR, drugs, temperature and cause of
  arrest change real trajectories profoundly.
- Capacity-proxy state values are teaching numbers chosen to encode
  qualitative clinical knowledge, not measured quantities.
- The evidence scorer grades design quality, not truth; its weights
  are transparent and arguable — change them and see what moves.
- Bayesian examples use stated likelihood ratios to show sensitivity;
  the project does not claim the true ratio for current evidence is
  2, 100, or any other number. Estimating it honestly is the open
  research problem.

## Future work

Fit the E/I model to published dying-brain EEG; add a
perturbational-complexity simulation; expand the evidence database
with full-text appraisal; translate the docs into plain-language
summaries for families facing brain-death conversations.

## Licence

MIT. References are starting points for reading, listed in
`docs/neuroscience.md`.
