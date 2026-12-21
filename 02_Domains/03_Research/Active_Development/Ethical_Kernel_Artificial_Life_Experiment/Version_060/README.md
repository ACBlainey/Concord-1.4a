# V060 — Legacy Ladder under retrieval-controller failure

21 December 2026 | Ethical Kernel Artificial Life Experiment | A.C. Blainey

**Outcome:** The earlier periodic retrieval mechanism, counterfactually redundant in healthy V059 operation, is no longer redundant when adaptive demand evaluation fails. During an 80-tick outage, loss of the earlier mechanism results in zero measured valid remote-region information coverage in the last two 20-tick windows in all eight experimental contexts. All retained legacy tiers preserve nonzero coverage; faster reactivation preserves more, and a five-tick dormant activation closely approaches hot standby. Physical survival and occupancy do not exhibit a reliable corresponding improvement in this particular model. This demonstrates a conditional information-capability resilience result, not proof of catastrophic physical collapse or universal retention economics.

## Provenance and execution

Prior V059 result d27e2cdfc22fbfdca27707036c10ce06c92cbe22. Protocol registered before comparative execution: 0118c052bdd7a01fb1d01b3916dc5fe9d49baca6. 301 automated tests passed. 1,440 new matched observations, 80 exact V059 healthy bridge summary reproductions (excluding only seed-set label), all 40 nested renewal and 1,440 pre-outage checks passed. 36 configurations with 324 compressed histories verified byte-for-byte against local originals. All seeds, weather/pulse signatures, founder signatures, query/accounting and conservation checks passed. Source verified against prior Git blobs; earlier versions unchanged. Reproduce using bash run_all060.sh with NumPy installed and exact archived Version_059 exposed as sibling V059, as expected by analyse060.py. All underlying traces used for registered analysis retained. No physical communication energy cost or legacy upkeep cost assigned.

## Design

V059 T21Foff as exact healthy control. Both geographical scales, 65/55% ordinary renewal, aid caps0/4, 400 ticks, variable winters and expiry rotation. Bridge seeds 1501–1510, fresh1601–1610. The new state-dependent stale trigger is disabled (false sufficiency) at ticks 81–120 or 81–160. The first-query trigger and cooldown3, semantic expiration, publication5/retention10, shared board, reply service, and planning/ecology continue to operate. Earlier F20 elapsed-time timer is independently available according to tier:
- lost: no timer;
- archive: activation 25 ticks after onset;
- dormant: 5 ticks after onset;
- hot: always available (F20 is action-equivalent to off while healthy in V059).
Archive and dormant activate only during outage after their specified delay. Timer can use retained last-query time and board; if overdue, query immediately on activation, then interval20. Adaptive trigger resumes after outage. Fault detection and latency are exogenous, perfect; not an empirical reconstruction cost or distributed activation. Healthy control and all arms identical pre-outage substantive per-tick counters. The test disables this particular controller, not board infrastructure or all communications; retention cannot help shared dependencies that fail identically.

## Registered results

Unweighted means of eight unpooled seed-set × renewal × aid context estimates, each of 20 matched runs (ten seeds × two scales). Coverage is eligible agent-ticks with at least one valid remote regional report, not truth/complete information, actual decisions, or all modes of communication. Query rates per 1,000 population-ticks. Physical population ratio = pooled exposure-time occupancy relative to matched healthy arm by context. Final survival = nonextinction at tick400, not survival of every organism.

| Outage | Tier | Coverage % | Context range % | Query rate | Occupancy vs healthy % | Survival at outage end % | Final survival % |
|---|---|---:|---:|---:|---:|---:|---:|
|40|Healthy|68.36|61.49–71.36|153.88|100|88.75|67.50|
|40|Lost|34.37|33.08–35.81|15.45|100.00|88.12|67.50|
|40|Archive|38.94|36.44–42.02|28.55|100.01|88.12|68.12|
|40|Dormant|47.48|44.20–51.31|51.48|100.32|89.38|68.75|
|40|Hot|47.64|44.33–50.84|51.67|100.35|88.75|68.12|
|80|Healthy|59.64|50.87–64.63|176.11|100|85.00|67.50|
|80|Lost|25.40|24.32–26.16|11.42|99.63|85.00|67.50|
|80|Archive|33.24|29.98–37.46|34.22|99.70|85.00|68.12|
|80|Dormant|39.47|35.54–44.33|51.22|100.54|86.25|69.38|
|80|Hot|39.59|35.63–43.98|51.35|100.53|85.62|68.75|

Conditional coverage rescue fraction relative to healthy-minus-lost deficit (range across contexts): archive 7.67–20.07% (40) and 14.24–30.66% (80); dormant 29.56–45.74% and 33.55–48.19%; hot 29.95–44.79% and 33.87–48.61%. The five-tick dormant arm preserves nearly the same mean coverage as hot (0.16 and 0.12 percentage point differences). Hot and dormant are not exactly identical; no equivalence or cost optimality claim. The timer is due only after a 20-tick query gap, so a short activation delay can overlap residual time before triggering; retained observations continue aging. This explains why delay need not translate linearly into coverage loss, though latency thresholds need their own amplitude experiment.

### Measured capability collapse and restoration

80-tick outage. Unweighted mean coverage in 20-tick windows (ending tick shown):

| Window end | Healthy | Lost | Archive | Dormant | Hot |
|---:|---:|---:|---:|---:|---:|
|80 (pre)|75.93|75.93|75.93|75.93|75.93|
|100|67.79|38.03|38.03|47.80|48.00|
|120|69.71|23.42|41.29|46.20|46.23|
|140|36.93|0|18.98|19.15|19.16|
|160|32.95|0|14.81|14.86|14.84|
|180 (restored)|57.75|58.10|58.74|58.74|58.48|
|200|74.65|74.83|75.37|76.20|76.20|

Both final outage bins have zero covered agent-ticks in every lost-tier context, not just zero rounded mean; lost groups had eligible live agents. This is collapse of the measured regional report capability under the failure, not all communication or survival. All retained tiers preserve nonzero coverage in every context's outage bins. Healthy coverage also fluctuates substantially with season/environment; matching by time is essential. After exogenous controller restoration, coverage recovers to >=95% matched healthy for the first completed 20-tick window in all archive/dormant/hot 80-tick contexts, and 7/8 lost (remaining 40 ticks). For 40-tick outage, lost 3/8 at 20, 3/8 at 40, 2/8 at 60; archive 4/8,3/8,1/8, dormant/hot 3/8,4/8,1/8. All reported recovery windows attained criterion before horizon; measure is not physical recovery or individual recovery. Return to near matched coverage after restoration does not eliminate accumulated outage losses.

### Physical limits and paired intervals

Outage occupancy ratios vary near 1 in all tiers (e.g. 80 lost 96.98–103.31%, dormant 98.72–103.99%). Full-horizon survival means 67.5–69.38%; mature life means around 54.5 ticks; no stable physical ordering. Local foraging, surviving plans and continuing aid/board functions remain available. This experiment does not demonstrate population collapse from losing this particular timer, or strong survival gains from retaining it.

Fresh paired cluster bootstrap (2,000 draws, ten seed clusters with scales resampled together, contexts share seeds, descriptive intervals without multiplicity correction). All three legacy arms vs lost have increased outage coverage with all four fresh context intervals above zero at both durations:
- 40: archive +3.98–7.26pp, dormant +11.56–16.55pp, hot +11.76–16.08pp.
- 80: archive +6.16–12.01pp, dormant +14.29–18.88pp, hot +14.60–18.54pp.
Outage population, final survival and mature lifespan effects small and variable, with intervals often including zero; some exactly zero (same paths) or a few tiny endpoint differences. No inference of physical equivalence or measured benefit-cost ratio. Full paired contrasts and 20-tick/per-tick curves retained. Recovery metric is first completed 20-tick window with pooled coverage >=95% healthy in same window; population ratio recorded concurrently. Not evidence of individual recovery or resurrection.

## Structural Informatics and Legacy Ladder

A.C. Blainey's proposed distinction between operational redundancy and resilience redundancy is supported conditionally at an information-capability level. V059 showed identical normal actions with/without the legacy timer. V060 shows that its removal increases the depth of capability regression under failure of the newer mechanism. An older mechanism may therefore have negligible marginal value in the normal operational state but material marginal value in a degraded state. Regular use/traffic is not evidence of independent contribution; lack of independently attributable activity at normal operation does not prove lack of contingency value. Distinguish knowledge retained, functional implementation, activation latency, independent dependencies, residual capability lifetime and recovery cost. Preserving instructions alone is not equivalent to recoverable implementation.

This finding depends on the shared publication/read path and clock surviving. A redundant retrieval method relying on the same board cannot rescue a destroyed board. Activation and reconstruction latency are controlled proxies and storage/maintenance costs are unpriced. The next step is **dependency diversity**: introduce a board-service failure, compare an intact timer-only legacy against a genuinely separate direct local exchange implementation from earlier versions, then evaluate activation delays and costs. Separate common-mode negative control from controller failure so independent fallback utility is measurable. No claim that a legacy should be retained indefinitely.

## Evidence

PROTOCOL.md, legacy060.py, compare060.py, analyse060.py, test_legacy060.py, run_all060.sh, verify_bundles060.py, archive_inputs.json, jobs.txt and inherited source; outcomes.csv, phase_outcomes.csv, window_outcomes.csv, recovery.csv, contrasts.csv, paired_contrasts.csv.gz, phase_curves.csv.gz, fresh_cluster_bootstrap.csv, preoutage_checks.csv, healthy_bridge_reproduction.csv, exogenous_signature_checks.csv, renewal_nesting_checks.csv. 36 comparison directories contain summary.csv, manifest.json, trajectories.tar.gz containing nine compressed CSV histories including 401-tick phase trajectories. logs/tests.log, logs/runs.log, logs/analysis.log, logs/bundles.log.
