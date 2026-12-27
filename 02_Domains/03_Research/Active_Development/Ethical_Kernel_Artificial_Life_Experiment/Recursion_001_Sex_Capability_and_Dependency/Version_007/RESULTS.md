# Recursion 001 / Experiment 007 — Feasibility frontier and unavoidable shortfall
27 December 2026. Follow-on to V006. Preregistration eb0948733d6787f1af7e53fb3973044fe192da33 untouched. No change to needs, traits, environment, consent, availability, time or actual V006 allocation rules. All 60 participants remain present. Strict success denotes full food and care in every one of 120 periods; not survival. Bounds are mathematical controls, not selectable policies or authority to override consent.

## Design and validation
48 matched worlds, 32 discovery/16 holdout; five dependency/onset cases, three unchanged actual care arms, four diagnostic comparators (absolute material-only, relaxed joint physical, consent/training/no-overhead, consent-preserving adaptive oracle), three initial reserves (0, 360, 1200), 27 productivity amplitudes (.45–1.75). 136,080 total amplitude/reserve/architecture trajectories (including controls); 16,329,600 period evaluations. 5,040 continuous scenario/stock threshold evaluations. All daily time/consent/service/material balances, nested bound dominance, monotone reserve thresholds, zero-dependency equality, delayed pre-onset equality, and numerical threshold checks passed. 2,520 V006 summary metric comparisons across overlapping cases/arms/amplitudes, max absolute error 5.68e-14. Bytewise exact factorization verification of original metrics also passed. Analysis paired differences on matched seeds; discovery and holdout kept separate, holdout same seeds as predecessor (a separate split, not a new independent external replication). Model implementation: all threshold comparisons EPS=1e-7, rounding only in presentation; no-data first-shortfall sentinel 121 means no failure in 120 periods.

## Exact frontier
For fixed time and care requirements, maximal attainable harvest given full care yields a per-period amplitude-1 sequence. Necessary and sufficient finite-horizon minimum amplitude for full food under greedy storage is maximum across all contiguous intervals of (interval food need minus initial reserve if prefix, otherwise minus reserve cap) divided by base harvest summed over interval, truncated at zero. All intervals checked. A positive numerator and zero harvest yields infinity; any unavoidable care labour shortfall at any period also yields infinite strict *joint* threshold independently of material productivity. Material-only bound ignores care time solely to bound production and can never establish joint feasibility. Relaxed physical joint bound assumes all capable available time can be used at the maximum 1.6 care efficiency, no readiness restriction and ignores actual willingness/skills only for impossibility analysis. If that generous bound fails, no valid schedule within fixed maximum capabilities, storage, needs and ecology can meet all needs in every period. Not a statement about the real world or about unavoidable death.

## 1. Genuine combined-capacity infeasibility
12 high-support adults, amplitude .85:
- All 48 worlds pass the absolute material-only ceiling with starting reserve 360; 0/48 pass the relaxed physical joint ceiling, even with *all* capable workers at maximum care efficiency and no readiness.
- Starting instead with maximum allowed reserves (1200) still gives 0/48 full joint provision under relaxed physical ceiling. At this amplitude even idealised labour interoperation cannot solve the fixed problem; it is a physical resource/time constraint.
- At amplitude 1.00: relaxed physical joint feasibility 5/32 discovery and 3/16 holdout; at 1.15: 32/32 and 16/16. Actual adaptive consent-aware architecture at 1.15 is 1/32 and 0/16. Distinguish physical possibility from feasibility given the current voluntary trained capacity and readiness obligations.
- At 6 high-support, amplitude .65, reserve 360: 11/32 discovery and 3/16 holdout cannot meet food even under the zero-care-time ceiling; remaining 21/32 and 13/16 pass that ceiling but fail the relaxed joint ceiling. The two distinct forms of physical insufficiency are directly observed.

## 2. Coordination and ethics widen the attainable frontier
Independent split holdout median of finite exact productivity thresholds with six high-support adults, permanent, start reserve 360 (all finite except restricted):

| Architecture / bound | Finite worlds of 16 | Median finite threshold |
|---|---:|---:|
| Material-only ceiling (not care provision) | 16 | .6341 |
| Relaxed joint physical ceiling | 16 | .7131 |
| Pooled consent/training without overhead | 16 | .7444 |
| Restricted fixed circles | 0 | N/A |
| Pooled generalists | 16 | .8257 |
| Pooled specialists | 16 | .7631 |
| Adaptive consent oracle | 16 | .7631 |

Paired mean specialist minus generalist threshold: discovery -.05838 (paired bootstrap 95% interval -.06207 to -.05447); holdout -.06201 (interval -.06631 to -.05762). 6/16 holdout specialist vs 0/16 generalist worlds had uninterrupted provision at .75; 16/16 vs 12/16 at .85. All restricted cases in this holdout with one or more dependent adults had at least one care shortfall at every amplitude; no amount of extra production alone achieves strict joint provision at fixed labour availability and allocation. Generalist pooling and specialist efficiency help but do not erase the gap to the physical bound. Adaptive equals specialist for six; for one, adaptive equals generalist in median finite threshold (.5963 vs .5990 specialist). No claimed novel benefit from adaptive when none emerged.

At six high-support, amplitude .75 and starting reserve 360, holdout specialist partition: 6 fully provided; 4 where consent/training no-overhead bound passes but adaptive fails (readiness constraint); 4 where relaxed physical passes but consent/training no-overhead fails (current voluntary trained capacity); 2 where absolute material-only passes but physical joint fails. No world is assigned a loss by preference or person value. Distinguish these labels as nested diagnosis not independent causal estimates.

## 3. Reserves, preemption and capacity
Six permanent, holdout median exact adaptive threshold by stock at onset:
- 0: .8812
- 360: .7631
- 1200: .7169

Delayed onset after 60 periods, same initial 360, threshold .6580 vs permanent .7631. Prefix identical to zero-dependency control. Both reserve provisioning and advance capacity preparation matter, but no finite additional reserve resolves actual care time insufficiency.

Twelve high-support, starting reserve 360 and amplitude 1.75: 5/16 actual/adaptive specialist holdout worlds fully provided (discovery 17/32). Remaining 11/16 have infinite joint threshold at fixed workforce/readiness for any amplitude; 4/16 can meet care and food only under the no-overhead consent/training ceiling at 1.75, 7/16 fail even under that ceiling despite physical feasibility. Giving more food production cannot fix their care-time bottlenecks. The physical ceiling passes all 16; actual specialist finite count stays 5/16 across all starting reserve levels. Conditional finite threshold medians are not comparable when finite-world subsets differ.

## Concord relevance
A physical-limit diagnosis is distinct from a coordination diagnosis and requires a different response. Avoidance planning should measure a multi-dimensional margin over food/material production, willing skilled provider coverage, time, readiness, reserves and worst-period correlations; not just wealth or mean output. Plan earlier to distribute exposure and expand voluntary capacity, infrastructure and alternatives before frontier crossing. If constraints cannot be changed, reducing avoidable harm and preserving recovery ability are valid outcomes without promising full provision. No model adjustment may turn adverse outputs into proof of desired ethics. Concord resources and institutions serve participants, and participant choices remain autonomous; no obligation to sacrifice, no contribution-based valuation or prioritisation tested. V006/V007 outcomes measure feasibility rather than mortality. The next modelling step could test preregistered mitigation and recovery under unavoidably incomplete provision, comparing unmet essential services (including duration, clustering and distribution), reserve exhaustion, recovery and lead time without removing participants or treating imposed sacrifice as a mechanism. Avoid assumptions about actual survival or clinical care requirements.
