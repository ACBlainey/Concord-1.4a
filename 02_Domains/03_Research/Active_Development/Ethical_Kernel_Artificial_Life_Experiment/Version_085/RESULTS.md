# V085 — Confidence-threshold reachability, startup burst and retention dial
22 December 2026. Preregistered ed0a5e0cb5fd086e2fa27146a6495d23165a758d; parent V084 3412f7de4158e8528778241e00c01ead0986fbdb. A.C. Blainey asked to continue the confidence-deadlock investigation. Research only; no operational changes.
## Executed and checked
19,968 trajectories (26 settings × six regimes × two coordination costs ×64 fresh matched seeds6301..6364); 958,464 rounds; 480 exact V084 bridges across all first22 full trajectory arrays; 312 exact full stored-ledger replays; independently reconstructed timestamp and calibration evidence, state changes, ongoing funding and release, ranked sensor selection, actual outcomes, consent, safety and conservation; 28,753,920 candidate slots per channel checked. 40,920 paired contrasts with 2,000 shared bootstrap indices (exploratory, not familywise-adjusted). Independent deterministic counterfactual no-trip forced-unresolved path validated against 16,896 strict actual trajectories until first attainment or prior loss of population; archived reachability085.py and both theoretical CSVs. Each expected first threshold crossing verified irrespective of observation truth values (W is calibrated evidence weight, not estimate of positivity).
## Finding 1: mathematical, temporal and material feasibility
The paced strict V084 upper bound W=792 remains; varying the required W with same 1 low +1 high sample per round (while alive), maximum arrival rates, calibration, H4, evidence cap80, equal total initial96:
| threshold | earliest passage t (completed rounds) | population % at passage | sensor cost before passage | final survival % |
|---:|---:|---:|---:|---:|
| 600 | 9 |100.00|18|5.47|
| 700 |13|100.00|26|3.80|
| 750 |17|88.59|34|0.65|
| 780 |24|45.47|48|0|
| 790 |32|20.34|64|0|
| 792 |37|3.20|74|0|
| 793 |never|—|—|0|
| 800 |never|—|—|0|
| 820 |never|—|—|0|
All final survival and passage population figures random recovery, free coordination. Every strict T792 trajectory across all six regimes and both costs (768) attained 792, but no survivors at round48; all T780/T790/T792 have zero final survival in all matched contexts. T793 and T800 never attain, as the path cannot exceed792. T780 verified positive forecast eventually in 92.19% of random free runs, yet none executed a productive recovery trip at all, so no positive yield. T792 first positive decision occurred at mean t37 among 87.5% that did so, no productive recovery trip at all. The distinction between satisfying an epistemic prerequisite, actionable readiness and realised benefit matters: remaining living population and private wealth must be sufficient for viable trips. Threshold reachability has a diminishing-arrival / decay asymptote; time to satisfy it rises steeply near the ceiling. The table is a diagnostic sensitivity sweep, not evidence that reducing legitimate requirements is safe.
## Finding 2: startup release has a non-monotonic interaction with amplitude
Same T800, H4, 48+48 reserve pools, no extra resources, strict startup. Theoretical no-trip uninterrupted forced-unresolved path; actual transitions stop this hypothetical. Advance A moves release forward rather than adds budget.
| early release advance | initial confirmation cap | earliest threshold t | peak W in forced-unresolved path | random survival % free | relapse survival % free |
|---|---:|---:|---:|---:|---:|
|0|4|never|792|0|0|
|1|4|never|792|0|0|
|2|4|never|792|0|0|
|4|4|never|792|0|0|
|8|2|6|951|3.49|35.78|
|8|4|3|824|1.98|59.58|
|8|8|never|793|0|0|
|16|4|3|1286|3.70|60.10|
The theoretical peak for A8/A8C2/A16 assumes forced unresolved after passage; actual behavior changes after passage. For A8C8, actual never attains in all 768 runs, all extinct at round48. Same release cap and reserve as A8C4; different request maximum:
- Cap8: high-grade samples 8,2,1 in initial three rounds. At next decisions W656,753,760; after that slow incremental arrival, max793.
- Cap4: high samples4,4,3, W353,650,824; crosses after three completed rounds.
- Cap2: high samples2,2,2,2,2,2, W202,372,514,634,735,820; crosses after six rounds. 
The initial strong pulse has decayed before subsequent measurements accumulate. Identical total budget and initially released capacity do not guarantee accumulation. This is a genuine non-monotonic pulse-width/time-profile response, not a claim that underpowered sensing is better in general. In free relapse, A8C2 -23.80 [-27.55,-19.76] survival points vs A8; A8C8 -59.58 [-64.56,-54.43]. A16 only +0.52 [0.00,1.56] vs A8 in relapse, with additional spent 0.80 [0.39,1.00] mean units. In random A8C2 vs A8 +1.51 [-0.65,4.06] (not distinguishable) and A16 vs A8 +1.72 [-0.52,4.53] (not distinguishable).
## Finding 3: bootstrap success is not sustainable operating success
Random recovery, free coordination. Retain threshold800 for all shown. First attainment100% in all arms below except original strict. Distinguish passage from positive estimate; after passage, persistent poor conditions may correctly keep action closed, physical evidence vanishes, and W decays below threshold again.
| policy | time to first attainment | ever favorable % | unresolved rounds | final survival % | sensor cost | net |
|---|---:|---:|---:|---:|---:|---:|
|strict control|never|0|48|0|75.81|-75.81|
|A8 startup-only|3|14.06|41.62|1.98|75.84|-5.67|
|A16 startup-only|3|32.81|33.73|3.70|78.38|93.20|
|A8C2|6|25.00|38.16|3.49|76.47|106.00|
|StartH6|10|18.75|41.19|2.27|76.23|63.20|
|StartH8|8|15.62|41.67|1.48|75.69|-21.83|
|HoldH6|10|87.50|19.42|3.75|63.67|209.58|
|HoldH8|8|82.81|15.22|4.45|55.94|230.86|
|Fast24|6|96.88|17.20|7.97|81.58|419.23|
|A8Recur|3|92.19|19.61|7.37|82.50|362.39|
|permissive bootstrap c4_pace_hi1|~1.02|100|7.64|17.99|74.91|965.97|
A8 vs A8Recur (same initial release advance, recurrence availability, no additional reserve): +5.39 [2.79,8.31] survival points, -22.02 [-24.92,-19.03] unresolved rounds, +368.06 [158.05,608.42] net, +6.66 [4.50,8.84] total measurement cost. The pure startup burst crossed successfully but 100% re-entered unresolved with little actual favorable access (only14.06% ever positive supported). Recurrent advance makes subsequent evidence capacity reachable; cannot avoid eventual reserve exhaustion. Fast24 vs A8 +5.99 [2.94,9.32] survival, -24.42 [-27.88,-20.66] unresolved, +424.91 [204.65,679.72] net. A8C2 and Fast24 identical in free relapse (both early confirmation2/round until first crossing, no additional contingency needed in their realized path under these seeds) but differ in random when future availability matters. A8Recur and Fast24 paid random survival1.98 and2.21 respectively (permissive bootstrap6.43), no claim they dominate prior architecture; constraints matter.
Longer startup-only memory also reaches W faster than H4 strict, then immediate switch to shorter memory can destroy adequacy; maintaining H8 reduces uncertainty in random vs StartH8 (-26.45 [-28.89,-23.89] rounds) and improves survival +2.97 [.89,5.37] while reducing spend19.75 units. But free relapse HoldH8 20.16 vs StartH8 24.53% (-4.38 [-5.31,-3.36]), consistent with timeliness tradeoff. A8 startup in relapse where initial environment is clear obtains favorable gate after t3, 59.58% survival, while same A8 in random poor startup only1.98%. Even so initial full permissive bootstrap better survival in prior control (91.22% free relapse, 17.99% random), but different risk and consent implications. Strict startup does not necessarily warrant loosening valid confidence standards; adequate observations and material runway are needed without presuming earlier action permission.
## Structural Informatics implications
1. Reachability is a prerequisite to logical correctness: a state can be mathematically attainable yet practically unreachable because the available time, acquisition capacity or resource runway is insufficient. Model *time to attain*, not just maximum. Do not rely on resources generated after a gate if those resources are already needed to cross it.
2. Acquisitions must overlap temporally in the active decision evidence window. Same quantity and quality of information, arranged differently in time, can have very different usable evidence mass. Budget, release horizon, burst width, fidelity, decay, operating requirement, and action window are independent interacting dials. A startup surge has an intermediate effective range.
3. Bootstrap transition out of uncertainty is separate from sustaining a stable operating state. Before committing to a changed rate/shorter memory, evaluate evidence after transition, continued capacity for re-confirmation, and reserve/runway. Recurrent unresolved state must have a permitted exit mechanism. Re-evaluate the complete sequence instead of treating one successful transition as proof of viability. This extends ESCP, minimum necessary capability, BTA and CBPR reasoning; a data criterion alone never grants new mandate.
4. Candidate planning record: justified evidence requirement; independently attainable W(t) under authorized information pathway; acquisition/expiry budget; time before required decision/resource loss; remaining execution capability at predicted crossing; environment-dependent favorable margin; fallback/recovery and repeatability. Feedback and repeated gating need explicit lifecycle tests.
## Next
Test a separate material-runway dial: pre-funded survival/maintenance reserve with no unauthorized trip execution, budget protected and fully accounted, under a reachable confirmation schedule and bounded recurrent confirmation. Vary runway duration and evidence release in a factorial matched test; compare startup favorable/poor and relapse to isolate how resource backing permits epistemically cautious policy without starvation, plus renewal of confirmation funded only by actual surplus with explicit allocation. A startup reserve cannot compensate for mathematically impossible evidence. Preserve ethical constraints and do not conflate reserve with authority. Later gradual/staged transition in memory or acquisition compared to abrupt switch; check evidence and cost after transition.
## Limitations/reproduction
Severe synthetic ecology, 60 founders and 48 rounds with arbitrary 800 evidence activation threshold, known calibration, binary independent fictional sensors, no staff cost beyond token expenditure, finite non-replenishing budget, no reproduction. Evidence weight does not depend on positive versus negative sign; supported favorable estimates require additional margin check. Theoretical forced-unresolved curve ignores extinction, does not assume any physical gains and is only checked up to first actual attainment/cessation; its later peak is not actual model trajectory. For some means unresolved counts include the tail after extinction, and conditional latencies explicitly exclude missing events. Exact zero survival is property of these model parameters not prediction for real communities. No real universal amplitude or threshold inferred. Reassemble raw NPZ using sorted .part-*; verify RAW_SHA256SUMS.txt; python analyse085.py, reachability085.py and bridge085.py. Fresh run python model085.py. NumPy/Python3. Gzip deterministic.
