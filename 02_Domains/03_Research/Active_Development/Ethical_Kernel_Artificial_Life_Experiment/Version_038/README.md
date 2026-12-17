# Version 038 — Unpredictable winter severity and reserve-planning resilience

Concord Ethical Kernel Artificial Life Experiment. See [registered protocol](PROTOCOL.md).

V037 demonstrated a population benefit from retaining adverse experience when combined with expansion-demand signals under regular seasons. V038 tests fixed, latest-winter and two-winter adverse-memory allocation in variable weather.

All simulations have the original moderate first winter, then two mild and two harsh winters in a seeded random order. Summer remains unchanged. Mild winter has .08 nominal renewal and 40 units per opportunity pulse; harsh has no new supply (existing food and stores remain). The five-year total opportunity input is exactly 2,000 units per run; mean nominal renewal remains .08. Actual successful renewal depends on depletion and carrying capacity. Each seed uses the same external weather sequence, random environmental streams and pulse locations across all architectures and landscapes; no policy is given information about future weather. Four-year balanced blocks are a deliberate experimental constraint, not a natural climate process. The severe baseline is not included because its winter input is already zero.

Six arms, two landscapes, two mobilisation modes, two reproductive calendars, ten seeds: 480 trials over 400 ticks. Archive comparisons use V035 target/requested fixed allocation and V037 forecast/risk arms (forecast arms exactly reproduce V036). Within the variable environment, policies differ only by the reserve allocation mechanism and the pre-existing expansion/birth gate coupling. The variable environment is the sole change from each archived corresponding arm.

## Results

Each row pools both landscapes and mobilisation modes (40 runs). Population-ticks include the initial population.

| Calendar | Policy | Variable survived /40 | Regular survived /40 | Variable population-ticks | Regular population-ticks | Final population | Births | Processing cost | Expired stock |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| unrestricted | target | 24 | 36 | 11442.62 | 12814.98 | 15.47 | 215.47 | 1752.40 | 10.10 |
| unrestricted | forecast_target | 28 | 35 | 11725.75 | 13014.02 | 17.62 | 230.90 | 1554.92 | 8.45 |
| unrestricted | risk_target | 25 | 36 | 11502.70 | 12999.92 | 15.28 | 219.38 | 1696.12 | 10.38 |
| unrestricted | requested | 36 | 40 | 12444.30 | 13673.98 | 19.70 | 231.95 | 1909.83 | 14.90 |
| unrestricted | forecast_requested | 39 | 40 | 10719.35 | 10881.30 | 14.28 | 156.75 | 1335.12 | 13.90 |
| unrestricted | risk_requested | 36 | 40 | 12037.70 | 12955.80 | 19.85 | 212.95 | 1744.78 | 13.07 |
| seasonal | target | 39 | 40 | 11523.67 | 12075.55 | 16.82 | 113.33 | 1543.25 | 38.55 |
| seasonal | forecast_target | 40 | 40 | 11605.77 | 12259.75 | 17.45 | 112.47 | 1321.08 | 33.58 |
| seasonal | risk_target | 39 | 40 | 11567.67 | 12207.65 | 17.38 | 112.92 | 1398.30 | 36.70 |
| seasonal | requested | 40 | 40 | 10734.92 | 11281.33 | 14.78 | 86.42 | 1393.85 | 39.15 |
| seasonal | forecast_requested | 40 | 40 | 9737.38 | 10009.58 | 10.05 | 70.12 | 1111.95 | 35.25 |
| seasonal | risk_requested | 40 | 40 | 10458.02 | 10873.42 | 12.12 | 80.70 | 1250.55 | 36.05 |

### Harsh winter outcomes

80 scheduled harsh windows per row. Retention is the mean end/start population ratio among those starting alive (not an individual survival proportion; births possible).

| Calendar | Policy | Living at start | Living at end | Conditional retention |
|---|---|---:|---:|---:|
| unrestricted | target | 64 | 62 | 0.671 |
| unrestricted | forecast_target | 66 | 65 | 0.730 |
| unrestricted | risk_target | 64 | 63 | 0.762 |
| unrestricted | requested | 78 | 76 | 0.852 |
| unrestricted | forecast_requested | 79 | 79 | 1.047 |
| unrestricted | risk_requested | 78 | 76 | 0.867 |
| seasonal | target | 79 | 79 | 0.733 |
| seasonal | forecast_target | 80 | 80 | 0.774 |
| seasonal | risk_target | 80 | 79 | 0.737 |
| seasonal | requested | 80 | 80 | 0.851 |
| seasonal | forecast_requested | 80 | 80 | 0.922 |
| seasonal | risk_requested | 80 | 80 | 0.873 |

## Interpretation

- Despite matched mean nominal supply, variable climate reduced cumulative population-ticks in every arm relative to its archived regular-weather equivalent. The magnitude varied: unrestricted fixed target 12,815 to 11,443; unrestricted forecast_requested 10,881 to 10,719 (−1.5%). Timing of resources matters independently of mean nominal input, though successful renewal is endogenous.
- With unrestricted reproduction, forecast_requested achieves 39/40 survival against 36/40 fixed and 36/40 risk_requested. Its population-ticks (10,719) are lower than fixed (12,444) or risk-sensitive (12,038), and its total preservation cost lower (1,335 vs 1,910 or 1,745). This is a trade-off, not evidence that lower growth causes survival or that costs per unit of capacity fell proportionally. Forecast_requested had all 79 harsh winters starting alive also ending alive. Its mean population retention exceeds 1 because births are possible. Risk_requested had 76 of 78 and fixed_requested 76 of 78.
- Seasonal reproduction brings every expansion-request configuration to 40/40, including all 80 harsh windows and all 60 scheduled post-harsh summers starting and ending alive. Risk_requested recovers +7.4% cumulative population-ticks relative to forecast_requested (10,458 vs 9,737), with intermediate cost (1,251 vs 1,112 latest and 1,394 fixed). Fixed remains highest cumulative capacity (10,735). The relative value of risk sensitivity depends on whether the objective is continuation, population, expenditure or recovery.
- Risk-sensitive target-only does not consistently improve performance: unrestricted survival 25/40 versus 28/40 latest and 24/40 fixed; seasonal 39/40 versus 40/40 latest and 39/40 fixed. No tuning or suppression of adverse findings.
- Post-harsh recovery: unrestricted forecast_requested preserves all 60 scheduled following summers, versus 56/60 in fixed and risk variants; average ending populations 16.83, 19.45 and 18.55, respectively. Seasonal variants all preserve 60/60, with 11.48, 15.92 and 14.60 mean final populations. These are window outcomes rather than independent trials.
- The same input schedule is used across policies; as in earlier versions, agents do not share hidden climate information, and previous harvest is endogenous. The adverse-memory rule can still lag a harsher-than-observed winter and is not a calibrated predictive risk estimate. Ten seed permutations cover five of six possible balanced winter orders (not equally represented), so no general statistical claim is warranted. Actual realised renewal, foraging and storage vary with population and policy. The experiment does not model unpredictable durations, multi-year beyond-history shocks, or food distribution guarantees.

Structural Informatics implication: a locally rational demand signal and a locally rational risk policy interact with population dynamics and may create different collective outcomes under unforeseen variation. Architectural evaluation requires a multidimensional objective and explicit trade-offs, not survival alone.

## Validation and provenance

225 Python unit tests passed, 480 simulations completed with per-tick conservation and source accounting; all 480 first-year trajectories and shared sampled fields matched the corresponding archived regular-weather arm. Matched weather sequences, founder signatures, pulse locations and input amounts verified; per-seed weather sequences checked across all four batches. The replay completed 300 ticks; mocked DOM/canvas controls initially expected the regular 4% renewal at tick 155, but V038 seed 1 has a mild winter there (8%). Updated the replay smoke test to assert both the ordinary and mild winter; it passed. No comparative model or trial was changed. No manual browser review. The raw matched outcomes, paired differences, seasonal windows, post-harsh summer and regular-versus-variable comparisons and replay are retained here. Prior versions and registered protocol remain unchanged.

Suggested next: isolate reserve adequacy for adverse conditions from individual expansion demand. A separate protected contingency floor or forecast-error correction may avoid forcing a single stock target to serve both survival and growth. Test each separately with matched variability, no future-condition access and no retuning.
