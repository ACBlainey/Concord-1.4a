# Structural Amplitude Evaluation (SAE) — Portable Specification v0.1
**Originator:** Alexander C. Blainey. Collaborative extraction with AI under author direction.  
**Date:** 28 December 2026  
**Status:** PMEDG candidate specification v0.1; not graduated or authorised as an operational system.  
**Scope:** domain-neutral, substrate-neutral evaluation methodology. Use simulated or properly authorised observations/experiments; no mandate to expose people or real critical services to risk.

## 1. Problem and kernel

Observed success or failure at one environmental setting may tell little about a mechanism's incremental value. Abundance can mask bad rules; severe scarcity can hide superior ones because all fail. Mechanisms may help, saturate, harm when overdriven, reverse across conditions, or have no material effect. A nominal dose may differ from actual use. A local improvement may increase whole-horizon deficit or shift it to others.

**Declare context, function, constraints and metrics → vary environmental and mechanism amplitudes separately and jointly → compare matched controls including unchanged/absent mechanism where meaningful → map response profiles, transition bands, feasibility limits and exposure of latent defects → verify robustness, interactions, uncertainty and full-horizon burden → report context-dependent operating ranges or unresolved/infeasible states.**

The term amplitude describes a bounded adjustable dimension, not a measure of ethical quality. The method expands the evaluated space; it does not tune the evaluation to force a preferred outcome. It uses familiar sensitivity, dose-response, stress-test and experimental-design practices in a structured diagnostic workflow; it does not claim to originate those techniques.

## 2. Dimensions and scope

- **Environmental amplitude (E):** external condition/opportunity/adversity context, e.g. demand, renewal, outage duration, correlation or signal accuracy. Define direction (larger may mean harsher or easier), units, range, time profile and initial conditions.
- **Mechanism amplitude (M):** intensity, frequency, scope, capacity, threshold or another specified control of a mechanism in a defined environment (e.g. message frequency, reserve release cap, backup exercise interval). Define nominal setting and separately measure actual realized use/cost. Zero is a meaningful absent/control setting only where the mechanism and host allow; otherwise use an unchanged/admissible baseline.
- **Architecture variant (A):** qualitatively different mechanism or topology; not merely a high/low dose. Test alternatives at matched conditions.
- **Other held or explicitly varied dimensions:** initial resources, installed capacity, access/permissions, skill, exposure, distribution, cost structure, decision windows, geography, correlated risks and time. Do not conceal changes in capital or resource budget as amplitude effects.
- **Metric vector Y:** function-specific outcomes with units and denominators (coverage, throughput, unmet demand, survival of synthetic agents, stock, cost, harms, false alarms, provider burden, distribution, tail cases). Distinguish outcomes from proxy activity; separate crisis intervals and full horizon. Record feasibility, rights/legitimacy and material costs independently of any output.

Select real-world sensitivity limits through qualified host rules; do not manufacture dangerous scarcity or withdraw essential care in live systems. Diagnostic relaxed bounds or simulated non-admissible comparators must be explicitly labelled and cannot serve as selectable policies or authority.

## 3. Inputs and frozen evaluation plan

Declare function, scope, horizon, competing objectives, ethical/host constraints, baseline/alternatives, finite evaluation budget, dimensions with units and feasible ranges, uncertainty, controls, outcome metrics, relevant subgroups/worst-region and failure/success criteria. Set materiality and credible threshold rule *before* inspecting outcome profiles. State whether the analysis is exploratory or confirmatory. Predefine discovery and genuinely held-out evaluation when feasible; preserve configurations, seeds/tapes or matched cohorts, version, data quality and provenance. No retrospectively changed scoring, discarded adverse seed or hidden tuning. Record uncertainty and test limitations rather than treating absence of evidence as no effect.

## 4. Design

1. **Start with scope and feasibility.** Evaluate whether the function is physically possible using all indispensable resources, time, skills/access and delivery constraints; relaxed upper bounds may isolate impossible cases, not authorize action. Find candidate missing dimensions and context-dependent denominators.
2. **Baseline and controls.** Keep participant capability, matched initial stocks, scenario/exogenous randomness, opportunity, alternative costs and timing fixed for a causal contrast when possible. Use matched comparisons/blocking and replicate independent conditions; label unmatched or observational comparisons and confounders. A nominal cost cap or dose is not realized effort.
3. **Vary E.** Include normal, stressed and boundary contexts, avoiding only all-success/all-failure environments. Sample safe simulated extremes or documented historical observations and locate where differences become observable. Increase environmental resolution around possible transitions without treating a coarse crossing as exact.
4. **Vary M.** Include baseline/absent mechanism where meaningful, low/medium/high and beyond nominal settings only where model/host permits. Vary frequency, strength, scope, timing and workload independently as necessary. Distinguish the evaluated parameter from ethics itself. A decrease in one mechanism's effectiveness does not justify harmful or unethical action.
5. **Cross E × M × A as warranted.** Vary independently and use factorial or matched contrasts to detect context dependence, complementary/bottleneck interactions and crossover. If an existing qualitative alternative must vary resources, account for that separately. A comparison of different populations can confound density, demand and initial stock; do not claim a single cause without isolation.
6. **Observe actual use and consequences.** Preserve delivered effects, delays, costs (capital, operating, maintenance, opportunity, future loss), unmet need, subgroup denominators, false activation/missed events, adverse outliers and full-horizon results. Separate transfers from production. Stress common-mode and timing constraints where relevant; a nominal backup may not be ready in time.
7. **Refine and confirm.** Repeat or sample more finely near transition/plateau/reversal or uncertain region. Test new holdout worlds/conditions independently of selection. Use paired intervals or suitable uncertainty method, indicate when descriptive only, account for multiple comparisons as appropriate. A statistical point estimate at coarse grid does not establish a stable optimum or exact threshold. Test counter-explanations; report when evidence fails to resolve a shape.

## 5. Response-shape and boundary classification

For an outcome metric and declared E/A/context, record the sampled M levels, actual use, uncertainty and outcomes. The following are provisional empirical descriptions, not required shapes:

| Profile | Meaning |
|---|---|
| Increasing/decreasing | Supported directional response over studied range, not extrapolation |
| Saturation/plateau | Additional amplitude produces little material improvement within evaluated range and uncertainty |
| Interior useful region/reversal | Intermediate amplitude outperforms extremes or further increase becomes burdensome; inverted-U or hormesis-like where evidence supports that shape |
| Flat/uninformative | Differences not distinguishable or outcome saturated; can be masking by complete success/failure |
| Crossover/context interaction | Preferred policy or dose changes with E or another dimension; no universal optimum implied |
| Discontinuous/threshold | Functional state changes across a sampled boundary; bracket the interval, check stability above/below when justified; nonmonotonic sequences may lack a single threshold |
| Infeasible | A stated physical bound falls below requirement even under relaxed assumptions; cannot infer actual allocation or permission |
| Unresolved | Sparse, ambiguous, confounded or inconsistent data; more evidence or narrowed conclusion necessary |

A plateau is not a proven global maximum. An apparent inverted-U can be noise, interactions, insufficient range or different true dose. Some endpoints can be monotonic while another reverses. Report both. No forced shape-fitting; no unwarranted interpolation. For a threshold declared as sustained success across sampled higher amplitudes, report the bracketing tested levels and any reversals rather than treating the first success as sufficient. With uncertain monotonicity, report feasible/disjoint regimes rather than a scalar threshold.

## 6. Exposure of latent defects

A policy can be incorrect while all eligible requests currently succeed, because the capacity at which it discriminates is not exercised. Conversely stress may cause everyone to fail and hide a mechanism benefit. Test matched eligible subsets, workloads and identities/cases where relevant, with counterfactual swaps of irrelevant labels or order while keeping legitimate need fixed. Disaggregate the outcome; if the model rule demonstrably changes treatment only at capacity pressure, flag latent conditional defect. A high aggregate fulfilment/mean does not prove equitable access, an exhausted reserve does not prove bad coordination, and a low disparity under one context is not proof of no bias. Keep selection-rule legitimacy separate from measured efficiency; the host sets protected criteria.

## 7. Operating envelope and decision boundary

For each relevant context, report the tested region(s) where declared functional thresholds, cost/resources and protected constraints are simultaneously met, the trade-offs/uncertainty and relevant outliers. Keep whole-horizon and local response separate. If no tested admissible variant satisfies all constraints, report that honestly and distinguish infeasible from unobserved solutions. Do not substitute a single optimized aggregate metric for noncommensurable requirements; present trade-offs or nondominated choices where appropriate. Recommendation is a bounded hypothesis to the legitimate host, not a grant of authority. State how changes in environment, demand, accuracy, latency or common-mode risk warrant re-evaluation. Never change protected requirements to obtain a favorable outcome.

## 8. Output record and termination

Output declared scope, function and constraints; exogenous and intervention variables; baseline, matched controls and confounds; sampled grid/context and measured actual dose; metric vectors with denominators/time, uncertainty and disaggregation; bounds, response shapes and bracketing; detected latent defects and adverse/negative findings; cost and full-horizon trade-offs; candidate operating regions, unresolved states, applicable host owner and review triggers; provenance and test status. Stop at the predefined evaluation budget or when the relevant decision/diagnostic is adequately bounded by evidence. Retain residual uncertainty and reopening conditions. Never claim global completeness because a sampled curve stabilizes.

## 9. Worked example (synthetic illustration only)

A storage service varies redundancy exercises at intervals of 0 (none), 30, 10 and 1 days, in stable and disrupted simulated environments. Record recovery time, completed service, downtime, exercise cost and resource displaced across the full interval. Frequent exercise may improve recovery duration yet reduce available service through operating burden. If every design succeeds in an abundant case, vary capacity or failure duration in simulation to learn whether the apparent equality is conditional. If an essential common input is absent at all sites, additional exercises cannot create it. A comparison with physically extra installed capacity must separately charge that investment. Prefer no universal cadence until context and uncertainty are resolved. No real service is disrupted by this illustrative analysis.

## 10. Related methods and limitations

Structural information mapping can propose what mechanism or relationship to vary; SAE tests context and intensity without requiring that mapping method. Evaluation-space challenge finds missing dimensions and stops/reopens discovery; SAE does not solve global completeness. State/maturity maps may record contextual sufficiency; SAE does not make maturity classification or choose a development order. Minimum necessary capability may consume evidence of adequacy and cost; SAE does not decide legitimate permission or authority. State-triggered review may consume tested thresholds; SAE does not issue alerts or execute review. Existing host statistical, simulation and domain methods supply experiment designs and valid measurements. No novel universal dose-response law is asserted.

Failure modes include single-condition confidence, conflating nominal and realized dose, mismatched resources, single-number optimization, extrapolation, false orthogonality, selection bias, multiple comparisons, truncating time, hidden policy changes, fixed seed overfitting, masked subgroup harm, unjustified threshold use, and forcing desired curves. Reject or narrow claims when comparisons are confounded, metrics are invalid, holdout fails, results reverse in relevant contexts, or admissibility is not established.

## 11. Evidence and release boundary

This candidate extracts and formalises the research-first amplitude evaluation methodology. Existing simulations exercised particular mechanisms, not this standalone package. No PMEDG transfer results are claimed for v0.1. Further clean independent tests and graduation review are required. Conditional simulated rates do not calibrate real-world thresholds. The source record preserves the history of the method and its links to related architectures.
