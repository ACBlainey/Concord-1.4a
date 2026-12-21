# V061 — Dependency diversity and the Legacy Ladder

21 December 2026. Research originator: Alexander C. Blainey. Implementation and analysis: AI-assisted development. Protocol was registered in the repository before execution and has been preserved unchanged.

## Findings

The independent legacy route preserved valid remote region information during a simulated shared-board outage. A fallback retrieval timer using the same failed board produced identical coverage to loss of the legacy route. Immediate peer availability exceeded healthy advanced-board information coverage in every one of the eight seed-set × renewal × aid contexts for each duration (two spatial scales jointly represented). This was not a robust survival advantage.

All 1,760 preregistered 400-tick runs completed: 11 policies × 2 spatial scales × 2 renewal amplitudes × 2 aid caps × 20 seeds. All 305 tests passed (301 inherited + 4 new tests). Exact healthy V060 bridge summary reproduction: 80 of 80, disregarding only seed-set classification. Matching of pre-outage full telemetry (except query-reason attribution and new counters), founder/weather/opportunity signatures and exogenous renewal trajectories: 1,760 of 1,760. Nested 65/55% renewal checked on each tick for 40 scale/seed combinations.

The following is the arithmetic mean of eight within-context pooled coverage ratios, not a pooled ratio of all agent-ticks. Coverage is the proportion of surviving agent-ticks with a regional report no more than 20 ticks old.

| Policy | 40-tick outage | 80-tick outage | Final 20 ticks of 40-tick outage | Final 20 ticks of 80-tick outage |
|---|---:|---:|---:|---:|
| Unaﬀected healthy T21Foff | 66.79% | 58.53% | 67.41% | 32.64% |
| Lost | 15.67% | 11.60% | 0.00% | 0.00% |
| Same-board timer | 15.67% | 11.60% | 0.00% | 0.00% |
| Peer archive (25 tick delay) | 24.35% | 34.19% | 34.62% | 58.06% |
| Peer dormant (5 tick delay) | 64.82% | 64.64% | 86.48% | 58.52% |
| Peer ready (no delay) | 75.12% | 72.76% | 85.82% | 61.49% |

Peer-ready coverage exceeded healthy in 16/16 duration-contexts and lost in 16/16. Peer-dormant exceeded healthy in 2/8 short and 8/8 long contexts. Fresh seed-cluster percentile intervals for immediate peer minus lost outage coverage were positive in all eight context-duration cells (lower bounds 48.1–57.9 percentage points, upper bounds 59.2–65.2 points). Two spatial scales were jointly resampled per seed, 2,000 replicates, no multiplicity correction.

Mean logical operation-proxy rates per 1,000 live agent-ticks (publication attempts + queries + board replies + attempted peer copies):

| Policy | 40-tick | 80-tick |
|---|---:|---:|
| Healthy | 342.91 | 358.37 |
| Lost | 288.15 | 300.24 |
| Timer | 288.15 | 300.24 |
| Peer archive | 282.18 | 264.83 |
| Peer dormant | 250.29 | 240.07 |
| Peer ready | 242.78 | 234.53 |

The ready peer route increased measured information coverage despite fewer logical operations than healthy during this outage interval. It did not imply lower real-world resources or energy: the operation proxy is unweighted and no physical communication cost/provisioning is simulated. Query attempts continue during outage, and direct deliveries can satisfy the stale predicate and reduce failed queries. Board queries and peer communication have different scopes and payload opportunities. V061 does not compare standalone peer and board networks across a full healthy life cycle, so it cannot demonstrate that earlier direct communication is generally superior.

Final horizon survival (out of 160 runs per policy) for healthy, lost, timer, archived, dormant and ready was respectively 68.125%, 72.5%, 72.5%, 71.875%, 73.125%, 71.875% for 40-tick comparison; and 68.125%, 72.5%, 72.5%, 71.875%, 75.0%, 70.0% for 80-tick comparison. Mature cohort mean lifespan ranged narrowly from 54.2 to 54.5 ticks. The bootstrap contrasts were mixed for survival and lifespan, including some negative lifespan contrasts. A gain in measured information coverage is not proof of a gain in physical survival or decision quality.

## Architecture

The shared service fault disables board queries' payload and publication commits during ticks 81–120 or 81–160 inclusive, while retaining aging/pruning. The timer uses inherited F20 throughout and retains the adaptive stale trigger; it cannot bypass the failed service. Peer policies invoke the exact V051 ScheduledWorld addressed sending routine (same cadence, range, recipient choice, inbox cap, local observation payload and novelty gate), using a distinct admission ledger and counters. The final outage tick makes no new direct sends; pending deliveries can be received on that tick and do not extend across restoration. Board and peer receipts use the inherited World receive and memory semantics. In addition to the inherited physical invariants, transport accounting checks separate admission, drop, receipt, recipient-death loss and pending counts, and board write, expiration and query identities. No changes were made to ecology, transfer, reproduction or planning.

The result gives controlled within-model evidence for a distinction between redundancy of a controller and redundancy of the dependency path that realizes a capability. Operational obsolescence does not imply resilience obsolescence. Independent legacy routes may preserve or even enlarge a particular evaluation dimension when the successor service fails. Independence is relative to the selected fault; this does not establish independence from common power, physical habitat or other infrastructure failures.

## Reproducibility

Python 3, NumPy for analysis. From this directory:
- `python -m unittest discover -q`
- `python run061.py` (WORKERS defaults to 8; per-configuration checkpoints are resumed)
- `python analyse061.py`

Exact inherited V060 source modules are retained alongside the new V061 files. The inherited model VERSION string is 0.45.0 (unchanged physical core); the experiment version is V061. The four bridge CSVs are exact V060 healthy reference summaries, used for automated reproduction checks. Forty-four compressed JSON configuration bundles contain 40 runs each, per-run final full summary, 401-tick selected cumulative traces, founder and actor lifetime outcomes, opportunities and facilities, 20-tick sampled full telemetry, matched pre-outage and exogenous signatures. TRACE in run061.py defines the column ordering. The bundle manifest records file SHA-256 and size. Matched checks, phase outcomes, per-tick aggregate curves, paired contrasts and fresh bootstrap results accompany the source. The archived results are sampled full telemetry plus full-tick selected traces, not full world-state snapshots.

The peer readiness delays (0/5/25 ticks) are stipulated and fault detection/activation is perfect; no repair process, independent route provisioning or common physical failures are modelled. No fabricated fitness/energy bonus is provided. Findings concern model behaviour only, not evidence of actual telecom outage probability or superiority.

## Next experiment

V062 should isolate ordinary standalone peer communication vs shared-board communication under identical full-horizon conditions, followed by amplitude sweeps over peer readiness latency and the costs of retaining independent legacy routes. This will help distinguish the coverage benefit of peer connectivity from its role as fault-specific resilience and test real tradeoffs instead of assuming that more redundancy is always optimal.
