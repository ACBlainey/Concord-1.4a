# Version 016 — Forward-looking evaluation of a journey
Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026 · 0.16.0

Continues [Version 015](../Version_015/README.md). V015 tested persistence of a selected objective while leaving its initial decision reactive; it produced mixed, small effects. The author identified the potential compounding of information, planning, group cooperation and later civilisation-scale specialisation and cultivation. This experiment isolates forward-looking individual choice, not group behaviour. See [PROTOCOL.md](PROTOCOL.md) for the pre-execution parameters.

An uncommitted organism compares the estimated gross harvest of nearby foraging over eight actions against a feasible journey of two to seven steps, retaining V015's low-energy, stale, blocked, empty-destination and time-limit abandonments. It uses direct sensed food for the first step, credits unknown intervening steps zero, discounts old information at projected arrival, credits a raw destination once and projects repeated distinct-cell opportunities within a reported region (no repeated-cell or renewal credit). Staying nearby is projected from available local stocks and recent own regional estimates. Gross differences have a common eight-action metabolism cost. A greater-than-two advantage is required; the organism would otherwise just move reactively without starting a persistent goal. No preferential resource allocation or insight into hidden renewal. The horizon and thresholds are deliberately exploratory; not tuned to outcomes. Regional observations may not represent all cells and the centre may be empty; post-arrival harvesting is projected but not enforced. This is a simple forecast comparison and goal-selection rule rather than simulation of future world state or optimal planning.

480 new simulations, fixed scarce environment, fine and broad geography, range 12, independent/sharing material strategy, all six information treatments, seeds 1–20, 500 ticks. Match directly against 480 V015 persistent planners and contextualize against corresponding 480 V014 reactive runs. 24 disabled-forward regression runs retain V015 persistence. Primary population-ticks; survival, harvest, geography and founder outcomes, communication cost and plan outcomes secondary. Forward telemetry counts candidate evaluations, actual selections, remote/region origins, initial destination distances and projected gross returns (not realized returns). No causal benefit can be attributed to the projected advantage alone. Plans end at arrival; the model does not track the subsequent forecast horizon of each plan or compare realized harvest with predicted harvest across the same interval. Local counterfactual override remains relative to V014 reactive choice, not a full V015 counterfactual.

## Reproduction

Python standard library only. `python -m unittest test_model -q` (98 tests). Example: `python compare.py --baseline-root ../Version_015 --landscape fixed --regime scarce --scale broad --reach 12 --strategy sharing --out rerun`. Each batch verifies accounting, occupancy and plan conservation at every tick and compares founder starts to the archive; first-seed regression per treatment checks full population trajectories and common sampled metrics. `python analyse.py --baseline-root ../Version_015 --reactive-root ../Version_014` regenerates planning and communication contrasts and interaction estimates. Seven result files per batch retain aggregates, summaries, compressed sampled histories, compressed per-tick population trajectories, compressed founder outcomes, paired deltas and manifests with baseline hashes. Replay: broad, range 12, scarce, sharing, regional costly, seed 1, forward enabled, 300 ticks. Extract `example_replay/replay.html.gz` and open offline, or regenerate using `python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out rerun_replay --verify`. Replay controls tested with mocked DOM/canvas, not a live browser.

## Results

All 480 forward-evaluation populations survived, as did all 480 persistent and 480 reactive matched archive controls. All 24 disabled-forward regression runs reproduced the V015 trajectories and common sampled fields. No horizon survival separation.

### Forward evaluation minus persistent planning: population-ticks (%)

| Geography | Material | Personal | Free raw | Costly raw | Free regional | Costly regional | Costly sham |
|---|---|---:|---:|---:|---:|---:|---:|
| fine | independent | +2.25% | +2.18% | +3.26% | +1.75% | +2.29% | +3.15% |
| fine | sharing | +1.79% | +1.12% | +2.75% | +1.98% | +1.36% | +4.12% |
| broad | independent | +0.30% | -0.01% | -0.48% | -0.18% | -0.30% | -0.15% |
| broad | sharing | -0.14% | -0.62% | -0.18% | -0.41% | -0.16% | -0.18% |

Unweighted mean within-condition percentage effects: fine +2.334% (12/12 positive, 178/240 matched seed pairs positive); broad −0.209% (1/12 positive, 101/240 pairs positive). This is a marked geography interaction, but no claim of a statistically established general effect; small patches, explicit region-bin misalignment, resource distribution and other endogenous outcomes may explain it. The mean effects across four groups by treatment were personal +1.051%, free raw +0.670%, costly raw +1.337%, free regional +0.784%, costly regional +0.798%, costly sham +1.734%. Improvement in paid sham demonstrates that improvements in the forward evaluator cannot automatically be attributed to shared knowledge.

### Information benefit by architecture

Unweighted means of condition-level percentage differences against specified comparator; direct matched difference-in-differences signs and dispersion are in the CSVs (not simply differences of averaged percentages).

| Treatment − comparator | Reactive V014 | Persistent V015 | Forward V016 |
|---|---:|---:|---:|
| Free raw − personal | +0.166% | +0.278% | −0.102% |
| Free regional − personal | +0.528% | +0.090% | −0.174% |
| Costly raw − personal | −10.292% | −9.992% | −9.751% |
| Costly regional − personal | −10.005% | −9.741% | −9.969% |
| Costly raw − costly sham | −0.293% | +0.235% | −0.152% |
| Costly regional − costly sham | +0.018% | +0.523% | −0.392% |
| Free regional − free raw | +0.367% | −0.186% | −0.072% |
| Costly regional − costly raw | +0.319% | +0.287% | −0.241% |

Forward × information interaction vs persistent, free raw vs personal mean −83.46 population-ticks (0/4 group means positive, 32/80 seed pairs positive); free regional −59.67 (1/4, 36/80); costly raw vs sham −74.08 (2/4, 36/80); costly regional vs sham −171.55 (1/4, 32/80). These findings do not support a compounding benefit of this particular forward-evaluation heuristic with communication. Neither paid communication contrast is a general test of deception or truthful ethics. See [forward_contrasts.csv](forward_contrasts.csv) (24), [information_contrasts.csv](information_contrasts.csv) (96) and [forward_information_interactions.csv](forward_information_interactions.csv) (64), with every contrast and pair dispersion.

### Behavioural mechanism

| Count | V016 (480 runs) |
|---|---:|
| Forward evaluation opportunities | 6,713,440 |
| Feasible candidates evaluated | 52,324,061 |
| Selected objectives | 1,041,317 |
| Remote-origin objectives | 43,346 |
| Regional objectives (own or remote) | 1,041,133 |
| Arrivals | 429,072 |
| Remote-origin arrivals | 8,688 |
| Aborts: observed empty | 527,241 |
| Aborts: blocked | 41,869 |
| Aborts: energy | 37,912 |
| Aborts: stale or timeout | 0 |
| Death terminations | 2,686 |
| Active at horizon | 2,537 |

Plan accounting balances. Compared with V015's 62,085 starts, the new evaluator initiates 16.77 times as many plans. 1,319,949 / 9,818,746 movement decisions (13.44%) override the one-step reactive move, versus 0.116% in V015. 1,829,484 planned steps (18.63% of decisions). Mean selected travel distance 2.38 cells; mean predicted gross return 18.58 vs local 14.46 units (difference 4.12). These projections are not measured realised returns. Arrival fraction fell from 63.35% to 41.20%, with 50.63% of new plans aborting because a directly observed destination was empty; remote-origin arrival fraction fell to 20.04% (V015 39.82%). Comparisons of arrival ratios describe changing selection, not a causal deterioration in execution of identical plans.

Nearly all selected destinations are regional (99.98%), including in personal and raw-message groups, which have identical own regional inference capacity. Only 32 remote-origin objectives in the two raw-message treatments combined, vs 43,314 in regional-message treatments. This reflects an explicitly asymmetric evidence assumption: a raw observation credits one stock, a bin estimate credits distinct potential future cells. It is therefore not a neutral test of raw versus regional planning capability. Own or remote region centres may have no food even when the region is productive, and the forecast does not ensure continued exploitation at arrival. The high empty-abort rate demonstrates a concrete limitation of the centre-based execution model; it does not establish why regional communication underperformed.

## Onward development

The new forward evaluation is useful on average in fine geography, but does not demonstrate consistent communication synergy or civilisation-scale take-off. It changes the decision process substantially while leaving biological rules fixed. Next isolate region exploitation versus point-target arrival: a regional goal should be fulfilled by reaching and exploiting the indicated area, not by a single arbitrary centre. Preserve local observation, finite travel and no resource grant; compare point and region objectives at identical forward-evaluation capability and communication costs, tracking actual harvest after arrival and objective completion. Then evaluate information reliability (truthfulness versus misleading or absent content) and later collective action, shared stores, cultivation, division of labour and economies of scale. No favourable results assumed.
