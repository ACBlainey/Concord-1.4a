# Version 036 — Experiential winter forecasting and Structural Meta-Information
17 December 2026. Concord Ethical Kernel Artificial Life Experiment.

## Research question

V035 connected two otherwise individually rational mechanisms through an explicit intended-demand signal. V036 connects lived environmental experience with late-season resource allocation. Both are instances of designing information pathways between specialised functions.

**Structural Meta-Information (SMI)** is a working Concord term for information embodied in a system's architecture, relationships, rules and interoperability mechanisms, determining how its constituent intelligences can exchange information, coordinate decisions and generate collective capability. Structural Informatics is the study and design of this information; an informatic skeleton is the underlying network of interoperational relationships. This is proposed terminology, not a claim of historical priority.

Distinguish primary data (resource distribution), secondary information (derived demands, forecasts, intended plans), and structural meta-information (the processing rules, conditions and pathways by which those data and forecasts inform action). Structural information may be distributed and need not all reside in one participant. A collectively capable system need not possess phenomenal consciousness. Here the new architecture is designed, not spontaneously evolved.

## Method

See the pre-registered PROTOCOL.md. Four arms, target/requested V035 controls and forecast_target/forecast_requested adaptive arms. Across 640 five-year trials (400 ticks), each completed winter supplies the realised fresh harvest divided by start-of-tick population exposure. The expected metabolic shortfall over the next winter is bounded by the unchanged three- and six-tick buffers. The new information pathway can reduce but never increase the V035 late target. The first winter is unaffected. Early summer demand signals, reserve birth gate, rotation, resource input and capacity are unchanged. This is an observation-dependent policy, not independently validated forecasting accuracy.

## Results

Each row pools both mobilisation modes and geographies (40 trials). Population-ticks includes tick-zero population as in V035. Remaining numerical columns are per-run means.

| Climate | Calendar | Arm | Survived / 40 | Population-ticks | Births | Final population | Expired stock | Processing cost |
|---|---|---|---:|---:|---:|---:|---:|---:|
| moderate | unrestricted | target | 36 | 12814.98 | 247.15 | 22.65 | 11.57 | 1973.00 |
| moderate | unrestricted | forecast_target | 35 | 13014.02 | 261.55 | 20.65 | 8.32 | 1704.10 |
| moderate | unrestricted | requested | 40 | 13673.98 | 258.77 | 25.43 | 16.52 | 2107.38 |
| moderate | unrestricted | forecast_requested | 40 | 10881.30 | 151.28 | 15.00 | 10.35 | 1314.28 |
| moderate | seasonal | target | 40 | 12075.55 | 119.70 | 19.95 | 33.35 | 1613.25 |
| moderate | seasonal | forecast_target | 40 | 12259.75 | 119.70 | 22.62 | 32.92 | 1355.53 |
| moderate | seasonal | requested | 40 | 11281.33 | 92.78 | 18.85 | 37.80 | 1457.25 |
| moderate | seasonal | forecast_requested | 40 | 10009.58 | 73.15 | 12.03 | 33.88 | 1126.20 |
| severe | unrestricted | target | 7 | 6583.93 | 116.47 | 3.58 | 1.65 | 1013.02 |
| severe | unrestricted | forecast_target | 7 | 6561.15 | 118.20 | 3.85 | 2.02 | 966.38 |
| severe | unrestricted | requested | 12 | 7522.43 | 134.90 | 4.42 | 5.17 | 1167.12 |
| severe | unrestricted | forecast_requested | 13 | 5988.40 | 90.53 | 2.00 | 2.55 | 860.17 |
| severe | seasonal | target | 40 | 10517.02 | 96.75 | 19.27 | 45.77 | 1357.65 |
| severe | seasonal | forecast_target | 40 | 10458.00 | 93.47 | 20.40 | 45.92 | 1154.33 |
| severe | seasonal | requested | 38 | 9112.92 | 63.65 | 14.55 | 61.58 | 1124.67 |
| severe | seasonal | forecast_requested | 37 | 8226.48 | 51.85 | 8.50 | 60.05 | 922.92 |

### Interpretation

- Seasonal target-only: severe 40/40 survival in both arms, population-ticks −0.56%, final population 19.27 to 20.40, processing cost −14.98%. Moderate 40/40, population-ticks +1.53%, final population 19.95 to 22.62, processing cost −15.98%. This is a potentially useful efficiency improvement but not a uniformly beneficial effect (moderate unrestricted survival 36 to 35).
- Forecast plus expansion demand: severe unrestricted survival 12 to 13, but population-ticks −20.39%; seasonal survival 38 to 37, population-ticks −9.73%, final population 14.55 to 8.50. Moderate unrestricted and seasonal survival remains 40/40, but population-ticks decline 20.42% and 11.27% respectively. Lower costs in these arms cannot by themselves establish improved efficiency because fewer agents and births consume fewer resources.
- The information has been acted upon: in severe seasonal forecast-target, an average 2,233.7 of 2,299.4 eligible forecast checks used a reduced target, with 4,227.05 cumulative candidate net-deposit units avoided at the actual state; moderate seasonal 2,866.88 of 2,953.07 and 5,402.18 units. These are state-local counters, not estimated savings against a counterfactual trajectory.
- The learned signal is not enough to guarantee useful system-wide planning. In particular, the reserve adequacy gate evaluates prospective population using a fixed threshold whereas its supporting accumulation mechanism now varies the longer buffer. The results are consistent with interaction effects, not a demonstration of a uniquely identified causal mechanism.
- The target is bounded and never exceeds V035; this tests allocation reduction, not whether larger winter reserves could be warranted. The fresh harvest observation is endogenous: prior population, demand, accessible local resources, stock withdrawals and movement affect it. One winter's observations carry no representation of uncertainty, exceptional events or geographic heterogeneity. The full winter metabolic gap ignores other energetic outlays. Survival comparisons are descriptive over 10 matched seeds per cell, not general guarantees.

## Validation and provenance

216 unit tests passed. All 640 runs completed with per-tick conservation and source accounting, 320 exact V035 control population trajectories and shared 20-tick fields, and 320 matched first-80-tick adaptive/control checks on behaviour and shared fields. Matched founders and opportunity pulse schedules verified. Five-year results preserved in the four climate/geography batch directories, full and aggregated seasonal records, paired contrasts and all-seed trajectories. Replay verified through 300 ticks; mocked DOM/canvas controls passed (not a manual visual browser review). Prior V035 retained without modification.

Next question: distinguish expected ordinary harvest from the uncertainty of the future observation, including adverse-tail conditions and anticipated reproduction. A risk-sensitive reserve planner could retain the demonstrated cost benefit while protecting against overoptimistic forecasts. This requires a separately registered comparison; do not retroactively retune V036.
