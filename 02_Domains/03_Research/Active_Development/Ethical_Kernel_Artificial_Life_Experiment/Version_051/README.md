# V051 — Recipient-addressed admission history

**Completed 20 December 2026.** Ethical Kernel Artificial Life Experiment, Concord research. Continuation of V050 and the V051 protocol already registered by the preceding instance. The attached handoff transcript was used locally for continuity, not published.

## Question and design

Does the *addressing* of bounded sender-local admission history improve dissemination and resilience? The registered comparison S (sender-wide, recipient selected before gating) vs R (recipient/topic key, same selection and gating procedure) uses the same total number of ledger records (eight regional and eight opportunity records per sender). P and C are the V050 periodic and sender-local conditional controls. S/R use the same slot interval and draw one local candidate before deciding whether to send, with no retries. Admission is not knowledge of delivery, retention, comprehension or action. Coverage is passive telemetry, never consulted by any policy.

The physical engine, original observer, conditional policy and inherited tests are byte-identical to V050. See archive_inputs.json for verified source and comparison Git blob identities. The previous V051 protocol is unchanged. Three renewal amplitudes (75/65/55%), aid cap 0/4, two patch scales, unrestricted reproduction, expiry rotation and variable winter, 400 ticks, zero energetic messaging cost. Bridge seeds 601–610; independent fresh 701–710. P/C bridge drawn from V050, no retroactive coverage inferred.

## Results and validation

1,440 new verified runs (480 bridge S/R, 960 fresh all eight policies) plus 480 archived P/C bridge runs = 1,920. All 265 inherited and four new automated tests passed; per-run conservation and gate accounting, 1,920 founder/pulse/weather and renewal matches, 80 nested per-tick renewal checks. Coverage observer reproduced original P/C history exactly on matched unit-test runs. The first-admission equivalence test fixes a shared nonempty prospective payload so the P/S/R comparison holds its precondition; P may otherwise send an empty packet when S/R suppress. The analysis gate accounting assertion initially double-counted scheduled slots, was corrected prior to successful analysis; no model parameters or registered criteria changed and no comparative runs were discarded.

### Primary key-only contrast

All 24 set/context/frequency comparisons show an increase in the fraction of organism-ticks carrying a fresh *remote regional report record*, in retained records per organism-tick, in historical recipient/region pairs per organism ever born, in novel regional report rate, in remote plans per population-ticks, and in attempted traffic. Novel reports per attempt fell in 22/24, rose in 2/24. Survival increased in 10, tied in 5, decreased in 9. These are paired descriptive comparisons; both geographic scales for a seed are correlated.

| Slot frequency | Coverage relative increase across 12 bridge/fresh contexts | Attempt rate relative increase | Survival difference range |
|---|---:|---:|---:|
| 100% | 6.7–8.6% | 38.6–42.6% | −20 to +10 pp |
| 500% | 7.4–9.4% | 216.3–228.1% | −35 to +25 pp |

**Zero of 12 contexts pass the predeclared joint criterion in both sets; zero of the 24 set-specific comparisons pass.** The relative coverage gain is below 10% and traffic increase above 25% in every comparison. Thus no threshold was relaxed even where outcome gains occur. At 65% renewal, aid4, R500 vs S500 survival is 12/20 vs 19/20 in bridge but 16/20 vs 12/20 fresh. This reversal indicates substantial uncertainty about survival response. At 75%, aid0, R500 vs S500 pooled survival 38/40 vs 35/40 but traffic 573 vs 179 per 1000 population-ticks, coverage 93.6% vs 86.3%. The fresh 2,000-draw paired seed-cluster bootstrap intervals exclude zero positively for coverage and attempted traffic in 12/12 primary comparisons, but survival intervals include zero in all 12; one lifespan and one occupancy interval is negative. These are individual descriptive intervals, not multiplicity-adjusted.

### An informative limitation: pressure on the admission ledger

Across all contexts and sets, evictions per admitted packet were 0.004–0.009 (S100), 0.009–0.019 (S500), 0.199–0.287 (R100) and 0.640–0.683 (R500). A record for each recipient/topic combination creates additional representational demand even though the raw record count is held equal. Churn is an observer metric, not proof by itself of the causal mechanism of traffic or survival. Evicted pairs may reappear as apparently new, increasing opportunities for transmission. The design does not equalise encoded bit cost.

### Secondary comparisons

Against P500 (same maximum slot schedule), fresh R500 uses approximately 61–62% of the periodic traffic (38–39% reduction), while coverage is very close: 91.4–93.5% R500 versus 91.5–94.4% P500. Survival remains mixed (R better in three, tied in one, worse in two of six fresh contexts); this is not a demonstration of equal utility. Against C500, R100 traffic is ~6.3–9.1% lower across both sets. R100 fresh coverage is 2.1–4.2 percentage points lower; fresh survival is at least as high in all six contexts, whilst bridge outcomes are mixed. Coverage is unavailable for archived P/C bridge. No comparison is a true causal equal-traffic control.

Illustration (fresh, 65% renewal, aid cap0):

| Policy | Fresh-report coverage | Attempts/1000 pop-ticks | Survival (of 20) | Novel regions/1000 pop-ticks |
|---|---:|---:|---:|---:|
| S100 | 76.5% | 117.4 | 14 | 72.9 |
| R100 | 82.7% | 165.6 | 14 | 101.0 |
| S500 | 85.9% | 179.2 | 14 | 104.6 |
| R500 | 92.9% | 574.5 | 15 | 286.2 |
| P500 | 92.5% | 920.6 | 17 | 287.7 |

## Interpretation in Structural Informatics

Recipient-specific admission history demonstrably affects dissemination without privileged knowledge of recipients. This is insufficient for resilience alone. We should distinguish representational coverage from efficient information selection, recipient information freshness, current capacity to use information, and action/outcomes; measuring a single volume or coverage dimension would conceal the tradeoff. The sender's history becomes a structural requirement of its communication algorithm and may need a memory budget proportional to the recipient/topic space. This is a testable mechanism, not a proven explanation of survival or evidence of benefit in real societies.

## Proposed V052 (not yet registered or run)

Use an independent ledger-amplitude evaluation: systematically vary the ledger record budget in both S and R at unchanged 100%/500% slots, compare at identical record count, include a periodic reference. Preserve 8 as existing control, test a predeclared range such as 4/16/32/64 with additional fresh seed clusters. Measure churn, admission suppression, coverage and novelty/attempt as well as survival, occupancy and lifespan. Determine whether added bounded history reduces repeat admissions while retaining coverage or whether marginal gains plateau; do not optimise thresholds on V051 outcomes. Later distinguish admission from explicit acknowledgement and charge memory/processing/communication only as a separate experiment. Consider traffic-constrained comparator before extrapolating. The proposal is a design direction, not a completed test.

## Reproduction and archive

Run the inherited suite with `python -m unittest discover -q`; the V051 runner is compare051.py, with one invocation for each scale/amplitude/policy, e.g. `python compare051.py --scale fine --amplitude 65 --policy R100 --out comparison_fine_065_R100`. The unchanged compare.py is kept for legacy tests. Retrieve the corresponding V050 directories specified by archive_inputs.json to sibling directory V050/ before running analyse051.py. Analysis outputs include pooled and stratified outcomes, paired contrasts, gate telemetry, candidate gates, seed-cluster bootstrap, data origins and matching checks. Complete summary, population and renewal trajectories, sampled history, seasonal windows, founder/lifetime/opportunity/facility records and manifests are archived for each newly run configuration. Temporary deterministic checkpoints are not published; reproduce from configuration and seed.

Limits: ten independent seed clusters per set, unpriced information processing and memory, positive-only opportunity reporting, equal record count not equal bits, no acknowledgement or delivery guarantee, no direct knowledge of recipient retention, remote-record coverage and remote plan counts are proxies not semantic or causal utility. Environmental and policy interactions are descriptive within this model. No real-world efficacy is inferred.
