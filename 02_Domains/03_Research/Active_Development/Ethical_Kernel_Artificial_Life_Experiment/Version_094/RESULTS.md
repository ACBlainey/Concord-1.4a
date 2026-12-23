# V094 — Dedicated and dual-use mutual-aid reserve capacity
23 December 2026. Phase III, parent V093 b55a4e9d262808ef510d081d5ef19d08b44ea233. Protocol frozen at d1f15f79ac0890ab3633d7786f9a17c4c635a3b1 before outcomes. Harsher geographic model, not directly numerically comparable to V093. No direct conflict. Selective interoperability between autonomous home regions; identical additional technology assigned to local-only, dedicated visiting-aid or dual-use rules, all with explicit cost. Regular local slots never displaced; private holdings and freedom to refuse preserved.

## Execution and primary outcomes
6 risk contexts (D=4/16 round blocks, P=0/.5/1 probability common state) ×43 policy cells ×48 seeds (32 discovery, 16 holdout): 12,384 population trajectories, 792,576 rounds, 50,724,864 possible founder-rounds. Each trajectory has 64 founders, 16 per region. Wealth means aggregate final *personal* liquid holdings, not communal reserve or subjective welfare. Baseline normal operations already includes voluntary access to regular spare slots. Each added reserve slot costs K=3 or9 (construction2 and prepaid maintenance1 or7 over horizon), so the primary A=4 low-cost design pays 48 total from personal initial stock in all three capacity policies. Travel cost 1 per visit regardless of success. Outcomes are mean over 48 seeds.

Primary D16, P=.5, A4 K3 L0:
| Policy | Survival % | Poorest quartile survival % | Worst-region survival % | Final holdings | Reserve visits | Extra local activities | Extra utilization % |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline | 51.86 | 47.53 | 28.12 | 2062.60 | 0 | 0 | — |
| Local only | 57.00 | 52.86 | 32.68 | 2971.75 | 0 | 288.48 | 28.17 |
| Dedicated | 57.03 | 52.34 | 41.67 | 2333.62 | 135.06 | 0 | 13.19 |
| Dual-use | 61.26 | 57.42 | 45.57 | 3028.73 | 137.50 | 211.35 | 34.07 |

Dual-use mortality falls 19.5% relative to baseline (48.14 to 38.74%); final holdings +966.13 after capital and travel costs. Dual-use has 2.58× dedicated extra-slot utilization, despite nearly same reserve-visitor count. Of 1024 potential extra-slot-rounds per trajectory, dedicated 135.06 used / 888.94 idle; dual-use 348.85 used /675.15 idle. Most capacity remains unused in both, so not a claim of full utilization or real optimal capacity. Dedicated protects the minimum-survival region relative to purely local extra production, even though overall survival and wealth comparison differs; dual-use mixes these benefits. Wealth difference dual vs local is small and uncertain; the survival advantage is clearer. Both survival and wealth must be inspected separately.

Matched-seed, 2,000-resample bootstrap 95% intervals per split (conditional on coded design, no multiplicity adjustment):
| Contrast (dual-use minus) | Discovery survival pp [95%] | Holdout survival pp [95%] | Discovery holdings [95%] | Holdout holdings [95%] |
|---|---:|---:|---:|---:|
| Baseline | 8.40 [5.76,11.38] | 11.43 [6.44,16.31] | 1020.09 [731.20,1306.32] | 858.19 [545.15,1169.94] |
| Local only | 3.32 [1.22,5.42] | 6.15 [3.03,9.57] | 42.91 [-37.19,136.25] | 85.12 [-10.62,193.80] |
| Dedicated | 4.00 [1.90,6.59] | 4.69 [1.76,8.11] | 772.44 [502.81,1075.19] | 540.44 [285.60,838.04] |

Poorest-quartile survival dual vs baseline +8.20 pp [4.69,12.11] discovery and +13.28 [7.81,19.14] holdout. Poorest quartile defined by initial before cost holdings, with stable ID tie rule, not constant wealth category or causal subtype. Worst-region survival is mean of per-seed minimum across four regions, not survival of a particular fixed region.

## Capacity/cost amplitude
Primary environment, L0, percent founder survival:
| A per region | Dedicated K3 | Dedicated K9 | Dual K3 | Dual K9 |
|---:|---:|---:|---:|---:|
| 0 baseline | 51.86 | 51.86 | 51.86 | 51.86 |
| 2 | 55.11 | 53.84 | 58.30 | 57.10 |
| 4 | 57.03 | 54.85 | 61.26 | 59.21 |
| 8 | 58.46 | 52.96 | 63.02 | 58.43 |

When cost is low, additional capacity continues to improve mean survival with diminishing incremental returns. When K=9, both reserve policies peak at A=4 among measured grid settings and fall at A8. This is a discrete observed interior maximum, not a precisely identified global optimum. At A8 K9 dedicated, poorest quartile survival 42.06% below baseline 47.53% while overall 52.96% slightly above. Capital contribution eligibility is modeled as prior equal-cost authorization by amount, not a consensual contribution decision; poorer actors are exposed to a larger proportionate debit. Wealth at A8 may keep increasing despite survival decline (dedicated K9 A4 2274.25 vs A8 2396.67; dual K9 A4 2928.25 vs A8 3043.79). Do not conflate aggregate wealth improvement with welfare or moral legitimacy. Prepaid maintenance isolated via capital cost difference; no varying recurring cost, deterioration, asset resale, or institutional overhead.

## Correlation and distributional effects
D16 K3 A4 L0; average worst-region survival is mean minimum.
| Correlation P | Mode | Overall survival % | Poorest quartile % | Worst region % | Holdings | Reserve visits |
|---:|---|---:|---:|---:|---:|---:|
| 0 | baseline |46.09|42.19|6.77|2057.56|0|
| 0 | local |49.32|46.09|5.99|2695.33|0|
| 0 | dedicated |60.25|53.26|33.07|2860.21|279.88|
| 0 | dual |61.17|54.82|33.72|3101.56|281.85|
| .5 | baseline |51.86|47.53|28.12|2062.60|0|
| .5 | local |57.00|52.86|32.68|2971.75|0|
| .5 | dedicated |57.03|52.34|41.67|2333.62|135.06|
| .5 | dual |61.26|57.42|45.57|3028.73|137.50|
| 1 | baseline |48.21|44.14|41.41|1911.33|0|
| 1 | local |53.74|49.48|46.61|2842.38|0|
| 1 | dedicated |47.10|43.36|40.49|1877.69|0|
| 1 | dual |53.74|49.48|46.61|2842.38|0|

Asynchronous shortages: reciprocal dedicated and dual-use reserve capacity increase survival of worst-hit region almost fivefold (6.77 to 33.72% for dual). Baseline region survival SD 34.34 pp vs dual22.03. Under synchronized shocks, no reserve visitors under preregistered eligibility and common host failure; dedicated facilities remain entirely idle while paid cost reduces survival and wealth relative to baseline. Dual-use outputs exactly match local-only, because all additional work is for residents (reachable projects during nonsevere periods). The benefit of capacity diversity requires different failure domains; the model's additional capacity shares host project risk, so cannot cure fully synchronized severe shocks. Correlation-level comparisons retain equal risk marginals but actual realized state sequences are different conditional paths; compare within context with identical tapes.

## Activation latency and duration
P=.5, A4,K3. Visit counts and survival:
| Duration | Delay | Dedicated visits | Dedicated survival % | Dual-use visits | Dual-use survival % |
|---:|---:|---:|---:|---:|---:|
| 4 | 0 | 167.79 | 68.95 | 172.15 | 74.09 |
| 4 | 2 | 112.90 | 67.74 | 117.10 | 74.02 |
| 4 | 6 | 39.02 | 65.40 | 43.48 | 72.72 |
| 16 | 0 | 135.06 | 57.03 | 137.50 | 61.26 |
| 16 | 2 | 118.40 | 56.51 | 121.58 | 61.04 |
| 16 | 6 | 85.62 | 54.95 | 88.94 | 60.06 |

For D4, L6 excludes typical isolated four-round severe blocks, though consecutive severe blocks still eligible. Dedicated reserve visits decrease 76.7%, while survival nearly returns to baseline 65.04. Dual-use reserve visits decrease 74.7%; local extra usage increases (188.08→250.79); survival remains 72.72 vs baseline 65.04. D16 delay6 dedicated falls 36.6% in reserve use and 2.08 pp survival; dual falls 35.3% visits and 1.20 pp survival. Holdout dedicated lag6 vs0 survival D4 -3.91pp [-5.08,-2.73], D16 -2.54 [-4.00,-1.27]; dual D4 -1.07 [-3.22,0.88], D16 -1.76 [-3.12,-0.59]. Delay models detection/activation only, no stranded journeys or in-transit stock. D16 itself can yield higher or lower activity counts depending on realized state mix; across durations matched seed draw order but not same temporal shocks, intervals conditional and many comparisons.

## Concord implications — hypotheses to test further
- Keep reserve capacity deliberately available without requiring permanent idleness. Dual-use option and reversible allocation can amortize standing costs while preserving aid priority.
- Differentiate available capacity, response latency, and correlated threats. An aid promise may be physically useless under synchronous shortages; independent fallback (V093) complements geographic reciprocity rather than replacing it.
- A real dual-use system must handle readiness, release, conversion, transport, and training/maintenance costs. V094 assumes instantaneous repurposing once activation authorized; no displacement of any previously assigned regular work, no transition friction and projects allocated afresh every round. This is a favorable simplifying assumption, not evidence that conversion is costless in reality.
- Assess capacity against baseline individual sufficiency and distribution of financing; excessive infrastructure can reduce survival among those with lowest reserves. Do not infer that equal contributions are ethically required.
- Plan next V095 conversion/readiness amplitude: delayed or costly repurposing, minimum local reserve protection, independently failing standby vs shared-risk facilities, and prioritized aid under simultaneous demand. Then bridge toward peaceful distance in contested-resource scenarios and requested direct abstract conflict/non-aggression research. Preserve prior ethics coverage review; do not establish real operational rules based on simulation alone.

## Integrity, reproduction and model scope
Python/NumPy simulation. All 12,384 trajectories passed complete resource, permission, capacity, resident rank, eligibility and mortality checks. Exact independent scalar replay of full round action/stock histories for first discovery and first holdout seed per cell (516). Fully synchronous zero reserve visitors verified. All 258 cells and 8060 paired bootstrap intervals recorded. No post-hoc treatment change. Raw action codes 0 no living actor, 1 private, 3 local regular, 4..7 visitor regular target0..3, 8..11 visitor reserve target0..3, 12 additional local; stock T+1 includes post-prepaid initial. Raw files split into ordered binary parts for repository transport (exact hashes in raw_originals.csv); use reconstruct094.py before validation/analysis. Code can recreate deterministically all input tapes using seeds; original NPZ records independently reconstruct from parts. Run model094.py (or reconstruct archived files), validate094.py, analyse094.py. Seeds/time curves gzip archive; inspect summary/paired. Archive checksums in SHA256SUMS.txt. No real external causal estimates, no actual agency/subjectivity, political/violent attacks, territorial conflict, property seizure, resource shipments, migration, intergenerational accumulation, enforcement or altruism motivation. Equal risk capacity and financial burden modeled, not empirical measurements. Model physical production expected proxies and fixed greedy mandate; after visiting phase local-only/dual-use local extra assigned to unassigned eligible residents, so not an optimal simultaneous welfare matcher. Dual-use reassignable each round without transition costs besides specified lag and visit cost. Repurposing costs and continuity critical next.
