# V092 — Continuing autonomy, withdrawal and voluntary replacement: results
23 December 2026. Phase III, Principle 2 Respect Autonomy. Protocol frozen at 569aa1908b7b5bf2ada7b02924f8e422bac0658f, parent V091 8be07b0605b9760ec241741100003ff76527054b. See PROTOCOL.md for the exact experimental design. A new repeated-participation model branch rather than a numerical extension of V091.

## Execution
3 risk/outside-option environments × 4 preference-refresh amplitudes × 2 membership terms × 7 policies × 72 matched seeds (7301–7372; 48 discovery, 24 holdout) = 12,096 trajectories, 580,608 rounds, 34,836,480 possible person-rounds, 13,934,592 potential pair-rounds. Each starts with 60 equally physically capable founders and 3 group projects with 8 complementary pairs each. All 24 contexts are retained. Outcome units are abstract material resource units, pair-rounds and percentages of original founders surviving; they are not measured human welfare.

## Primary context: rotating risk, stressed independent option, q=.15, term=12
Means across 72 seeds; group wealth here denotes aggregate final personal holdings across the whole modeled population, not a communal treasury.

| Policy | Survival % | Final holdings | Executed pair-rounds |
|---|---:|---:|---:|
| Independent | 29.12 | 118 | 0 |
| Free, preference-aware | 95.02 | 3512 | 800 |
| Free, preference-blind | 86.53 | 2274 | 546 |
| Free, delayed replacement | 91.55 | 2620 | 623 |
| Locked, refusal respected | 82.01 | 1696 | 398 |
| Locked, refusal overridden | 93.82 | 4094 | 940 |
| Free, preference-aware, costless joining | 95.76 | 3758 | 801 |

Free aware versus blind: +46.6% executed pairs and +54.4% holdings, without any requirement to accept an unsuitable offer. Free aware: 247.39 paid joins, 210.44 withdrawal-request person-rounds all honored, 141.60 group switches, 108.82 role switches, 199.39 replacements of used slots. Blind: 169.38 joins, 1545.53 unsuitable rejected offers, 143.43 withdrawal-requests honored, 82.21 group switches. Blind and aware share one offer per unassigned candidate per round; actual refusal is preserved in both. Rejection counts are repeated offers, not counts of distinct people. Awareness has no priced communications overhead and matching is greedy, so this is not an efficiency optimum or implementation cost estimate.

Free delay: two-round replacement lag after vacancy; 22.1% fewer pairs and lower wealth and survival, despite fully protected immediate withdrawal. Locked pause: 707 repeated blocked requests, 509 stalled pair-rounds; actual work refusal is honored but alternative group participation is barred until expiry. Locked override: 727 blocked requests and 694 actual unwanted person-activities; no penalty for overriding refusal is added. It obtains about 4094 holdings vs 3512 for free aware, and higher material output (8598 vs 8177). This is an important counter-result: voluntary matching need not dominate an abstract overriding comparator in output. The comparator stipulates identical physical output whether or not consent continues, and includes no costs of coercion, enforcement or psychological harm. Survival in free aware is 1.20 percentage points higher than override here; it is not evidence of inevitable material dominance at all parameters. No effect of overriding choice on physical capacity is assumed. Autonomy is a constraint independent of any material score.

### Matched-seed replication
Free aware minus comparator, paired nonparametric 95% bootstrap intervals on each split (2,000 resamples); survival differences are percentage points. All contrasts and contexts are in paired092.csv. Intervals are simulation uncertainty conditional on model assumptions, not real-world confidence or multiplicity-corrected significance.

| Comparator | Discovery survival delta [95% interval] | Holdout survival delta [95% interval] | Holdout holdings delta [95% interval] | Holdout pair-round delta [95% interval] |
|---|---:|---:|---:|---:|
| Blind | +8.58 [7.40,9.79] | +8.33 [6.60,10.07] | +1213.96 [1134.96,1301.09] | +250.54 [236.21,264.33] |
| Delay | +3.54 [2.85,4.24] | +3.33 [1.94,4.86] | +848.92 [802.54,894.42] | +173.08 [165.25,180.83] |
| Locked pause | +12.85 [11.81,13.92] | +13.33 [11.67,14.93] | +1745.04 [1678.57,1823.77] | +399.08 [382.83,415.63] |
| Locked override | +0.76 [0.00,1.56] | +2.08 [1.11,3.12] | -591.29 [-639.47,-541.88] | -142.38 [-153.17,-131.08] |

## Amplitude and replacement
Rotating risk, stressed outside option, term=12:

| Refresh probability q | Free-aware survival % | Free-delay survival % | Locked-pause survival % |
|---|---:|---:|---:|
| 0 | 80.90 | 80.95 | 80.90 |
| .05 | 89.12 | 87.64 | 84.17 |
| .15 | 95.02 | 91.55 | 82.01 |
| .30 | 97.80 | 89.03 | 76.09 |

Changing preferences can open opportunities otherwise unavailable to a given actor; this particular redraw process improves coverage in flexible matching. It does not show that people should change preferences more often or that real-world preference changes are random or always beneficial. At q=0 fixed risk, aware policies have identical physical outcomes (71.67% survival for free aware), consistent with stable preferences and no ongoing incompatibility. Fixed risk and rotating risk separate preference change from environmental change, with descriptive event tags rather than independently identified causal effects for each individual request.

At q=.15 rotating stress, cutting term in locked pause from 12 to 4 increases survival 82.01% to 92.18%, holdings 1695.76 to 2730.22, and reduces blocked requests 707 to 266.68 and stalled pairs 508.96 to 210.85. Free-aware physical outputs are invariant to these term lengths: compatible participants renew without cost, while incompatible participants may leave immediately. Locked override with term=4 produces 95.42% survival and 3733.21 holdings, versus 93.82% and 4094.40 with term=12. The strongest material output here is not the same as strongest survival. Free delay at q=.30 declines below its q=.15 result, suggesting a turnover/response-latency interaction in this architecture.

The better independent option compresses mortality differences (rotating buffered, primary q and term: independent 93.36%, free aware 99.35%, pause 98.24%, override 98.98%). Material differences are still observable. This confirms why a benign survival-only test could conceal the effect of replacement design.

## Inferences for Concord (hypotheses, not operational amendments)
- Continuing consent and initial agreement are distinct. Freedom to leave does not mean loss of ability to cooperate; a useful system provides feasible alternatives.
- Stability of collective function and persistence of the same members are distinct. A voluntary structure can renew membership while preserving function.
- The effective autonomy wrapper is not simply a permission flag; transition latency, compatible opportunity discovery, independent fallback and preservation of property matter.
- Prefer voluntary preference disclosure at the minimum needed for matching; this model has no confidentiality cost or privacy breach. Do not infer a mandate to gather preferences or override refusal.
- Real joining and coordination costs matter; the costless control isolates joining expense but not all institutional costs. Matching and withdrawal should be evaluated under a variety of mobility/continuity costs and resource conditions.
- Early release does not by itself solve replacement delays. This connects to existing continuity and Legacy Ladder mechanisms; retain alternative capabilities without requiring uniform membership.
- Material wealth cannot substitute for respect for autonomy and no physical material result establishes the validity of an ethic.

## Integrity, reproducing the study and limitations
Run model092.py then validate092.py then analyse092.py from this folder (Python 3.12, NumPy); inspect the three logs and SHA256SUMS.txt. Raw compressed NPZ files contain each context's per-round and founder ledger; deterministic seed tapes reconstruct input. Per-seed and phase-curve CSVs are gzip-compressed in this archive; summary, paired contrasts and initial-tolerance cohort CSVs retained. Complete ledger checks passed for 12,096 trajectories; independent scalar reference exact for 336 trajectories (2 per arm/context). No resource duplication, no forced new joining, no free-arm blocked request or overridden work, and no unmarked non-consent activity in any validated trajectory. 6720 bootstrap intervals and 1512 cohort records. An early analysis-index assertion exposed an omitted ledger column in a metric slice; corrected before final aggregation, without changing raw trajectories or preregistered design. Execution emitted Python's deprecation warning for bitwise inversion of a scalar bool on the NumPy mask in model092.py; exact scalar replay and full ledger checks passed in this environment. Frozen model code retained for provenance; use explicit boolean negation in a future portability revision, validating it against these outputs.

Scope: no reproduction or multigeneration in this branch, no shared treasury or aid, no differential capabilities, loss from coercion, enforcement apparatus, property seizure, social allegiance, bargaining, strategic adaptation, private preference-disclosure costs, geographic or group conflict, or actual psychological/physical injury. No human causal estimate or demonstration of the full Concord hypothesis. These are controlled consequences of model rules, with genuine stochastic replication; real-world external validity awaits evidence. Exit cohort measures are descriptive, subject to selection and survival effects. No claim that contractual restrictions are morally permissible or that output legitimizes overriding an individual.

## Next experiment candidate
Introduce safe independent spaces and voluntary neighboring-group interoperability as the bridge toward the requested peaceful-distance/interoperation and conflict phase. Vary safe fallback quality, autonomy-preserving handover and affiliation costs, and distinguish autonomous neighboring groups from conflict-free shared projects. Subsequent abstract conflict experiments should isolate accidental overlap, contested claims, communication and mutual recognition, loss/transition costs and non-aggression; compare cooperative alternatives without encoding tactical harm. Keep all prior ethics coverage and gaps in view, then complete the series review before further expansion.
