# Version 020 — Voluntary local coordination and complementary foraging
Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 17 December 2026 · 0.20.0

Continues [Version 019](../Version_019/README.md); also uses V017 matched faithful communication controls. See [PROTOCOL.md](PROTOCOL.md) for fixed pre-execution design. Local adjacent foragers can mutually consent to a four-tick agreement in a common 4x4 region; a deterministic contact order chooses among eligible partners. Each has at least two personally observed viable cells, energy >=10 and no conflicting plan. One energy paid by each at formation, no new food or extra harvest capacity. Existing direct sharing and transmission costs unchanged. Both agreement modes receive the same local offer/acceptance and assign complementary halves based on relative starting positions, not stock. Handshake has no preference; sectors can steer a local immediate or in-region plan action toward the assigned half if expected immediate intake is at least metabolism and within one energy of the original choice. All legal movement constraints remain, and participants may leave, decline, pursue remote plans, or terminate. No mandatory adherence or continued messages; preference is voluntary in the limited sense of a common explicit acceptance policy and nonbinding movement priority, not emergent intent or moral reasoning.

Existing plan-override telemetry records the V019 pre-sector movement comparison; new group_overrides records the actual sector intervention separately. group_actions counts actions while an agreement exists at harvest time, including departure; group_local_actions excludes actions outside the shared bin; group_overlap counts a visit to a cell previously visited by the partner during that same agreement (repeated cross-visits counted separately). group_unique is the number of distinct pair-cell visits per agreement. Footprints, costs and harvesting counts are observer telemetry, not information available for decision-making. Plan and biology invariants checked each tick, including separate coordination energy expenditure from the body-energy ledger. No hard partitions or simulated coordination computational cost.

320 new simulations, four modes (faithful handshake/sectors, mixed + pooled calibration handshake/sectors), fixed scarce fine/broad, independent/direct sharing, reach12, 20 matched seeds and 500 ticks; compare archived V017 regional_costly and V019 mixed_pooled, plus direct matched sector-vs-handshake contrasts. Eight first-seed exact regression trajectories and all shared sampled metrics with coordination disabled, matched founder signatures. This is the first simple collective action policy, not a general collective intelligence or farming model. No results from other scales, dynamic geography, conditions of extreme scarcity, pooled reserves, different group sizes, different durations or coordination costs.

## Reproduction

Python standard library. `python -m unittest test_model -q` (127 tests).
Example: `python compare.py --v17 ../Version_017 --v19 ../Version_019 --scale broad --strategy sharing --out rerun`. Each stratum retains exact population trajectories, sampled time series, founder outcomes, summary, paired differences, aggregate and archive hashes. `python analyse.py` regenerates pooled stratum and paired tables. Sample replay: mixed pooled calibrated sharing, broad, seed1, 300 ticks. Extract `example_replay/replay.html.gz`; recreate with `python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out rerun_replay --verify`. Replay UI controls tested with mocked DOM/canvas, not actual browser; no visual rendering of individual pair relationships or role assignments.

## Results

All 320 new populations survived the 500-tick horizon; the reference cohorts also survived. Eight exact regression checks passed, all 127 tests passed, and all matched founding signatures agreed. 24 stratum-level contrasts and 480 seed-matched differences retained. Percentage changes below are arithmetic means of four equally sized stratum-specific percentages, not ratios calculated after pooling.

| Mode | Comparator | Mean population-ticks | Change | Positive / negative pairs |
|---|---|---:|---:|---:|
| Faithful handshake | V017 faithful paid | 19,258.49 | −1.935% | 13 / 67 |
| Faithful sectors | V017 faithful paid | 19,340.15 | −1.502% | 19 / 61 |
| Mixed pooled handshake | V019 mixed pooled | 19,250.03 | −2.424% | 13 / 67 |
| Mixed pooled sectors | V019 mixed pooled | 19,301.25 | −2.157% | 12 / 67 (1 tie) |
| Faithful sectors | Faithful handshake | 19,340.15 | +0.441% | 46 / 34 |
| Mixed pooled sectors | Mixed pooled handshake | 19,301.25 | +0.275% | 39 / 41 |

| Metric per 500-tick run | Faithful handshake | Faithful sectors | Mixed handshake | Mixed sectors |
|---|---:|---:|---:|---:|
| Pairs formed | 326.33 | 322.00 | 325.41 | 325.73 |
| Negotiation energy | 652.65 | 644.00 | 650.83 | 651.45 |
| Mean ended-group duration (ticks) | 2.43 | 2.47 | 2.40 | 2.45 |
| Participant actions as fraction of movement | 9.96% | 9.89% | 9.87% | 9.98% |
| Sector overrides | 0 | 127.59 | 0 | 133.19 |
| Cross-visit fraction of local group actions | 2.62% | 1.73% | 2.57% | 1.65% |
| Distinct pair-cell visits / local group actions | 84.25% | 85.25% | 84.21% | 85.33% |
| Harvest per local group action | 3.134 | 3.133 | 3.128 | 3.146 |
| Total harvest | 42,882.94 | 43,072.48 | 42,894.58 | 42,989.55 |

Ratios are means of pooled within-stratum ratios, equally weighted across the four strata. The cross-visit fraction decreased approximately 34% (faithful) and 36% (mixed) relative to respective handshake controls, albeit from a small absolute baseline. Mean total harvest increased by 189.54 and 94.98 energy units respectively over handshake. A greater difference in harvesting behaviour than in population performance is consistent with actual coordination occasionally reducing duplicated actions, but these are descriptive comparisons, not proof of a statistically significant effect. The mechanism affects only about 10% of movement actions and changes roughly 128–133 actions per run; most activity remains solitary. All group-enabled modes had lower mean population-ticks than their matched no-group archive. The mean 644–653 extra energy cost of negotiating approximately 322–326 short agreements is important; the comparison with handshake isolates the sector policy conditional on the same mechanism and same cost per formation, not identical realised numbers of groups. Costs differ endogenously.

The observed local reduction in overlap and small mean increase in cumulative population relative to negotiation alone should not be confused with a demonstrated net advantage of coordination. No additional productivity was granted by the rules, and overlap was never itself a fitness reward. Increasing the complexity of group action is not sufficient if groups dissolve before the cost of organising them is recovered. Stable partnerships, repeated coordination, division of labour or persistent productive assets could change the benefit/cost relationship. No assumption that they will.

Next step: investigate persistence/repeated coordination with a matched cost control. Allow agreements to persist or renew when members continue to consent to the same objective, avoiding repeated negotiation charges but preserving exit and local evidence. Then introduce a simple productive asset (cultivated resource) with identical solo and cooperative production physics and explicit labour opportunity costs, testing whether distinct contributions and shared planning enable an emergent return from cooperation. Do not assert future compounding returns before experiments establish them.
