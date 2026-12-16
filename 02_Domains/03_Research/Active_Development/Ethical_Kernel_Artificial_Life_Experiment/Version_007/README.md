# Version 007 — Periodic environmental variation

**Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026**  
Model 0.7.0. Extends [Version 006](../Version_006/README.md); earlier experiments remain unchanged.

## Research question

Does recurring environmental hardship affect differently the survival of organisms using independence, direct helping, or reciprocal helping, with no storage, private reserves, inherited private reserves or a common pool? Establish the no-anticipation baseline for later research on recognition of future conditions and protected strategic reserves.

Previous experiments modelled one unannounced decline and restoration. The author's observation that actual civilisations face recurring predictable seasonal adversity motivates a controlled periodic environment. A recurring cycle is objectively predictable but is not yet recognized or forecast by these organisms.

## Environment and experimental design

Keep the grid, initial resources and organisms, activation, random movement, metabolic cost, lifespan, births, direct sharing rules, reserve modes/capacity/handling costs exactly as in Version 006. Introduce repeating discrete summer and winter regeneration probabilities: a summer lasts 50 ticks, then winter lasts 50, repeated five times over 500 ticks, starting in summer. Existing food remains available; no food deletion, no migration or reseeding, no additional resources for cooperation or storage. Organisms do not observe phase labels or anticipate seasonal transitions; policy rules unchanged.

| Environment | Summer regrowth | Winter regrowth | Nominal mean |
|---|---:|---:|---:|
| Constant archived control | 0.16 | 0.16 | 0.16 |
| Moderate seasonal | 0.28 | 0.04 | 0.16 |
| Severe seasonal | 0.32 | 0 | 0.16 |

These parameters were set before results. All conditions have equal mean **probability of renewal** per cell per tick. This is not a guarantee of equal realised food generation: saturated food cells cannot regrow and population changes alter consumption. Measure the actual amount regrown and its matched difference from constant control; do not use an equal realised-resource claim.

Cross both seasonal profiles with four storage modes (none, private, inherited, pooled), five direct-sharing strategies and 20 matched seeds (1–20). 800 new simulations. 400 corresponding constant environment controls are reused from Version 004 comparison_001, Version 005 comparison_001, Version 006 comparison_inherited and comparison_pooled (control scenario only). First seed of each of the four modes × five strategies rerun with no season per batch, 40 control executions across 20 distinct configurations. Archived configuration and hash provenance verified; regression controls compared against every full per-tick population and common sampled field. Every new run checked each tick. The same exogenous uniform draws are made per cell/tick even when full; realised states may diverge.

Season phase is based on completed tick: ticks 1–50 summer, 51–100 winter, 101–150 summer, etc. Tick zero displays the upcoming initial phase, but no regeneration occurs at initialization. Model supports a configurable cycle offset for future tests; all recorded runs have offset zero. A one-time shock cannot be combined with seasonal variation in this version. The fixed initial phase, season length and five-year horizon limit generalization; the final observation is at the end of a winter, unlike the recovery-period endpoint of earlier shock experiments.

## Measures

- Survival at each winter end and at tick 500, exact extinction, population and reserves before/end of winter, winter population nadir, seasonal food regeneration and reserve withdrawals.
- Number of winters survived (five possible) and number of next-summer first crossings of the population at the preceding summer's end (four observable windows; final winter recovery is censored, not failure). This is a first crossing rather than sustained recovery.
- All seasons continue to be recorded after extinction, with zero population and reserves, so unconditional means include extinct cases. Constant controls have virtual matching windows for comparison.
- Paired changes in survival, cumulative population ticks, winters survived, final population and realised renewal compared to the same strategy and storage mode with constant renewal.
- Keep full population trajectories, detailed sampled data, one row per winter, seed-level paired results and manifests.

## Execution

Python 3 standard library. From Version_007:

```sh
python -m unittest -v
python compare.py --scenario moderate --baseline-root .. --out comparison_moderate_002
python compare.py --scenario severe --baseline-root .. --out comparison_severe_002
python run.py replay --strategy mixed_reciprocal --config example_config.json --seed 1 --steps 300 --sample-every 5 --verify --out replay_002
node test_replay.cjs
```

The comparison script recognizes either repository Version_00x paths or scratch alife_v00x paths. New output directories required. All 46 automated tests passed, including periodic boundaries, offsets, equivalent constant schedule, matched random draws, recovery censoring and all prior conservation checks. Example replay depicts an actual extinction and does not imply survival; the season indicator and shaded winters were added. Node mocked DOM/canvas smoke test passed; actual browser rendering not verified.

## Results

Both 400-run batches completed successfully; 40 regression executions passed across 20 distinct constant-control configurations. Five winter records per run (4,000 annual records total), including dead populations, and all full population trajectories are archived. Actual generated CSV time series, annual and trajectories are gzip compressed for repository storage.

### Population continuity

All matched constant controls persisted to the 500-tick horizon (100/100 per storage architecture).

| Environment | No storage | Private | Inherited | Pooled |
|---|---:|---:|---:|---:|
| Moderate winters, survived winter 1 | 96 | 99 | 99 | 99 |
| Moderate, winter 2 | 79 | 87 | 87 | 79 |
| Moderate, winter 3 | 76 | 84 | 86 | 75 |
| Moderate, winter 4 | 76 | 84 | 86 | 74 |
| Moderate, winter 5 | 76 | 84 | 86 | 74 |
| Severe winters, survived winter 1 | 66 | 85 | 82 | 79 |
| Severe, winter 2 | 38 | 51 | 50 | 47 |
| Severe, winter 3 | 38 | 49 | 45 | 47 |
| Severe, winter 4 | 38 | 49 | 45 | 45 |
| Severe, winter 5 | 38 | 49 | 44 | 45 |

Counts are out of 100 configuration/seed combinations per architecture; descriptive equal-weight aggregates across strategies sharing seeds are not 100 independently randomized replicates.

| Regime | Direct sharing strategy | None /20 | Private /20 | Inherited /20 | Pooled /20 |
|---|---|---:|---:|---:|---:|
| moderate | independent | 16 | 15 | 17 | 12 |
| moderate | sharing | 16 | 18 | 17 | 16 |
| moderate | mixed | 15 | 17 | 17 | 16 |
| moderate | reciprocal | 16 | 17 | 19 | 16 |
| moderate | mixed_reciprocal | 13 | 17 | 16 | 14 |
| severe | independent | 8 | 10 | 11 | 9 |
| severe | sharing | 8 | 9 | 7 | 6 |
| severe | mixed | 6 | 7 | 9 | 12 |
| severe | reciprocal | 12 | 11 | 7 | 9 |
| severe | mixed_reciprocal | 4 | 12 | 10 | 9 |

Under moderate seasons private and inherited storage improved observed horizon survival in aggregate, while pooling slightly underperformed no storage. Under severe winters all three storage modes improved aggregate survival (38 without storage versus 49 private, 44 inherited, 45 pooled); no mode dominates all configurations. For example, reciprocal organisms without storage outlasted the three reserve treatments in the severe regime, whereas mixed reciprocal with private storage had three times as many surviving runs as without storage (12 versus 4). Exploratory sample and multiple contrasts: these are not general survival estimates.

Most extinctions occurred during the first two winters. Remaining populations largely persisted to year five; this may reflect selection among world realisations and/or population reduction, not necessarily adaptation of individual policies (which are fixed). A longer horizon and multiple initial phases would be needed to establish persistent seasonal stability.

### Quantitative reserves, resource opportunity and recovery

Equal-weight mean across five direct-sharing configurations, population and reserve measures include extinct worlds and all five winters for seasonal stock measures.

| Environment | Storage | Mean final population | Mean pre-winter total reserve | Mean winter-end total reserve | Mean realised regrowth over 500 ticks | Mean difference from matched constant regrowth |
|---|---|---:|---:|---:|---:|---:|
| moderate | none | 17.23 | 0 | 0 | 31786.18 | -21442.77 |
| moderate | private | 15.02 | 119.006 | 44.754 | 27422.27 | -16978.77 |
| moderate | inherited | 16.62 | 159.726 | 74.708 | 28898.71 | -16322.65 |
| moderate | pooled | 13.11 | 38.592 | 2.638 | 26624.59 | -20125.45 |
| severe | none | 6.32 | 0 | 0 | 23576.60 | -29652.35 |
| severe | private | 5.68 | 99.812 | 17.474 | 21818.80 | -22582.24 |
| severe | inherited | 6.13 | 109.638 | 26.350 | 21748.72 | -23472.64 |
| severe | pooled | 5.14 | 27.156 | 1.934 | 21804.15 | -24945.89 |

Final population is distinct from population continuity: even when storage improved aggregate survival, it did not necessarily increase the total or mean final population. Pooled stock was much smaller before winters than private or inherited stock, and almost entirely depleted at winter end. Pooling under the current simple need thresholds is consistent with a working reserve, not a protected strategic reserve. Moderate mean next-summer first-crossing counts (out of four) were 1.72, 2.02, 2.01, 1.74 for none/private/inherited/pooled. Severe counts were 0.88, 1.17, 1.08, 0.99. Recovery goals depend on each world's own prior population; a crossing can be transient. Actual food production was much lower than matched constant regimes in all seasonal treatments even with equal mean nominal regeneration probability. Resource saturation and changing populations/consumption (including extinction) are part of this dynamic; this model does not separate their individual causal contributions. No additional resources were created to induce a storage benefit.

## Next: anticipation and strategic reserves

The periodic environment now provides an empirical baseline for Version 008. Introduce distinct, testable rules for saving in anticipation of winter and releasing during hardship, without granting free resource inputs or changing biological capability. Compare a fixed protected reserve with a season-aware release policy and, later, learned season prediction; include a non-season-aware equal-capacity control and costs of withholding. Perfect access to a clock or externally supplied schedule, if used as an initial upper-bound intervention, must be explicitly distinguished from organisms learning periodicity through local observation or retained group memory. Do not use this first seasonal experiment as proof that a particular anticipatory mechanism works. The larger Concord hypothesis concerning expanded evaluation space and collective intelligence remains to be tested. No claim of collective advantage outside the stated assumptions, including the idealized global pool without spatial or infrastructure costs, is warranted.
