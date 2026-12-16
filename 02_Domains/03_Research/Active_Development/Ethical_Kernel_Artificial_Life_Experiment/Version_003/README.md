# Version 003 — Individual reciprocity

**Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026**  
Model version 0.3.0. Extends [Version 002](../Version_002/README.md); no earlier version is replaced.

## Research question and design

Can conditional, individual reciprocity improve constituent and population survival relative to independence and unconditional costly sharing? Does the distinction matter under different resource availability?

Keep the world, movement, reproduction, age, food opportunities, costs and transfer thresholds of Version 002 unchanged. Introduce only a third behavioural strategy: direct reciprocity based on authentic prior bilateral transfers. No group, collective store, third-party reputation, movement towards partners, punishment, strategic deception, inherited debt, or global knowledge. This is a deliberately narrow operational abstraction, not the Concord ethical kernel as a whole.

The five treatments are:

- independent: 60 non-givers;
- sharing: 60 unconditional givers;
- mixed: 30 independent and 30 unconditional givers;
- reciprocal: 60 conditional givers;
- mixed_reciprocal: 30 independent and 30 conditional givers.

All initial organisms have the same biological parameters; offspring inherit strategy but no relational memory. Initial placement, initial food and exogenous regrowth draws are matched by seed. Mixed treatments assign cooperation to the same starting positions. Realised movement, births, deaths and consumption may diverge. Population composition is not held constant.

## Reciprocal rule

Every reciprocal organism maintains an individual-ID-indexed balance of net energy given minus energy received. The balance begins at zero for unknown individuals. An offer is eligible when the recipient is a local orthogonal neighbour with energy at most 8, donor has sufficient energy to retain at least 18 after paying one energy overhead, and donor's balance towards that recipient is nonpositive. Choose uniformly among eligible recipients; give up to four energy, subject to the same constraints as Version 002.

A donor records the amount given; a reciprocal recipient records the amount received. The bookkeeping excludes transfer overhead, which is genuine energy loss. A positive balance blocks an additional unsolicited offer to that individual until actual return transfers cancel or reverse it. An initial offer is therefore possible to any unknown individual, regardless of type. No knowledge of the recipient's rule is used in eligibility. A donor with net received energy can return aid when able and the other needs it; no forced repayments and no repayment deadline. Balances are removed when a counterpart dies. Perfect recognition and perfect local memory are modelling assumptions, without separate memory cost.

Telemetry: blocked candidates counts otherwise eligible recipients with positive outstanding balance (repeat opportunities count separately); blocked turns measures occasions on which all otherwise eligible candidates are blocked. Repaid energy is the portion of a reciprocal donor's transfer that offsets energy previously received on that pair's ledger; it measures direct return, not inferred altruism or population-wide indirect reciprocity.

## Reproduction and verification

Python 3 standard library only. From this folder:

```sh
python -m unittest -v
python compare.py --out comparison_002
python run.py replay --strategy mixed_reciprocal --seed 1 --steps 300 --sample-every 5 --verify --out replay_002
node test_replay.cjs
```

Output directories must be new. The 20 unit tests cover conservation, inheritance, first contact, blocked repeat gifts, full/partial return, clearing memory on death, independent behaviour and comparable environment streams. All passed. All 180 corresponding Version 002 runs and 3,780 sampled time-series rows matched exactly on every common output field. The Node test exercises the included offline replay's controls using mocked DOM/canvas; real-browser visual rendering was not verified. Replay is recorded, not a separate simulator. Circles = independent; squares = unconditional sharers; diamonds = reciprocal.

## Comparison 001: results

20 seeds (1–20), 500 ticks, five treatments, three fixed regrowth rates (0.08, 0.16, 0.24); 300 runs total, conservation and ledger consistency checked every tick. Exact parameters and records are in comparison_001. Time series is stored compressed (gzip). All 180 Version 002 control runs are included for direct comparison.

| Regime | Strategy | Surviving /20 | Mean observed survival ticks | Mean final population | Mean completed lifespan |
|---|---|---:|---:|---:|---:|
| Scarce | Independent | 17 | 447.10 | 11.00 | 40.82 |
| Scarce | Sharing | 19 | 487.55 | 14.85 | 42.01 |
| Scarce | Mixed | 18 | 485.70 | 16.50 | 42.01 |
| Scarce | Reciprocal | 19 | 487.55 | 13.90 | 41.49 |
| Scarce | Mixed reciprocal | 16 | 461.75 | 13.55 | 41.51 |
| Reference | Independent | 20 | 500 | 53.40 | 50.47 |
| Reference | Sharing | 20 | 500 | 52.45 | 52.09 |
| Reference | Mixed | 20 | 500 | 50.20 | 50.65 |
| Reference | Reciprocal | 20 | 500 | 52.20 | 51.67 |
| Reference | Mixed reciprocal | 20 | 500 | 50.60 | 50.97 |
| Abundant | Independent | 20 | 500 | 91.85 | 54.70 |
| Abundant | Sharing | 20 | 500 | 87.75 | 57.79 |
| Abundant | Mixed | 20 | 500 | 85.90 | 56.28 |
| Abundant | Reciprocal | 20 | 500 | 85.35 | 57.57 |
| Abundant | Mixed reciprocal | 20 | 500 | 92.50 | 56.48 |

Observed survival is capped at the 500-tick horizon, with extinction at the actual observed tick. Mean completed lifespan averages run-level averages of dead organisms (living individuals are censored); this is not a complete cohort life expectancy estimate. Population survival is not yet group continuity, as there are no persistent groups. Comparisons are exploratory and not adjusted for multiple comparisons.

All-cooperative reciprocal treatment matched unconditional sharing on scarce-regime observed survival, with smaller final population and completed lifespan. Mixed reciprocal survived less frequently than either mixed sharing or independent, despite a higher mean observed survival duration than independent. Under reference/abundant conditions all populations survived; this horizon cannot distinguish survival beyond 500 ticks. In both non-scarce regimes mixed reciprocity retained more cooperating organisms on average than mixed unconditional sharing (18.1 versus 15.2; 35.75 versus 29.55), but neither preserved initial 50% composition in aggregate (ratios of mean counts).

Direct repayment was extremely uncommon: mean repaid energy divided by mean reciprocal donor energy given ranged from zero to 1.06% across reciprocal treatments. Pure reciprocal populations in scarce conditions returned zero energy by this measure, while giving a mean 49.8 energy per run. Mean blocked turns for pure reciprocal populations were 2.35, 12.5 and 36.1 across the three regimes. Hence Version 003 primarily tests initial offers plus withholding of repeated aid—not a functioning long-term exchange network. The low density, random movement, finite lifetime and energy imbalance can all limit repeated opportunities; their individual effects have not been isolated. Do not interpret the survival result as established evidence for effective repeated reciprocity. A higher-retention or repeated-contact architecture is a subsequent testable variable, not an assumption of benefit.

## Next research: time and reserves

Author's observation: civilisation can generate collectively owned surplus and store it for extended harsh periods. Versions 002–003 only redistribute existing individual energy, providing an initial abstraction of mutual aid, not stockpiling. Constant scarce regrowth is also distinct from an extended adverse event following surplus.

Suggested sequence (not implemented): first introduce a matched time-varying environmental shock and recovery protocol, without changing organism behaviour, to establish exposure and recovery baselines. Then isolate individual storage versus shared stores, using comparable resource extraction and storage constraints, explicit deposit/withdrawal costs and capacity, no free energy or automatic group bonus. Vary shock duration, timing and severity; compare depletion, survival, distribution, time to recovery, repeated shocks and constituent versus collective continuity. Keep policy, ownership/access and persistence of group identity separate experimental variables. Preserve all versions and unfavourable outcomes.
