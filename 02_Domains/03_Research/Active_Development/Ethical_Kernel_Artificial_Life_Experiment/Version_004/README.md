# Version 004 — Environmental disruption and recovery

**Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026**  
Model 0.4.0. Extends [Version 003](../Version_003/README.md). Earlier versions are unchanged.

## Research question

Which of the existing behaviours (independence, unconditional costly resource sharing, bilateral reciprocity, and mixed populations) changes resistance to a temporary resource shortage and recovery after that shortage ends? Establish control data for later research into individually and collectively held reserves. No dedicated storage or group architecture is added yet.

## Experimental architecture

All organisms, movement, reproduction, age, sharing rules, energy limits, costs and initial states are as in Version 003. Only the probability of environmental food regeneration changes through time. There is no food deletion, behavioural adaptation to the declared phase, free rescue, immigration, fitness bonus or post-shock reseeding. Existing environmental food and individual body energy remain available through the shock. Even with zero regrowth, existing food can sustain organisms for some time; this is cessation of renewal, not instantaneous starvation.

Each world starts at reference regrowth 0.16 per cell per tick. Tick 150 completes at that rate. The shock begins at tick 151, ends after tick 200 (50-tick shortage) or 250 (100-tick shortage), then reference regrowth resumes at tick 201/251 through tick 500. The following factorial design was defined before examining results:

| Scenario | Shock regrowth | Duration | Description |
|---|---:|---:|---|
| control | 0.16 | 0 | No shock |
| reduced_50 | 0.04 | 50 | 75% reduction |
| reduced_100 | 0.04 | 100 | 75% reduction |
| zero_50 | 0 | 50 | Renewal ceases |
| zero_100 | 0 | 100 | Renewal ceases |

Cross with five existing strategies (independent, sharing, mixed, reciprocal, mixed_reciprocal) and seeds 1–20: 500 runs. All runs start with 60 organisms in the same 40 × 28 grid. Each matched seed uses the same exogenous cell/tick random draws; biological event streams may diverge following intervention. For each shock treatment and seed, comparison code checks equality with the corresponding no-shock history through tick 150 (excluding phase labels). The no-shock control is shared across both windows; the control aggregate uses a virtual 100-tick window for reporting only. Matched effects use the appropriate 50- or 100-tick window.

## Measurements

- Pre-shock population at tick 150; population alive at last shock tick; minimum population from baseline through end of shock.
- Per-run nadir fraction relative to own pre-shock population (undefined if baseline zero).
- Survival at shock end and at tick 500, and observed population survival duration capped at the horizon.
- Recovery: first tick at or after the end of the shock at which population is at least its own pre-shock size (assessed every tick; 0 means already met at end). This is a first crossing, not sustained recovery; undefined/no success if population was already extinct before the shock, or threshold never met by horizon. Report number recovering and mean first crossing time among recovered separately; the mean is conditional and can be misleading if many runs fail.
- Starvation deaths during shock, food before/after, and paired effects relative to a matched no-shock world, including cumulative population-tick difference after the shock starts (captures both decline and recovery).
- Retain summaries, full per-tick population trajectories, sampled detailed state metrics, paired contrasts, aggregate results and manifest. No predetermined preferred result.

## Execution

Python 3 standard library. From this folder:

```sh
python -m unittest -v
python compare.py --out comparison_002
python run.py replay --strategy mixed_reciprocal --config example_config.json --seed 1 --steps 300 --sample-every 5 --verify --out replay_002
node test_replay.cjs
```

Runs require new output folders. Unit tests check environmental boundaries and duration, preservation of existing food, matched random streams, all previous conservation and reciprocity invariants, and exact recovery measurement. The replay is recorded from Python, not a separate simulation. Shaded plot marks shock interval; current stage and effective regrowth are displayed. Use shape and line-pattern legends as before. Node smoke test uses a mocked DOM and canvas; true browser rendering has not been verified.

## Results — Comparison 001

All 500 simulations completed with tick-level checks. All 26 unit tests passed, and replay control smoke test passed. All 100 Version 003 reference runs and 2,100 corresponding sampled rows exactly match on common output fields.

### Population survival and recovery

Entries are surviving at shock end / surviving at tick 500 / first crossing recovery by tick 500, each out of 20. Control uses a virtual 100-tick window for comparability, not a shock.

| Scenario | Independent | Sharing | Mixed | Reciprocal | Mixed reciprocal |
|---|---:|---:|---:|---:|---:|
| control | 20/20/20 | 20/20/20 | 20/20/19 | 20/20/20 | 20/20/20 |
| reduced_50 | 20/20/19 | 20/20/19 | 20/20/19 | 20/20/20 | 20/20/20 |
| reduced_100 | 19/15/7 | 18/14/10 | 18/17/12 | 17/15/11 | 18/17/9 |
| zero_50 | 20/16/13 | 20/20/15 | 20/18/15 | 20/19/18 | 20/17/16 |
| zero_100 | 5/1/0 | 11/2/1 | 10/6/2 | 10/6/3 | 8/2/0 |

Mean population over the shock's nadir, as a fraction of each run's pre-shock population:

| Scenario | Independent | Sharing | Mixed | Reciprocal | Mixed reciprocal |
|---|---:|---:|---:|---:|---:|
| reduced_50 | 30.7% | 33.8% | 31.9% | 31.1% | 35.3% |
| reduced_100 | 5.8% | 6.8% | 7.3% | 8.4% | 6.9% |
| zero_50 | 15.3% | 20.4% | 17.6% | 18.3% | 19.0% |
| zero_100 | 0.8% | 1.4% | 1.7% | 2.0% | 1.6% |

These are run-level nadir fractions averaged across runs, not minima of averaged population trajectories.

### Interpretation

- Under a 50-tick 75% reduction, all populations persisted. Counts nevertheless fell substantially; survival alone masks the impact.
- Under 100-tick 75% reduction, mixed sharing and mixed reciprocal had the highest observed horizon survival (17/20 each); unconditional sharing (14/20) was slightly below independence (15/20), despite the higher mean nadir fraction and recovery count. No rule wins in every condition.
- Under 50 ticks without regrowth, all populations survived to the end of the shock, but some died after renewal resumed. Independent 16/20 persisted through 500, unconditional sharing 20/20, reciprocal 19/20, mixed 18/20 and mixed reciprocal 17/20. On paired seeds all four unconditional-sharing additional survivals occurred in independent-failure seeds; no independent-survival seed failed with unconditional sharing.
- Under 100 ticks without renewal, only 1/20 independent populations survived to tick 500 versus 6/20 mixed and 6/20 reciprocal. For each of the latter, six seeds persisted which failed under independence, but the one surviving independent seed failed. This paired detail guards against interpreting a larger aggregate as universal superiority.
- Survival at the end of hardship is not the same as subsequent continuity. Unconditional sharing had 11/20 surviving at the end of zero_100, but only 2/20 survived to tick 500. Pure reciprocal and mixed sharing had 10/20 at shock end and 6/20 at the horizon. Even when renewal resumes, populations may still be too depleted to recover. There is no reseeding mechanic.
- All treatments suffered large paired cumulative population-tick deficits against their own no-shock histories. Cooperation helps in some conditions, but does not overcome a sufficiently sustained loss of energy inputs.

Small matched exploratory sample, multiple comparisons, fixed model parameters and finite horizon: no inferential or real-world causal conclusion is justified. Successful first crossing is not evidence of sustained recovery. Neither artificial-life populations nor their members represent the full ethical kernel or an actual civilisation. Direct reciprocity still uses the sparse local bilateral mechanism from Version 003; population results do not separately establish effects of completed repayments.

### Implications for subsequent models

This supplies a pre-storage benchmark. A useful next experiment is an individual resource-storage capacity, distinct from body energy, with deposit and withdrawal costs and real conservation. Test on the same shock windows and seeds, then compare a shared reserve under equivalent total capacity and access costs. An active store should require previously accumulated food or energy, not additional free resources. Report reserves at shock onset, depletion times, survival, recovery, and the corresponding opportunity costs before/after hardship. The hypothesised civilisational benefit of accumulated surplus is not yet tested; these results are merely the comparison baseline.
