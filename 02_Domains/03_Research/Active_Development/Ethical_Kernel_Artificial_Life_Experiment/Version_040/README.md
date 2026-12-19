# Version 040 — Structural feasibility-aware expansion demand

Concord Ethical Kernel Artificial Life Experiment — 19 December 2026. See the unchanged [registered protocol](PROTOCOL.md), committed before comparative trials. The V039 code used as the baseline was verified against the published Git blob. V039 and earlier versions remain unchanged.

## Intervention

All six arms use V039 split accounting: qualifying stock S covers continuity C=N*P plus development D=P. The established physical upper bound is K=N*preservation_capacity. When a reproductive attempt fails its reserve gate and otherwise qualifies to generate a new pending expansion request, the treatment suppresses new issuance if C+D>K. The reproductive gate, ordinary allocation and consumption, resources, storage capacity, weather, random seeds and all other behavior are unchanged. Existing pending requests retain V039 fulfillment and lapse rules; they are not cancelled if structural feasibility changes later. All arms instrument the structural infeasibility of issuance candidates and active allocation checks. There is no new message tariff or assumed computational cost.

## Results — unrestricted reproduction

Each row aggregates 40 matched five-year simulations (two landscapes, two mobilisation modes, ten seeds). Baseline is the V039 split policy, rerun with new passive diagnostics. Treatment applies only the feasibility-aware issuance filter. Population-ticks include the initial population.

| Policy | Survival both /40 | Population-ticks both | Final population both | Preservation cost both | Mean actual requests control → treatment | Infeasible requests issued control → treatment |
|---|---:|---:|---:|---:|---:|---:|
| Fixed | 40 | 10,734.925 | 14.775 | 1,393.850 | 42.775 → 37.775 | 5.000 → 0 |
| Latest-winter | 35 | 13,045.075 | 16.025 | 1,483.950 | 124.300 → 121.950 | 2.350 → 0 |
| Risk-sensitive | 37 | 12,677.225 | 17.275 | 1,505.525 | 101.100 → 97.750 | 3.350 → 0 |

**All 120 unrestricted treatment/control pairs have exactly the same population at every tick.** The seasonal negative controls likewise match exactly (120 pairs); all seasonal trials survive to tick 400. Across all 240 paired comparisons, the measured material summary outcomes match exactly, including births, deaths, cumulative and peak population, consumption, preservation stock, expiry and cost.

Across the 120 unrestricted control trials, 10,727 actual requests were issued, of which 428 were physically infeasible at issuance. Treatment issues 10,299 requests, zero infeasible at issuance, and preserves exactly 9,908 fulfilled requests. The 428 removed requests correspond to 367 fewer expired requests and 61 fewer still-pending requests at horizon end. Fulfilled requests and additional units deposited because of expansion headroom are unchanged. This is a real improvement in semantic validity of the signal, but a null result for material performance under these assumptions.

### Infeasible active requests

| Policy | Mean control active-infeasible allocation checks | Mean treatment checks | Mean treatment suppressed candidates |
|---|---:|---:|---:|
| Fixed | 513.700 | 0 | 464.000 |
| Latest-winter | 257.025 | 0.200 | 221.825 |
| Risk-sensitive | 340.325 | 0 | 307.025 |

Across unrestricted trials, allocation checks involving an active but structurally infeasible request fall from 44,442 to 8. The surviving eight latest-winter checks illustrate a request that was feasible when issued but is now infeasible. Four additional storage units across these checks were attributable to the requested headroom in both control and treatment. The issuance filter does not cancel such requests; this outcome is expected from the scope of the registered intervention.

The treatment records 39,714 suppressed issuance candidates, **not** 39,714 prevented distinct messages: in the absence of an active request, repeated failed attempts are separately counted. Only 428 actual pending requests were eliminated. Allocation checks are not benchmarked CPU instructions; this experiment does not demonstrate reduced computational cost or physical communication expenditure.

### Exact sampled-field audit

As a post-trial audit, `sampled_field_differences.csv` compares each sampled field in paired runs every 20 ticks. Across both calendars and three policy families, the only nine differing fields are `expansion_pending`, `expansion_requests`, `infeasible_issuance_candidates`, `infeasible_requests_issued`, `infeasible_requests_suppressed`, `infeasible_active_checks`, `expansion_active_checks`, `target_requirement_sum`, and `expansion_lapsed`. Other shared sampled fields (including deposition, resource consumption, harvest, costs, births and population) match. This additional audit was performed after simulations; it was not a new intervention or altered comparative criterion.

Harsh-winter and post-harsh recovery window outcomes are identical between the matched arms. The treatment does not reduce the number of physical-capacity conflicts at reproductive attempts; it changes the resulting information and request lifecycle. Preserve this null outcome.

## Structural Informatics implications

1. **Information correctness, semantic relevance and material performance are distinct evaluands.** V040 makes the accumulation requests more actionable without improving measured material performance. A system may contain structurally inappropriate signals that happen not to change its physical trajectory because other constraints already prevent their effect.
2. **A need is not necessarily an actionable demand.** In V039, capacity-infeasible development requirements became accumulation requests although ordinary accumulation could not satisfy them. V040 separates feasibility from need at issuance, without treating unresolved need as satisfied.
3. **Feasibility is contextual and time-varying.** A request that was physically possible when created can become infeasible later as capacity or population changes. Suppression at issuance is not continuous revalidation. Repeated suppressed candidates suggest a separate representation of an enduring constraint or deferred need may be useful. Neither the value of caching nor the value of cancelling an active request was tested.
4. **Correctly identifying a structural constraint does not resolve it.** A further planning signal could route an unmet requirement toward capacity development or revision of a plan rather than ordinary accumulation, while maintaining separate continuity protection. This should not be interpreted as authority to expand capacity or reduce the continuity floor.
5. Cross-domain hypothesis: an industrial facility or civilisational system may generate requests for consumables that cannot be fulfilled under existing production, warehouse, transport, or other constraints. Identifying the constraint may improve coordination even when throughput is unchanged. The experiment is an artificial model, not empirical evidence about particular real organisations or proof of ethical legitimacy.

## Validation and reproducibility

- 480 five-year simulations, all per-tick conservation checks and archived founder/pulse/weather comparisons passed.
- 240 original controls and 120 seasonal treatments matched the complete archived V039 population trajectories and all shared 20-tick sampled fields. All 120 unrestricted treatments matched their V039 controls for ticks 0–20. Post-trial checks established full population-trajectory and material-summary equivalence for every one of the 240 paired comparisons.
- 238 Python unit tests passed (231 inherited plus seven new). The 300-tick unrestricted feasibility-aware example replay completed with per-tick verification and passed mocked Node DOM/canvas controls. No manual browser review was performed.
- Source, protocol, matched comparisons, raw sampled fields, trajectories, event and signature records, paired contrasts, window analytics and replay are preserved here. Locally retained transient full-history checkpoints are not uploaded; deterministic runner and archived output provide reproducibility.

From this directory, run `python compare.py --scale fine --climate moderate --mode joint --v39 ../Version_039 --out reproduced_fine_joint` (repeat for broad/fine and joint/none), `python -m unittest discover`, and `python analyse.py` against the four completed comparison directories. No retuning took place.

## Suggested next experiment

Test whether retaining a distinct, bounded **deferred structural development requirement** and reconsidering it when observed feasibility changes can improve preparedness relative to suppression alone, holding resources and physical capacity unchanged. Separate stale or no-longer-relevant requirements from actionable accumulation demand. Alternatively, in a subsequent isolated experiment, study routing a structural requirement toward paid-for capacity adaptation; that would require explicitly accounting for investment and continuity opportunity costs. Do not add free capacity or confuse an observed need with authority to implement a capacity project.
