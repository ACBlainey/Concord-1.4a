# Version 010 — Collective resource stewardship

**Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026**  
Model 0.10.0. Combines [Version 009](../Version_009/README.md) hybrid reserves with [Version 008](../Version_008/README.md) anticipatory management. Earlier versions preserved.

## Research question

Can collective resource stewardship improve the ability of hybrid personal/collective reserves to protect individuals and sustain populations across recurring hardship? Version 009 found that increasing the common share of reserves tended to reduce pre-winter total stocks and did not improve five-winter survival. Version 008 demonstrated that protection of entire accessible reserves could also harm continuity. Is protecting **only the collective portion**, leaving private savings reactive, a more effective balance? No direction of effect is assumed.

## Protocol

All Version 009 biology, direct sharing, capacity partition (40 energy per living individual), contribution rules, handling costs, personal-first withdrawal, population-dependent collective capacity, initial food, and seed schedule are unchanged. No extra energy or infrastructure is added. In a hybrid system, apply the Version 008 target of 10 energy per person, scaled by the collective allocation fraction and rounded down only at aggregate level: floor = floor(10 × collective fraction × current population). This is 25% of nominal collective capacity before rounding. At 20% contribution, the collective allocation is eight energy per living organism and the target is two; at 100%, the floor is exactly Version 008's pooled floor. At 0%, there is no collective stock or protection. It is a target, not guaranteed funding or a forced deposit.

- Reactive: archived Version 009, freely accessible common reserves.
- Fixed: year-round collective floor. Personal reserves are never protected.
- Seasonal: identical to fixed during summer; floor becomes zero in winter and is restored in summer.
- For both new policies, the maximum desired withdrawal is the usual one from combined stores. For discretionary withdrawals, only the portion of the pool above the collective floor is accessible. Personal energy may still be used to pay handling cost and meet demand. If initial body energy is no greater than ordinary metabolism, the full reactive request is permitted, including any protected stock; this retains Version 008's emergency trigger even when personal stock could cover immediate metabolism. Costs and maximum withdrawal rate do not change. Repeated desired-but-blocked energy counts are requests, not distinct units saved.

The model provides the seasonal phase, not learned forecasting or a decision-making steward. No group membership, contribution negotiation, administrative costs, priority among collective members, or full ethical kernel is modelled. The fraction remains fixed, with capacity and contribution allocation coupled as in Version 009; storage requests are processed in existing activation order.

Test 10%, 20%, 40%, 60%, 100% × two new policies × two seasonal profiles × five direct helping strategies × 20 seeds = 2,000 simulations, 1,600 newly combined intermediate-rate configurations and 400 100% regression matches against Version 008 pooled results. Compare with 1,000 corresponding archived Version 009 reactive runs; use the 0% reactive rows as the individual-only benchmark and rerun seed 1 × five strategies × two policies × two regimes = 20 zero-collective regression controls. Check all population ticks and common sampled metrics on regression runs, and founder starting signatures matched to Version 009 for every treatment. All runs check per-tick occupancy and energy conservation. Seasons: 50 summer + 50 winter, 500 ticks, moderate .28/.04 and severe .32/0 regrowth probability.

Record horizon survival, annual survival, first-crossing recovery, pre/post winter total and collective stock, population-ticks, protection restriction/emergency counters, and individual founder cohorts (lowest 15 of 60 pre-treatment local-food opportunities, as in Version 009). Observe the same tick-75 first-winter point, lifetime starvation and mean founder lifespan. Include extinct worlds. Compare all fixed/seasonal pairs in the first summer as an additional timing check. No optimization of target, contribution rate, or release timing on these outcomes. The matched results are descriptive, not independent observations across strategies and reused seeds.

## Execution

Python 3 standard library. From Version_010:

```sh
python -m unittest -v
python compare.py --scenario moderate --policy fixed --baseline-root ../Version_009 --protected-root ../Version_008 --out comparison_moderate_fixed_002
python compare.py --scenario moderate --policy seasonal --baseline-root ../Version_009 --protected-root ../Version_008 --out comparison_moderate_seasonal_002
python compare.py --scenario severe --policy fixed --baseline-root ../Version_009 --protected-root ../Version_008 --out comparison_severe_fixed_002
python compare.py --scenario severe --policy seasonal --baseline-root ../Version_009 --protected-root ../Version_008 --out comparison_severe_seasonal_002
python run.py replay --strategy mixed_reciprocal --config example_config.json --seed 1 --steps 300 --sample-every 5 --verify --out replay_002
node test_replay.cjs
```

Output directories must be new. All 61 unit tests passed, including 57 retained tests (updated obsolete validation expectation), collective-only protection and emergency access, scaling and phase, zero and full pool equivalence. Example replay uses 20% seasonal policy, seed 1, 300 ticks, fixed in advance rather than selected on success. Mock DOM/canvas controls passed; actual browser rendering not tested.

## Results

All four 500-run batches and 20 zero-share regression runs completed. All 400 full-share regression runs match the Version 008 corresponding pooled trajectories at every tick and all shared sampled metrics; all 20 zero-share regression runs match Version 009 on the same checks. Additionally, all 1,000 matched fixed/seasonal pairs have exactly identical population trajectories through tick 50, validating that the policies differ only when winter release begins. All 2,000 experimental founder signatures match their reactive controls. Row counts, manifest hashes and source/replay tests were verified.

### Survival through five winters (out of 100 configurations per cell)

| Regime | Common fraction | Reactive (009) | Fixed (010) | Seasonal (010) |
|---|---:|---:|---:|---:|
| Moderate | 0% | 84 | — | — |
| Moderate | 10% | 82 | 80 | 81 |
| Moderate | 20% | 77 | 77 | 85 |
| Moderate | 40% | 76 | 81 | 80 |
| Moderate | 60% | 77 | 73 | 76 |
| Moderate | 100% | 74 | 72 | 77 |
| Severe | 0% | 49 | — | — |
| Severe | 10% | 41 | 40 | 43 |
| Severe | 20% | 39 | 42 | 38 |
| Severe | 40% | 42 | 38 | 39 |
| Severe | 60% | 40 | 28 | 28 |
| Severe | 100% | 45 | 27 | 30 |

Across the five positive fractions, equally weighted treatment totals are moderate 386/500 reactive, 383/500 fixed, 399/500 seasonal; severe 207/500 reactive, 175/500 fixed, 178/500 seasonal. These totals are not independent replicates. Moderate 20% seasonal is the first hybrid allocation-policy combination in Versions 009–010 to exceed the wholly private reactive endpoint on horizon survival (85 vs 84); its direct matched-rate comparison is 85 vs 77, with 20 gained and 12 lost worlds. This is a descriptive result, not evidence of reliable superiority over the private architecture or an optimized rate. The seasonal improvement is not universal: at moderate 40%, fixed outperforms seasonal by one run; severe 20% fixed is better than seasonal by four runs. At severe 60% and 100%, protection reduces survival strongly in both policies. First-winter survival totals are moderate 496, 489, 490 and severe 415, 373, 413, respectively; calendar release mostly restores first-winter survival relative to fixed in severe conditions, but the gain does not persist across five winters.

### Mean pre-winter collective stock (over all five winters and all 100 worlds per cell)

| Regime | Common fraction | Reactive | Fixed | Seasonal |
|---|---:|---:|---:|---:|
| Moderate | 10% | 1.30 | 2.68 | 2.75 |
| Moderate | 20% | 4.00 | 7.52 | 7.60 |
| Moderate | 40% | 10.71 | 17.93 | 17.99 |
| Moderate | 60% | 19.72 | 30.14 | 30.42 |
| Moderate | 100% | 38.59 | 72.57 | 71.80 |
| Severe | 10% | 0.89 | 1.46 | 1.58 |
| Severe | 20% | 2.52 | 4.07 | 3.65 |
| Severe | 40% | 6.82 | 11.08 | 11.50 |
| Severe | 60% | 10.96 | 21.49 | 22.53 |
| Severe | 100% | 27.16 | 63.92 | 64.95 |

Collective stock is higher before winter in every protected treatment than its corresponding reactive comparator. Increased common stock is therefore achieved, despite the mixed or negative survival outcomes. Common stock is not total stock: at moderate 20%, mean total pre-winter stock is 107.40 reactive, 105.45 fixed, 109.80 seasonal. Identical first-summer population starts for fixed versus seasonal allow their later divergence to be attributed to the calendar-dependent rule within the model, not differences of starting conditions. Changes in cohort survival, reproduction and demand are downstream effects rather than separately isolated mechanisms.

### Outlier protection and population continuity

At moderate 20% contribution, low-opportunity founder survival at tick 75 is 34.60% reactive, 31.60% fixed, 32.67% seasonal, compared with 33.33% at 0% reactive. Other-founder survival at the same rate is 32.73%, 31.71%, 31.44%, respectively. The seasonal policy that improves group horizon survival does not improve survival of the initially disadvantaged at this point. Their mean completed lifespan is 66.09, 65.43 and 65.47 ticks, respectively. The low cohort's collective receipts rise slightly under protection, but neither absolute tick-75 survival nor mean lifespan improves. At severe 20%, low-cohort tick-75 survival improves from 24.27% reactive to 26.20% seasonal (still below the 26.87% wholly private baseline); group survival declines one point at that rate. Consequently, improving the aggregate measure and safeguarding individuals are still separate empirical questions. Initial opportunity is an imperfect proxy, not enduring disadvantage. No claim of persistent outlier protection follows.

## Interpretation and next step

Resource stewardship changes the temporal allocation of shared stocks, and improves some outcomes under moderate repeated hardship; it can degrade other outcomes under severe hardship. A small amount of shared storage and timed access may balance distributed individual reserves with a common buffer. The model does not establish this as the reason for observed outcomes, nor does it support a universal contribution rate. A larger reserve target can coexist with lower continuity. The emergency criterion, draw order, capacity coupling and deposit blocking remain limiting design choices; the calendar is a supplied perfect signal, and stewardship has no additional computational or administrative cost. No full ethical kernel, adaptable policy, persistent poor cohort, decision authorship or autonomous consent is modelled. The experiment is a controlled exploratory mechanism test, not empirical proof of the Concord's ethics hypothesis or a human taxation prescription.

Next: Version 011 should combine periodic seasons with independently timed unexpected resource disruptions (rather than replace seasons), retaining matched severity, contribution and policy comparisons. Distinguish expected seasonal hardship from unexpected variation and measure how individual and collective reserves recover across both. Preserve negative outcomes and do not select only favourable rates or optimize on the present sample. Later development can evaluate adaptive reserve targets and contribution rules, persistent resource inequality, and independently allocated storage capacity.

## Files

Each comparison directory provides manifest, summary, aggregate, matched reactive differences, compressed periodic metrics, annual records, tick-by-tick population trajectories, and 30,000 founder histories. The separate treatment_summary.csv joins new outcomes with archived reactive controls. Recreate it after compressing the four raw batches using `python analyse.py --baseline-root ../Version_009 --out treatment_summary_002.csv`; the analysis script checks all first-summer trajectory matches. Offline example HTML replay is a single run, not a representative outcome.
