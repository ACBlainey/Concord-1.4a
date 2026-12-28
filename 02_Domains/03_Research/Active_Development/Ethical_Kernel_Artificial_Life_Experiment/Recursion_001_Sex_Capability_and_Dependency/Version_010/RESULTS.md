# Recursion 001 / V010 — Results: deliberate rotating reserves

28 December 2026. Continuation of V009. Protocol published before execution at commit 9e958a3a6f976599e751bf22a0383bb1375a963a. 48 paired seeds (32 discovery, 16 holdout), 2 geographic arrangements, 3 supply amplitudes, 3 event cases, 10 policies, 120 periods; 8,640 trajectories and 1,036,800 system-periods. Abstract equal service requests, not people or clinical decisions. All material, capacity and transport constraints are unchanged. The control is byte-exact to the corresponding V009 mobile traces (8,294,400 uint8 fields). All pre-warning and pre-event prefixes verified. No outcome-based model adjustments.

## Principal comparison
Scrambled geography, amplitude 1.10, complete B interruption, 16 holdout seeds. Each period offers 48 service requests; 1,920 requests during the 40-period interruption. Means across matched seeds:

| Policy (target per district, warning lead) | Pre-event unmet | Crisis delivered | Post-event unmet | Total unmet | B on hand at onset | Reserve handling movements |
|---|---:|---:|---:|---:|---:|---:|
| Existing mobile control | 60.25 | 67.06 | 56.38 | 1969.56 | 67.06 | 0 |
| post 12, 2 | 60.13 | 75.75 | 56.38 | 1960.75 | 75.75 | 8.81 |
| post 12, 10 | 59.63 | 82.56 | 56.38 | 1953.44 | 82.56 | 35.50 |
| post 24, 2 | 60.19 | 77.88 | 56.38 | 1958.69 | 77.88 | 13.13 |
| post 24, 10 | 59.69 | 92.88 | 56.38 | 1943.19 | 92.88 | 67.50 |
| post 36, 2 | 60.25 | 76.75 | 56.38 | 1959.88 | 76.75 | 13.69 |
| post 36, 10 | 59.94 | 85.13 | 56.38 | 1951.19 | 85.13 | 79.56 |
| pre 36, 2 | 69.38 | 99.31 | 56.38 | 1946.44 | 99.31 | 29.38 |
| pre 36, 10 | 69.13 | 97.00 | 56.38 | 1948.50 | 97.00 | 59.63 |
| post 36, 30 | 59.06 | 88.69 | 56.38 | 1946.75 | 88.69 | 231.25 |

All onset stock in this principal case was usable and consumed during the crisis. Post-service 24/10 improved crisis delivery by 25.81 (38.5% relative to the low control, only 1.34 percentage points of demand), paired bootstrap 95% interval +18.50 to +33.12, 15 improved/1 tied; discovery +20.0 (+14.59 to +25.28). Entire horizon improved in every principal holdout and discovery seed. Pre-event unmet fell by 0.56 and total unmet by 26.38. The total resource ceiling is 144/1920 = 7.5%, so even ideal storage cannot resolve a forty-period interruption. Actual 24/10 coverage is 4.84%. Do not interpret these as survival rates or measured medical effects.

## Non-monotonic targets, lead and priority
- At equal 10-period warning, increasing post-service target from 24 to 36 worsened crisis unmet by 7.75 (holdout paired bootstrap +1.25 to +14.69; discovery +7.91, +3.38 to +12.34), with mean movement cost +12.06 (interval -3.69 to +30.82). The target determines transfer eligibility and overflow capture; this is a heuristic/architecture-dependent result, not a universal optimum. A donor with capacity 36 can never exceed target 36.
- Extending target36 warning from 10 to 30 periods added 151.69 movements for only 3.56 additional crisis deliveries (paired +1.31 to +6.19). With aligned geography at amplitude 1.10, both delivered 119.56 despite 229 versus 694.56 reserve movements. Oldest-first consumption and replenishment can repeatedly move supplies while the end buffer remains unchanged. Do not conflate gross handling with retained stock.
- Pre-service 36/2 added 32.25 crisis deliveries (all 16 better, +25.44 to +39.25; discovery +32.31) but increased pre-event unmet 9.12 (+5.75 to +12.75, 14/16 worse). Total unmet fell 23.12 in actual crisis, but a false warning increased total unmet by 8.0 (14/16 worse). Quiet baseline total unmet 173.94, post 24/10 172.88, pre 36/2 181.94, pre 36/10 181.75. Preparation competes with current provision for transport; nobody is more or less worthy of service and no reserve floor is enforced.
- Scrambled amplitude .70: crisis delivery 72.56 baseline, 102.50 post24/10, 111.25 pre36/10, 105.12 post36/30. Scrambled 1.30: baseline 78.06, post24/10 100.75, post36/10 101.50, post36/30 104.06. Aligned 1.10: baseline 95.69, post24/10 102.06, post36/10 119.56. Hence context dependence, rather than a general prescription. In the principal case concurrent transport reduction has no further effect on delivery: shortage of B binds. This does not imply transport is generally irrelevant.

## Adverse outliers
Across 288 correlated holdout seed-geography-amplitude-event combinations (not 288 independent worlds), whole-horizon unmet versus baseline:

| Policy | Improved | Tied | Worsened |
|---|---:|---:|---:|
| post12/2 |82|206|0|
| post12/10 |97|191|0|
| post24/2 |187|97|4|
| post24/10 |205|81|2|
| post36/2 |190|98|0|
| post36/10 |205|83|0|
| pre36/2 |132|126|30|
| pre36/10 |135|117|36|
| post36/30 |210|78|0|

The two post24/10 adverse cases are seed 8335, aligned, amplitude .70, B-only and compound interruptions: +1 total unmet in each. They are correlated copies of a world, not independent evidence. Even post-service repositioning does not guarantee improvement in all subsequent states. No reserve arm had higher **mean** crisis unmet in the twelve crisis environments. Individual cases are retained in seed_metrics.csv, including unsuccessful policies, quiet false alarms and censored recoveries. Bootstrap intervals are paired by world within each cell, descriptive and unadjusted for multiplicity. No aggregate utility or person valuation.

## Concord implications
Separate gross throughput, usable reserve at onset, stock age, recurring maintenance costs, spatial distribution and the physical resource ceiling. A reserve target is not equivalent to achieved reserve; early warning is not equivalent to better readiness. Use context-specific amplitude evaluation and preserve reserve planning distinct from claims of guaranteed coverage. Keeping the system able to serve its participants requires consideration of quiet-world costs as well as disaster gains. Post-service capture offers a mechanism to investigate, not a policy mandate. Cooperative planning mitigates loss without making impossibility disappear. Acknowledge irreducible shortfalls and avoid coercive or discriminatory allocation. For long outages, test genuine replenishment, substitution or independent sourcing rather than wishful targets.

## Limitations and provenance
Abstract integer units, deterministic greedy mobile allocation, same-period movement, fixed shelf lives/capacities, supplied warning, no endogenous production or costs beyond movement counters, no actual food or medical decisions, and no agents' survival or care quality. Parameter choices are experimental, not recommendations. Geographic samples and amplitude subset inherited from V009. The model and source inputs are unchanged after simulation. Analysis script indexing typo fixed before final analysis; no trace changed. Initial archive restoration check failed because reconstruction used zero rather than model's 12-unit initial inventory; correction made only to archive decoder; matching SHA-256 verifies losslessness. Original failure and successful verify retained. No alteration of primary records. All raw variables and bounds, generated input, paired summaries, per-seed metrics, code and checks are in the lossless archive described in ARCHIVE.md.
