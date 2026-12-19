# Version 041 — Bounded deferred structural development demand

Concord Ethical Kernel Artificial Life Experiment — 19 December 2026. See the [registered protocol](PROTOCOL.md), committed before comparative trials. Local V040 baseline code was verified against the published Git blobs. V040 and earlier versions remain unchanged.

## Intervention

All arms retain V040 feasibility-aware split reserve accounting: live population N, per-person continuity target P, existing physical inventory capacity K=N*preservation_capacity and qualifying-stock requirement (N+1)*P for one prospective member. On a suppressed infeasible issuance candidate, the treatment remembers one aggregate deferred requirement. Repeated candidates coalesce without extending its lifespan; the record requests no resources while infeasible. At each subsequent tick start, after normal request expiry, review current N, horizon, target and qualifying stock. At feasibility, convert to an ordinary pending request only if stock is insufficient; otherwise close as stock-ready. A fresh valid request or birth closes the record; it expires if still infeasible at the next regime boundary, and closes on observed extinction. No resources, storage, capacity investment, weather information, reproduction permission or individual intelligence are added.

A stock-ready closure is not a birth or proof of satisfaction of the underlying development need: it means only that the aggregate accounting condition for one prospective member is met at review. Neither local access, an eligible parent, subsequent stock retention nor actual reproduction is guaranteed.

## Matched results

Each row pools both landscapes, both mobilisation modes and ten seeds (40 five-year matched trials). Control is V040, treatment adds deferred planning.

| Calendar | Policy | Survival both /40 | Population-ticks both | Final population both | Preservation cost both |
|---|---|---:|---:|---:|---:|
| unrestricted | fixed | 40 | 10,734.925 | 14.775 | 1,393.850 |
| unrestricted | latest-winter | 35 | 13,045.075 | 16.025 | 1,483.950 |
| unrestricted | risk-sensitive | 37 | 12,677.225 | 17.275 | 1,505.525 |
| seasonal | fixed | 40 | 10,734.925 | 14.775 | 1,393.850 |
| seasonal | latest-winter | 40 | 9,737.375 | 10.050 | 1,111.950 |
| seasonal | risk-sensitive | 40 | 10,458.025 | 12.125 | 1,250.550 |

All 240 paired population trajectories are identical at every tick; measured material summary outcomes including births, deaths, cumulative and peak population, survival, stock, expiry, consumption and processing costs match. Harsh-winter and post-harsh recovery outcomes match. Actual expansion requests, fulfillment and accumulation checks are unchanged.

### Lifecycle of the new structural record

Totals across 40 unrestricted treatment runs per policy:

| Policy | Created | Repeated candidates coalesced | Stock-ready closures | Extinction closures | Pending at tick 400 | Converted requests |
|---|---:|---:|---:|---:|---:|---:|
| fixed | 200 | 18,360 | 160 | 0 | 40 | 0 |
| latest-winter | 94 | 8,779 | 84 | 1 | 9 | 0 |
| risk-sensitive | 134 | 12,147 | 123 | 2 | 9 | 0 |
| **Total** | **428** | **39,286** | **367** | **3** | **58** | **0** |

The distinct records and coalesced candidates account for all 39,714 suppressed issuance candidates. They are not separate messages or individual commitments. There were 24,892 tick-start reviews. No record was merged, closed by birth, or expired at an infeasible review boundary. No converted request was issued, so no converted-request fulfillment, lapse or extra-deposit outcomes were observed. Seasonal arms created no records.

All 367 stock-ready closures occurred at position 0, the first tick of the early planning regime. When feasibility returned, existing qualifying stock already met (N+1)*P. The regime change can reduce the per-member target P and shortens H, admitting some additional nearer-expiry lots. No additional accumulation was needed in these trials. This does not establish optimality of reserve allocation or individually fulfilled developmental intent.

The post-trial paired sampled-field audit found only six differing fields, all new telemetry: deferred_created, deferred_coalesced, deferred_reviews, deferred_ready, deferred_extinct and deferred_pending. Every shared V040 sampled field matched. The activation branch was exercised by synthetic unit tests but **never activated in the comparative trials**. Its material effect in reachable activation conditions remains unevaluated.

## Structural Informatics implications

- Retained need, structural feasibility, resource availability, actionable accumulation demand and fulfilled development are distinct states. A need's feasibility does not imply that any further accumulation work is needed.
- Existing continuity planning can incidentally provide development readiness when governing constraints relax. Here the higher late-period reserve target and changed early-period qualification conditions mean every feasible deferred review is stock-ready.
- V040 showed that inappropriate signals can be materially inert; V041 shows a preserved requirement need not lead to additional action. The correct coordination result may be informed non-intervention.
- This is an ESCP boundary. The activation branch never became necessary in the predefined resource/preservation regime; we have not tested its material value in activation contexts. No inference that deferred planning is never useful.
- Cross-domain hypothesis: a facility may defer structurally blocked expansion and at a later valid review discover that existing continuity inventory already covers the feasible increment. The record can explain readiness without generating unnecessary work. This is a model hypothesis, not empirical organisational evidence.

## Validation and reproduction

480 simulations passed per-tick conservation and matched V040 founder signatures, pulse schedules and weather. All 240 baseline runs and 120 seasonal treatments matched full archived trajectories and shared 20-tick data; all 120 unrestricted treatments matched ticks 0–20. Post-trial analysis verified full trajectory and material-summary equivalence for all 240 pairs, and separate tick-level event timing. All 247 Python unit tests passed (238 inherited plus nine new), including synthetic activation, coalescing, stock-ready closure, expiry, extinction, fresh-request merge and converted-request lapse. A verified 300-tick unrestricted treatment replay passed mocked Node DOM/canvas controls; no manual browser review was performed.

Run from this directory: `python compare.py --scale fine --climate moderate --mode joint --v40 ../Version_040 --out reproduced_fine_joint` (repeat for both scales and modes), `python -m unittest discover`, and `python analyse.py` against the four standard output directories. The separate `python derive_events.py` with the 240 treatment checkpoints reproduces the tick-level deferred transition and event-timing files. Transient full-history checkpoints are kept locally, not uploaded. Reproducible code, sampled statistics, trajectories, event records and all matched outcomes are archived. No retuning or alteration of the experimental intervention occurred.

## Suggested next experiment

Expand the evaluation space without tuning for a preferred result. V042 could vary the existing preservation-lifetime setting (24 additional usable ticks rather than 64) in a new matched experiment, holding capacity, weather, resource input and reproduction unchanged. Compare V040 suppression versus V041 deferred planning under that identical shorter-lifetime setting, testing whether structurally feasible but materially short reviews actually occur. Preserve any null or adverse outcome. Later separately test action on structural constraints through charged capacity adaptation rather than granting free capacity or treating need as mandate.
