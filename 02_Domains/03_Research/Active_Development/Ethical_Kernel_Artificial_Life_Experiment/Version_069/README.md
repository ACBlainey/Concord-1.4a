# V069 — Repeated expeditions and earned verification capacity
22 December 2026. Ethical Kernel Artificial Life Experiment.
Parent V068 (9ac1f33e485bd5a0ae58ff2ba4415ea1c7842092); preregistration commit 51f3dc7705594ab010dd8f072df50cf6238b6139.

## Research question
The Concord's initial hypothesis predicts a survival and developmental advantage from ethical interoperability. V068 showed that cooperation can change the viability of distant resource acquisition, but isolated episodes cannot demonstrate accumulation. V069 tests persistent cohorts, contribution from realized surplus and recurring expenditure on shared verification. All populations start with exactly equal personal wealth (fresh mean24.82 per founder), zero collective capital and matched resource opportunities. No bonus for ethical status. The common fund cannot borrow against hoped-for returns. The comparative arms are operational mechanisms, not labels for intrinsically ethical or unethical individuals. This is a controlled founder-cohort experiment, not a generational ecology or inter-civilisation competition.

## Verification
252 contexts, 64 matched fresh seed trajectories/context, 16,128 trajectories and 580,608 resource cycles. Nine unit tests passed. Exact matches of nine physical metrics across all 288 V068 contexts on 16 parent fresh seeds (4,608 parent bridge replays); bridge results not counted as new trajectories. All 252 first-fresh-seed complete trajectories exactly replayed. All archived trajectories passed vectorized resource conservation, death, shared fund, and affordability invariants. The three NPZ archives contain raw per-cycle outcomes, original inputs and matched environment draws; use allow_pickle=False. Cycle mechanics also assert stock, travel/harvest balance and no double death during each simulated cycle. Source and protocol preserve V068 prior versions unchanged.

## Result 1 — survival and wealth across repeated opportunities
Primary context: mixed distance2/8/16, 30% initial source error rate, maintenance2 per alive founder/cycle, no external depletion, 64 paired seeds. End wealth includes personal plus common fund, normalized per ORIGINAL founder, not survivors. Each cohort contains 120 founders initially.

| Policy | End survival % | Trip deaths % of original founders | End wealth/founder | Personal/founder | Common fund/founder |
|---|---:|---:|---:|---:|---:|
| Initial-only (no feedback) | 19.06 | 38.39 | 35.16 | 35.16 | 0 |
| All truthful feedback | 44.97 | 8.95 | 62.32 | 62.32 | 0 |
| Feedback + claims ledger | 45.94 | 8.12 | 62.78 | 62.78 | 0 |
| Ledger + passive fund | 41.99 | 9.27 | 64.56 | 43.89 | 20.67 |
| Ledger + reinvest at D>=8 | 53.87 | 3.27 | 76.74 | 58.04 | 18.70 |
| Ledger + reinvest always | 53.92 | 3.23 | 76.51 | 58.18 | 18.34 |
| Ledger + reinvest at D>=8, 4x fee | 51.63 | 4.88 | 64.02 | 56.94 | 7.07 |

Reinvest_far vs ledger +7.930 percentage points survival (paired seed bootstrap 95% interval 6.562..9.245) and +13.968 wealth/founder (11.908..15.978). Against passive reserve control, +11.875pp (10.390..13.295), +12.181 wealth (10.177..14.121). Unlike mere pooling, deploying earned reserve produces a further survival and wealth advantage in this context. Compared with ledger, invest_far has less personal wealth per original founder despite greater total wealth and survival (58.04 vs 62.78); joint resources cannot be assumed accessible for personal consumption. Voluntary contributions are a modeled rule and not a recommendation for a mandatory rate. 
Timing, wealth/founder total:
| End cycle | Initial-only | Feedback | Ledger | Passive | Reinvest_far |
|---:|---:|---:|---:|---:|---:|
| 0 | 24.82 | 24.82 | 24.82 | 24.82 | 24.82 |
| 12 | 17.81 | 30.89 | 31.38 | 31.52 | 35.92 |
| 24 | 26.50 | 45.81 | 46.22 | 47.06 | 57.01 |
| 36 | 35.16 | 62.32 | 62.78 | 64.56 | 76.74 |

Invest_far has first funded scout mean cycle3.52 conditional on funding; all 64 seeds eventually fund. Mean 92.97% of D16 opportunities supported. Reinvest_far compared with ledger generates 104.44 vs 82.48 cumulative actual-positive-net D16 trips (per group), and D16 net contribution (harvest less traveller travel and scout fee, before maintenance) rises from +1.09 to +9.79 per original founder. Initial-only D16 net contribution -12.55. The 12-cycle wealth increments in reinvest_far are +11.10, +21.09, +19.74; the gap over ledger grows, but growth is not proven exponential and does not monotonically accelerate. At cycle36 survival is still declining. No reproduction occurs, opportunity stream is externally bounded. No cumulative or universal take-off established.

## Result 2 — amplitude and scope
Same primary conditions except scope:
| Scope | Initial-only survival / wealth | Ledger survival / wealth | Invest_far survival / wealth |
|---|---:|---:|---:|
| Local D2 | 43.93% / 110.39 | 71.35% / 134.75 | 69.71% / 135.13 |
| Mixed D2/8/16 | 19.06% / 35.16 | 45.94% / 62.78 | 53.87% / 76.74 |
| Distant D16 | 1.67% / 1.38 | 10.81% / 7.33 | 15.86% / 9.04 |

In local-only, invest_far never spends; stress of the pooling rule leads to slightly reduced survival despite slightly higher wealth. Shared feedback still benefits local groups considerably. In distant-only, cheap reinvestment is protective but wealth falls well below initial mean and 84.14% of founders die; mean funded opportunities 45.62%, 96.88% of seeds ever fund. Expensive scout fee cuts funded fraction to 8.07%, mean final survival9.32% (worse than ledger10.81%), wealth5.96. Benefits are bounded by actual resource availability, affordability, maintenance and time. The mixed scope can use profitable nearer opportunities to finance verification of distant ones, but note mixed-vs-distant comparison varies distance distribution, not a direct causal attribution to local cross-subsidy alone; need specific ablation of source-tagged reserve contributions.

## Result 3 — integrity changes the value of independent verification
Mixed, maintenance2, external loss0:
| Error rate | Ledger final survival | Reinvest_far final survival | Ledger wealth | Reinvest_far wealth | Ledger distant net | Reinvest_far distant net |
|---|---:|---:|---:|---:|---:|---:|
| 0% | 58.44% | 56.20% | 80.84 | 76.69 | 14.61 | 11.41 |
| 30% | 45.94% | 53.87% | 62.78 | 76.74 | 1.09 | 9.79 |
| 60% | 34.54% | 51.05% | 47.52 | 75.72 | -8.67 | 8.25 |

The simple fixed-distance scout rule is inefficient when reports are reliably true. At 60% error rate, it turns aggregate D16 losses into gains, and attenuates the survival effect of wrong initial reports. Error rate is an exogenous known experimental factor, not dishonesty psychology. No policy can see whether the current report is wrong. With external depletion8, mixed 30% error and maintenance2, invest_far still adds +7.76pp survival and +11.26 wealth over ledger; at zero error it loses 3.61pp and 6.56 wealth. Higher fee and idle common reserves do not guarantee benefit. Appropriate next study: adaptive verification trigger accounting for inferred source reliability, accepted uncertainty, opportunity stakes, remaining reserve and observed environmental turnover.

## Interpretation and boundaries
Evidence supports hypothesized mechanisms of ethical interoperability (truthful reports, voluntary commitment visibility, collectively funded inquiry) and cumulative developmental advantage in specified conditions. It does not show that all ethical civilisations outlast all others, prove real-world cause or prove sustained exponential growth. Two pools do not imply equal access; resources kept in a common fund are not individual survival energy. The safe scout is idealized; there is no structural operating cost for ordinary feedback/ledger, no selective lying in subsequent messages, no communication outage, no physical maximum personal carrying reserve, no inter-cycle storage spoilage or local survival supply beyond acquired resources and initial holdings, no reproduction, no time opportunity cost except physical depletion and fixed round duration. Initial-only receives a common external assertion (not wholly informationally isolated); feedback policy still begins with imperfect initial reports. Outcomes sensitive to deliberately artificial stock distributions and error rates. Later test full ecological reproduction, accumulated reserve access and protection, selective verification and opportunity choice, endogenous growing operating envelope and long-time divergence, rather than assigning compound growth by fiat.

## Reproduction
Python 3 with NumPy. Run python -m unittest discover -v; python bridge069.py (with V068 archives in sibling v068); python model069.py; python analyse069.py. Complete seed trajectories in results_{local,mixed,distant}.npz; inputs, capacity, u, orders, mixed_distance, metadata fields, results array. outcomes069.csv and curves069.csv per-context results; bootstrap069.csv paired seed-cluster percentile intervals (2000 resamples; no multiplicity correction); exact tests and bridge logs. No raw chats published. Parent reference code copied unchanged. 
