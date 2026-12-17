# Version 029 — Private storage capacity and the reserve accumulation bottleneck
Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 17 December 2026 · 0.29.0

Continues [V028](../Version_028/README.md). Protocol registered before full simulations in commit 105dceb86a500ecbb01a7cdb37dddbf6e767e4e9; the initial source-tree ref update failed, although its Git commit object was created before runs (b87f3a4bb2c5ab5584d707a86c92229d9cc6f210). 320 runs, 400 ticks, two landscapes × two climates × two mobilisation modes × two breeding policies × two capacities × 10 matched seeds. 178 tests passed; 160 exact V028 long-preservation baseline runs (every-tick population, common sampled fields), matched founders and pulse budget, conservation each tick. Both modes use truthful information, direct sharing and shared processing; individual denotes individual opportunity collection, not independent or nonsharing strategy.

Compare private capacity 12 (base) and 24 (large) with 64 extra ticks of shelf life and original cost. No extra construction or carrying cost; optimistic isolated capacity assumption. No changes to harvest, movement, station costs/throughput, reproduction, food sources, ownership or accessibility. Diagnostics count local constraints and do not influence decisions.

## Outcomes

Survival at tick 400, 20 matched seed/scale trials per cell:

| Climate | Collection | Breeding | Base | Large |
|---|---|---|---:|---:|
| Moderate | Individual | Unrestricted | 17 | 18 |
| Moderate | Joint | Unrestricted | 18 | 17 |
| Moderate | Individual | Restricted | 20 | 20 |
| Moderate | Joint | Restricted | 20 | 20 |
| Severe | Individual | Unrestricted | 0 | 0 |
| Severe | Joint | Unrestricted | 0 | 0 |
| Severe | Individual | Restricted | 10 | 10 |
| Severe | Joint | Restricted | 12 | 10 |

Pooled across collection modes (40 trials each):

| Climate | Breeding | Capacity | Final survivors | First winter survivors | Mean population-ticks | Summer-end stock/person |
|---|---|---:|---:|---:|---:|---:|
| Moderate | Unrestricted | 12 | 35 | 38 | 14,647.35 | .439 |
| Moderate | Unrestricted | 24 | 35 | 38 | 14,531.33 | .451 |
| Moderate | Restricted | 12 | 40 | 40 | 13,707.65 | .671 |
| Moderate | Restricted | 24 | 40 | 40 | 13,702.60 | .693 |
| Severe | Unrestricted | 12 | 0 | 3 | 5,802.35 | .439 |
| Severe | Unrestricted | 24 | 0 | 1 | 5,803.43 | .443 |
| Severe | Restricted | 12 | 22 | 40 | 8,386.65 | .678 |
| Severe | Restricted | 24 | 20 | 40 | 7,830.57 | .682 |

No consistent survival improvement; severe restricted population-ticks decline 6.6%. Moderate restricted first summer aggregate stock increases 48.875 to 51.025, severe restricted 64.05 to 65.0; no substantial new reserve accumulation. Mean full-horizon preserved food consumed moderate restricted 97.05 vs 103.675, severe restricted 82.5 vs 81.725. Full-horizon results include extinct populations. Local trajectories diverge after capacity affects a decision: subsequent population and opportunity access may differ even at equal exogenous supply. No post hoc tuning.

## The accumulation funnel
Counts summed across 40 runs per row over the full horizon, not independent observations.

| Climate | Breeding | Capacity | Harvest turns | Positive opportunity harvests | Eligible deposits (>=2 harvest units) | Successful deposits | Capacity bound | Affordability bound | Facility bound |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Moderate | Unrestricted | 12 | 567148 | 4313 | 4312 | 4067 | 103 | 355 | 90 |
| Moderate | Unrestricted | 24 | 562675 | 4232 | 4231 | 4062 | 4 | 371 | 96 |
| Moderate | Restricted | 12 | 538702 | 4570 | 4565 | 4348 | 144 | 221 | 69 |
| Moderate | Restricted | 24 | 538466 | 4584 | 4578 | 4481 | 0 | 229 | 69 |
| Severe | Unrestricted | 12 | 223948 | 1799 | 1799 | 1707 | 53 | 139 | 63 |
| Severe | Unrestricted | 24 | 223964 | 1783 | 1783 | 1732 | 0 | 154 | 68 |
| Severe | Restricted | 12 | 329005 | 2238 | 2238 | 2118 | 71 | 152 | 55 |
| Severe | Restricted | 24 | 307086 | 2089 | 2089 | 2033 | 0 | 147 | 53 |

A bound indicates that the constraint is tied at the minimum below potential two-unit deposit limit, even on partly successful attempts. Bound counts can overlap; not all are total refusals. Counterfactual units blocked by removing capacity alone, all other bounds unchanged, severe restricted base 127 (3.175 per run, 2.84% of 4476 eligible potential units); affordability alone 204 (5.1/run). Moderate restricted base capacity blocked 275 and affordability 305. If two constraints tie, removing either alone may yield no gain. Rare opportunity harvest is a restriction of the current model policy, not evidence that all other turns are potentially convertible into food reserves. Deposit eligibility receives already harvested food; no separate harvesting or energy creation.

| Climate | Breeding | Capacity | Full-store agent-ticks | Living agent-ticks | Full proportion | Max observed inventory |
|---|---|---:|---:|---:|---:|---:|
| Moderate | Unrestricted | 12 | 3334 | 583494 | .5714% | 12 |
| Moderate | Unrestricted | 24 | 16 | 578853 | .0028% | 24 |
| Moderate | Restricted | 12 | 8246 | 545906 | 1.5105% | 12 |
| Moderate | Restricted | 24 | 64 | 545704 | .0117% | 24 |
| Severe | Unrestricted | 12 | 1363 | 229694 | .5934% | 12 |
| Severe | Unrestricted | 24 | 0 | 229737 | 0% | 23 |
| Severe | Restricted | 12 | 3818 | 333066 | 1.1463% | 12 |
| Severe | Restricted | 24 | 57 | 310823 | .0183% | 24 |

Full proportion measured at end of each tick, including newborns in denominator, excludes tick zero; peak measured immediately after actual deposit (max across runs). Capacity does bind occasionally, but its elimination yields little accumulation increase. Positive opportunity harvests only 0.68% of severe restricted base harvest turns; >94% of eligible attempts result in some successful deposit. In contrast, other food, including ordinary renewable food, cannot currently be preserved. Relative bottleneck is access to deposit-eligible harvest rather than nominal capacity.

## Next experiment
Introduce the ability to preserve ordinary renewable harvest in a dedicated matched comparison, retaining the existing reserve and reproduction controls. Establish explicit ordinary-food expiry and processing cost from existing harvest energy, not additional food production. Measure source-specific deposits, actual consumption, expiry, death losses and affordability; balance the ledger. This is a qualitatively distinct mechanism: much of the accessible food is outside the preservation system entirely. Do not simultaneously introduce pooling or farming. Subsequent collective ownership/access can examine losses due to owner death once sufficient reserves exist.

A null capacity result is useful for ESCP: the original model assumption that preservation is limited to opportunity stock had excluded a potentially consequential option. The capacity comparison does not establish a civilisational threshold or demonstrate general ethical superiority.

## Reproduction
`python -m unittest discover -q`; `python compare.py --scale broad --climate moderate --out rerun --v28 ../Version_028` (adjust archive path); four scale/climate combinations; `python analyse.py` expects original folder names. Full trajectories, samples, windows, founder/pulse/group/facility/alert records and paired contrasts retained. Example 300-tick moderate, restricted breeding, capacity 24, seed 1; extract example_replay/replay.html.gz and open locally. Mocked-DOM/canvas replay control check passed (not live browser).


**Archive location:** The full source, tests, data and replay are preserved in the [research-v029-results branch](https://github.com/ACBlainey/Concord-1.4a/tree/research-v029-results/02_Domains/03_Research/Active_Development/Ethical_Kernel_Artificial_Life_Experiment/Version_029), commit `08f3c3cd098e65938766a80c53a1e312d7fc651b`. The connector rejected direct main ref updates and PR creation; this report is placed on main separately. Merge the results branch when available, retaining this location note if appropriate.
