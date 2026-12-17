# Version 037 — Retained adverse experience and risk-sensitive allocation

17 December 2026. Concord Ethical Kernel Artificial Life Experiment.

## Question and method

Following V036's mixed single-winter forecast results, test a minimal form of risk memory: instead of treating the most recent winter as representative, retain two consecutive valid complete winter observations and plan against the larger metabolic gap. Both observations are from actual prior lived experience. The rule cannot expand reserves above V035's target; it can only restore some of the reductions made by V036. Early-summer reserve allocation, intended demand signals, reserve-aware reproduction, storage, rotation, stock expiry and environment are unchanged in each paired comparison.

See the pre-registered [protocol](PROTOCOL.md). The four arms are V036 forecast_target and forecast_requested and their respective risk_target and risk_requested variants. Two landscapes, two climates, two mobilisation modes, two reproductive calendars, ten seeds per cell, 400 ticks; 640 trials. The mechanism cannot change behaviour before two complete winters (160 ticks here).

This is an example of the [Structural Informatics research grammar](../../Structural_Informatics/001%20%E2%80%94%20Structural%20Informatics%20%E2%80%94%20Origins%20and%20Working%20Grammar.md): retention of historical information is distinct from the rule that interprets that information and changes allocation decisions. The latter constitutes structural meta-information (SMI).

## Results

Each row pools both mobilisation modes and geographies (40 trials). Population-ticks includes tick zero. Other numerical columns are per-run means.

| Climate | Calendar | Arm | Survived / 40 | Population-ticks | Births | Final population | Expired stock | Processing cost |
|---|---|---|---:|---:|---:|---:|---:|---:|
| moderate | unrestricted | forecast_target | 35 | 13014.02 | 261.55 | 20.65 | 8.32 | 1704.10 |
| moderate | unrestricted | risk_target | 36 | 12999.92 | 253.75 | 23.48 | 11.40 | 1916.25 |
| moderate | unrestricted | forecast_requested | 40 | 10881.30 | 151.28 | 15.00 | 10.35 | 1314.28 |
| moderate | unrestricted | risk_requested | 40 | 12955.80 | 225.12 | 20.68 | 15.80 | 1834.00 |
| moderate | seasonal | forecast_target | 40 | 12259.75 | 119.70 | 22.62 | 32.92 | 1355.53 |
| moderate | seasonal | risk_target | 40 | 12207.65 | 119.45 | 21.43 | 33.75 | 1434.60 |
| moderate | seasonal | forecast_requested | 40 | 10009.58 | 73.15 | 12.03 | 33.88 | 1126.20 |
| moderate | seasonal | risk_requested | 40 | 10873.42 | 84.65 | 15.32 | 35.85 | 1263.15 |
| severe | unrestricted | forecast_target | 7 | 6561.15 | 118.20 | 3.85 | 2.02 | 966.38 |
| severe | unrestricted | risk_target | 7 | 6511.90 | 115.95 | 3.85 | 1.73 | 975.25 |
| severe | unrestricted | forecast_requested | 13 | 5988.40 | 90.53 | 2.00 | 2.55 | 860.17 |
| severe | unrestricted | risk_requested | 13 | 7145.10 | 115.45 | 5.72 | 4.97 | 1026.20 |
| severe | seasonal | forecast_target | 40 | 10458.00 | 93.47 | 20.40 | 45.92 | 1154.33 |
| severe | seasonal | risk_target | 40 | 10543.88 | 95.42 | 20.15 | 45.23 | 1216.28 |
| severe | seasonal | forecast_requested | 37 | 8226.48 | 51.85 | 8.50 | 60.05 | 922.92 |
| severe | seasonal | risk_requested | 38 | 8789.85 | 58.98 | 11.00 | 61.12 | 1009.67 |

### Interpretation

The risk adjustment recovered population capacity in every expansion-request comparison: moderate unrestricted +19.06% population-ticks, seasonal +8.63%; severe unrestricted +19.31%, seasonal +6.85%. Survival was unchanged in three and improved by one of forty runs in severe seasonal (37 to 38). Severe seasonal final population increased 8.50 to 11.00; moderate seasonal 12.03 to 15.32. Reproductive outcomes improved relative to V036, but notably do not uniformly recover the V035 fixed-target/requested arm's outcomes.

Target-only risk adjustments had little influence on population-ticks (from −0.75% to +0.82%), and survival was unchanged except for moderate unrestricted (35 to 36). Final population increased in moderate unrestricted but fell slightly under both seasonal target-only comparisons. No universal benefit from additional conservatism.

Preservation processing expenditure increased in all comparisons: comparing V036 to V037 seasonal expansion-request arms, moderate 1126.20 to 1263.15 (+12.16%), severe 922.92 to 1009.67 (+9.40%). Cost and population may co-vary, so these are total resource expenditures, not measures of marginal efficiency. Severe seasonal target-only preserved 40/40 at 1216.28 processing cost, still below V035 fixed-target mean 1357.65.

The new rule was actually applied: severe seasonal risk_requested raised the target in 90.78 of 1171.90 mean eligible checks and enabled 93.60 extra candidate net allocation units relative to the most recent gap at the same state; moderate seasonal 89.97/1806.78 and 152.32 units. These counts measure state-local actions; they are not counterfactual cost or survival estimates. They suggest interaction effects between risk-sensitive preservation, population and reproduction, rather than a unique identified cause.

The larger of two observed gaps is a heuristic, not a probability estimate or explicit quantified uncertainty. Endogenous harvest reflects population, depletion, resource accessibility, stock consumption and decisions. Periodic climate remains fixed, and future weather anomalies or shocks were not tested. The cost of information collection remains idealised. Survival comparisons are descriptive over ten matched seeds per cell; small differences may not be robust.

## Validation and provenance

221 unit tests passed. 640 trials completed with per-tick conservation and source accounting, 320 exact V036 control population trajectory and common sampled-field regressions, and 320 adaptive checks through tick 160 (second winter ends). Matched founders and pulse schedules verified. Source, all-seed trajectories, per-run summary, seasonal windows, contrasts, paired deltas, and 300-tick replay retained. Mocked DOM/canvas replay-control checks passed (no manual browser review). Prior versions unchanged.

Next: compare fixed, single-winter and adverse-memory policies under irregular but externally matched winter severity/duration or black-swan resource scarcity. Hold resource inputs identical across arms and make future severity inaccessible to forecasts. Evaluate recovery, continuity, and resource overhead; do not retune V037.
