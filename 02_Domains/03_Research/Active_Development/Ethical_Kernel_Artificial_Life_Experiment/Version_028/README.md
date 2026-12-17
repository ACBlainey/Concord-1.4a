# Version 028 — Preservation longevity under recurring scarcity
Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 17 December 2026 · 0.28.0

Continues [Version 027](../Version_027/README.md). [Protocol](PROTOCOL.md) and source committed before full trials (97e6c11c5d5a190773dd07f40c6e7c056c2215f4). 480 simulations (two landscape scales × ten matched seeds × moderate/severe × individual/joint collection × unrestricted/early summer breeding × three preservation modes). 400 ticks each, five annual cycles. 173 software tests passed; 160 exact short-arm regressions against V027 (population every tick, common sampled fields every 20 ticks), matched founders, cache centers and nominal annual opportunity input, stock and energy conservation each tick. Same ecological supply, body energy, private storage capacity 12, facility throughput 8, sharing strategy and reactive allocation. No anticipatory planning in this comparison. Individual collection does not imply independent strategy: both modes retain sharing, reporting and shared processing infrastructure.

Short = 24 additional ticks beyond natural expiry, V027 costs. Long = 64 additional ticks, equal processing cost per action. Long-cost = 64 additional ticks with an additional dissipative energy unit per successful deposit (not a reimbursement). No capacity change. Duration at fixed costs and marginal fee at fixed duration each independently compared. The zero-increment-cost arm is an optimistic technical assumption, not a claim about real processing improvements. No short-cost cell; cannot estimate full duration × cost interaction. Chosen 64-tick extension can bridge a 40-tick winter for late summer harvests, but not necessarily early harvests.

## Survival
Number of populations alive at tick 400, each cell 20 matched seed/scale runs:

| Climate | Collection | Breeding | Short | Long | Long-cost |
|---|---|---|---:|---:|---:|
| Moderate | Individual | Unrestricted | 16 | 17 | 18 |
| Moderate | Joint | Unrestricted | 17 | 18 | 17 |
| Moderate | Individual | Restricted | 19 | 20 | 20 |
| Moderate | Joint | Restricted | 20 | 20 | 20 |
| Severe | Individual | Unrestricted | 0 | 0 | 0 |
| Severe | Joint | Unrestricted | 0 | 0 | 0 |
| Severe | Individual | Restricted | 13 | 10 | 8 |
| Severe | Joint | Restricted | 12 | 12 | 14 |

Pooled across collection modes (40 runs per cell):

| Climate | Breeding | Preservation | Survived | First winter survived | Mean population-ticks |
|---|---|---|---:|---:|---:|
| Moderate | Unrestricted | Short | 33 | 38 | 14,194.3 |
| Moderate | Unrestricted | Long | 35 | 38 | 14,647.35 |
| Moderate | Unrestricted | Long-cost | 35 | 38 | 14,739.925 |
| Moderate | Restricted | Short | 39 | 40 | 13,603.8 |
| Moderate | Restricted | Long | 40 | 40 | 13,707.65 |
| Moderate | Restricted | Long-cost | 40 | 40 | 13,399.6 |
| Severe | Unrestricted | Short | 0 | 1 | 5,786.825 |
| Severe | Unrestricted | Long | 0 | 3 | 5,802.35 |
| Severe | Unrestricted | Long-cost | 0 | 4 | 5,779.725 |
| Severe | Restricted | Short | 25 | 40 | 8,685.35 |
| Severe | Restricted | Long | 22 | 40 | 8,386.65 |
| Severe | Restricted | Long-cost | 22 | 40 | 8,781.3 |

Longer preservation offers modest moderate-season survival gains but no sustained severe-season gain. Severe restricted survival falls 62.5% to 55% in both long arms. Under severe restricted breeding and costly long preservation, joint collection shows 14/20 survival versus individual 8/20, a potentially interesting context-dependent difference; not a consistent result across arms (short 12/20 joint vs 13/20 individual) nor a statistical claim of superiority. Joint restricted population-ticks improve with long shelf life from 8406 to 9287, and long-cost to 9326; individual falls from 8965 to 7486 with long, 8236 long-cost. Do not infer definitive causal mediation from these small samples.

## Food utilisation, processing and losses
Population totals averaged over 40 matched runs per row, full 400 ticks. Expiry and owner-death losses are distinct. All extinct runs included, not only survivors.

| Climate | Breeding | Preservation | Deposited | Consumed | Expired | Lost at death | Processing cost |
|---|---|---|---:|---:|---:|---:|---:|
| Moderate | Unrestricted | Short | 192.4 | 111.9 | 71.55 | 4.7 | 63.3 |
| Moderate | Unrestricted | Long | 195.875 | 169.175 | 8.525 | 11.225 | 64.8 |
| Moderate | Unrestricted | Long-cost | 170.275 | 143.075 | 7.2 | 13.575 | 153.3 |
| Moderate | Restricted | Short | 202.275 | 59.5 | 112.65 | 23.875 | 65.85 |
| Moderate | Restricted | Long | 211.975 | 97.05 | 39.7 | 52.725 | 68.5 |
| Moderate | Restricted | Long-cost | 180.025 | 94.7 | 29.55 | 38.95 | 156.0 |
| Severe | Unrestricted | Short | 81.475 | 55.0 | 26.475 | 0 | 23.75 |
| Severe | Unrestricted | Long | 81.325 | 81.325 | 0 | 0 | 23.75 |
| Severe | Unrestricted | Long-cost | 63.475 | 63.475 | 0 | 0 | 56.775 |
| Severe | Restricted | Short | 99.575 | 37.1 | 55.05 | 7.425 | 30.1 |
| Severe | Restricted | Long | 102.025 | 82.5 | 9.375 | 7.425 | 30.4 |
| Severe | Restricted | Long-cost | 90.25 | 68.775 | 7.95 | 8.625 | 78.825 |

Severe restricted long vs short: +122.4% stored food consumed, -83.0% expiry losses, similar total processing cost (30.4 vs 30.1). Long-cost reduces consumption vs long by 16.6%, and raises processing expenditure; still substantially less expiry than short. Ratios of pooled totals are descriptive, affected by population occupancy; they are not marginal energy returns from a controlled individual action. Under moderate restricted breeding, death loss increases from 23.875 to 52.725 with long; retained stock is unavailable after owner death, illustrating a possible limitation of private ownership. No group transfer or inheritance tested.

### First winter
| Climate | Breeding | Preservation | Summer-end stock | Stock per organism (mean run ratio) | Winter consumed | Winter-end stock | Winter-end population |
|---|---|---|---:|---:|---:|---:|---:|
| Moderate | Unrestricted | Short | 30.125 | .315 | 29.8 | .475 | 3.45 |
| Moderate | Unrestricted | Long | 42.325 | .439 | 48.025 | 3.725 | 3.55 |
| Moderate | Unrestricted | Long-cost | 31.925 | .334 | 37.425 | 2.175 | 3.575 |
| Moderate | Restricted | Short | 34.45 | .475 | 22.0 | 4.725 | 14.825 |
| Moderate | Restricted | Long | 48.875 | .671 | 43.15 | 15.1 | 15.35 |
| Moderate | Restricted | Long-cost | 41.975 | .572 | 44.6 | 8.825 | 14.3 |
| Severe | Unrestricted | Short | 45.125 | .331 | 36.25 | 0 | .025 |
| Severe | Unrestricted | Long | 59.925 | .439 | 59.925 | 0 | .125 |
| Severe | Unrestricted | Long-cost | 43.525 | .321 | 43.525 | 0 | .125 |
| Severe | Restricted | Short | 47.1 | .497 | 23.775 | 0 | 6.6 |
| Severe | Restricted | Long | 64.05 | .678 | 59.575 | 1.275 | 6.725 |
| Severe | Restricted | Long-cost | 54.825 | .585 | 51.175 | 1.15 | 6.475 |

Moderate winter draws can include new deposits during winter, explaining draws exceeding summer-end stock in several cells. Severe winter has zero new opportunity input; all unrestricted long-arm first-summer stock is consumed and no population survives the full horizon. Under severe restricted breeding, long adds 36% to first-summer stock per capita, but it is still only about one-third of a tick's two-unit metabolic demand on average. Storage access is heterogeneous and landscape/body-energy stock also matter. Winter end stock includes only private inventory, not retained net civilisational surplus. Longer preservation demonstrably reduces losses, but improved stock efficiency alone does not establish greater population resilience. Both availability and quantity continue to limit benefit. No single actor's actual unmet need can be inferred from population-average reserve.

## Next developmental question
Test carrying capacity and, separately, access to preserved reserves. Capacity 12 may not be binding if deposits are limited to small opportunities. Instrument the prevalence of binding capacity vs opportunity access, body-energy floor and processing charges; if the store is rarely full, greater nominal capacity cannot solve the accumulation bottleneck. Consider ordinary-food preservation as a separate later factor, and subsequently pooled or transferable stores with explicit ownership, cost and access rules. Maintain matched breeding schedules and appropriate short/long controls. No take-off demonstrated yet. The research distinguishes higher utilisation from stronger resilience; preserve failures rather than alter parameters to enforce the hypothesis.

## Reproduction
Run `python -m unittest discover -q`; `python compare.py --scale broad --climate moderate --out rerun --v27 ../Version_027` (adjust local folder path), four combinations fine/broad × moderate/severe; `python analyse.py` expects original named folders. Exact population paths, sampled series, founders, opportunities, joint events, facilities, alerts, seasonal windows and matched contrasts included. Example replay 300 ticks on moderate climate, restricted breeding, long-cost arm; extract example_replay/replay.html.gz and open locally. Recreate using `python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out example_replay --verify` (new output directory required). Node control smoke test passed with mocked DOM/canvas, not a real browser.
