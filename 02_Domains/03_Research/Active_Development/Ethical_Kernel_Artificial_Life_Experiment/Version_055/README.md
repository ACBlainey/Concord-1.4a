# V055 — Polling × shared-memory retention

Completed 21 December 2026. Registered design at commit 5bc1f49d832cb7a4782fcec2909ed9d7ee817033 before comparative execution. Continuation of V054; A.C. Blainey's question about alternative civilisational communication developments motivates the work. No claim of historical novelty or necessary historical progression.

## Design and verification
Three poll intervals (3,5,10) crossed with five retention durations (1,3,5,10,20), 15 policies. Publication remains opportunity-gated on the same five-tick slots; public records committed at tick end, no same-tick access, fixed 7×7 sector, 8+8 topics, observation age ≤20 ticks and opportunity expiry. Only poll_period and retirement vary; the physical and planning engine unchanged; P5 classes are exact V054, P10R01/P10R20 exact older V053 classes. 400 ticks, 65/55% ordinary renewal, aid 0/4, both geography scales, variable winter/expiry rotation. Bridge 1001–1010, fresh 1101–1110. 2,400 observations, 2,000 new, 400 verified archived V054 bridge. 132 input blobs matched archived Git hashes (52 reference/source blobs, 80 comparison inputs). All 284 automated tests passed, including three crossed tests for exact classes, retention/semantic boundary and matched sample. All 2,000 new runs verified invariants, all 2,400 comparisons matched environmental signatures and renewal trajectories, 40 nested renewal checks. Two geography scales per seed resampled together; contexts sharing seeds are not independent. 480 bundled history files verified byte-for-byte against local originals.

## Primary registered timescale test
Earliest *tested* retention attaining ≥90% of the positive 1-to-20-tick coverage gain, separately for eight matched seed-set × renewal × aid contexts per poll:
| Poll | Earliest = 5 | Earliest = 10 | Earliest = own poll | Own-cycle fraction of 1→20 gain |
|---|---:|---:|---:|---:|
| 3 | 5/8 | 3/8 | 0/8 | 80.3–89.9% |
| 5 | 8/8 | 0/8 | 8/8 | 91.1–101.6% |
| 10 | 4/8 | 4/8 | 4/8 | 101.3–111.3% |

All 24 gains positive. 12/24 earliest=own poll, 4/24 earlier, 8/24 later. Across the eight matched contexts, earliest retention nondecreasing with poll in five, strictly increasing in none, constant in two. Absolute five ticks explains 17/24 earliest thresholds, ten ticks 7/24; a simple one-to-one scaling rule is not supported. Important: threshold is relative to endpoint gain, not the global maximum; shorter polling has higher 1-tick baseline, so a small coverage difference yields a larger fractional difference. Three-tick retention retains 94.7–97.2% of absolute 20-tick coverage despite failing the relative 90%-gain screen. Five-tick saturation reproduced in both sets. At ten-tick polling, ten-tick coverage exceeds twenty-tick coverage in all eight comparisons (coverage ratios 1.008–1.066). This is a population/action/learning feedback result, not proof that removing records always increases utility.

Coverage ranges over eight separate set/context cells (percent of covered agent-ticks, not CIs):
| Poll | R=1 | R=3 | R=5 | R=10 | R=20 |
|---|---:|---:|---:|---:|---:|
| 3 | 57.7–59.8 | 75.5–78.3 | 78.5–80.2 | 79.6–82.0 | 79.6–82.4 |
| 5 | 37.6–40.1 | 66.8–70.0 | 74.5–77.4 | 76.5–79.2 | 76.2–78.4 |
| 10 | 25.4–26.7 | 49.5–52.5 | 59.7–61.8 | 64.9–67.5 | 63.1–65.0 |

## Workload and information age: matched own-cycle policies
Ranges across the eight seed-set × context cells:
| Poll/R | Coverage | Query yield | Origin+query rate/1k pop ticks | Logical operations/1k | Mean board records | Fresh regional observation age | Remote target report age |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3/3 | 75.5–78.3% | 43.7–45.3% | 462.5–464.9 | 605.8–613.0 | 5.5–7.3 | 10.63–10.71 | 6.88–7.07 |
| 5/5 | 74.5–77.4% | 58.3–62.1% | 331.0–334.2 | 447.4–453.8 | 7.1–10.0 | 11.12–11.18 | 7.50–7.69 |
| 10/10 | 64.9–67.5% | 70.7–73.7% | 233.2–235.0 | 303.9–305.7 | 11.7–15.7 | 12.07–12.17 | 8.30–8.69 |
| 5/20 reference | 76.2–78.4% | 70.4–73.6% | 331.2–333.2 | 470.6–475.6 | 16.8–23.4 | 12.06–12.13 | 7.97–8.27 |

Three/three vs five/twenty: coverage 96.3–101.4%, record-ticks 27.8–33.6%, origin+query rate 139.2–139.8%. Lower memory at cost of more queries; not a common energy budget. Ten/ten vs five/twenty: coverage 83.1–88.6%, origin+query 70.2–70.7%, record-ticks 60.2–80.3%. Lower logical workload but weaker coverage. Alternative architectures are conditional trade-offs, not demonstrated interchangeable solutions. Physical survival differences not universal: 3/3 survival 55–90%, 5/5 40–95%, 10/10 45–90%, 5/20 25–80%.

## Registered joint screens
For shorter retention versus same-poll 20, six criteria: ≥95% coverage, occupancy and mature lifespan, survival within 5pp, ≤110% origin+query rate, ≤80% record-ticks. Cells passing all six across bridge and fresh (out of four contexts):
| Poll | R1 | R3 | R5 | R10 |
|---|---:|---:|---:|---:|
| 3 | 0 | 1 | 2 | 4 |
| 5 | 0 | 0 | 3 | 2 |
| 10 | 0 | 0 | 0 | 2 |
The 3/10 candidate passes all eight set/context comparisons, thus all four shared contexts. This is a conditional improvement relative to its own 3/20 control, not universally best. 5/5 repeats three passing contexts (65% both aid settings, 55% aid4); 55% no aid fails bridge, preserving V054's failure signal. Across own-cycle policies vs 5/20, 3/3 fails origin/query rate in all contexts and 10/10 fails coverage in all contexts; 5/5 passes three. Total 14/56 registered shared candidate comparisons (48 same-poll plus 8 cross-poll contrasts, 5/5 counted in same-poll group). Gates are descriptive, not formal equivalence tests.

Fresh cluster bootstrap: 2,000 paired seed draws with both scales, ten independent seed clusters. Coverage difference 20 vs own-cycle has positive descriptive intervals in all four P3 cases, three of four P5 cases, negative in two P10 cases, and includes zero in two P10 cases. P10R10 vs P5R5 coverage intervals negative in all four fresh contexts; P5R5 vs P3R3 intervals negative in two of four, include zero in two. Survival intervals comparing the three own-cycle policies include zero (one interval touches zero); rare context-specific contrasts against 20-tick references differ. All within-poll 20-vs-own-cycle record-ticks intervals positive. No multiplicity correction; no general claims on survival or exact optimality.

## Structural Informatics interpretation
The relative-timing hypothesis is refined, not confirmed: persistence should be interpreted jointly with publication, retrieval, semantic expiry, movement and practical decision lifetime. Publication was fixed at five ticks, so the contribution of birth of information vs polling cannot be isolated yet. Absolute five-tick threshold is common while quicker polling moves the relative endpoint baseline. Phase alignment with publication, report coalescing and behavior feedback are possible explanations, not measured causal mechanisms. More retention can increase exposure to older information, alter rankings and agent choices, and reduce actual coverage despite a larger availability window. Shared boards with different timings are potential valid architectural alternatives depending on resource costs and objectives; no historical novelty claim.

Next proposed V056: cross publication cadence with polling cadence at controlled retentions, preserving truth and semantic freshness constraints. In particular align vs de-align periods and isolate origin, retrieval and utility; then selective differentiated retention/ranking (agent-available information only), compare to fixed controls with new seeds. Later price communication, memory and processing separately with explicit resource-cost tradeoffs rather than treating each logical operation as equal.

## Reproduction
Run python -m unittest discover -q, or bash run_all055.sh (WORKERS optionally set). All job parameters in jobs.txt. Example python compare055.py --scale fine --amplitude 65 --policy P03R03 --out comparison_fine_065_P03R03. python analyse055.py reads sibling V054 matching controls and local current raw data, directly from gzip bundles if data files not extracted. Each comparison directory retains summary.csv, manifest.json, and trajectories.tar.gz containing eight gzip CSVs (founders, lifetimes, episodes, facilities, sampled time series, windows, population and renewal trajectories). python verify_bundles.py validates structure, gzip readability, summary count and byte equality if unpacked data present; logs/bundles.log records individual SHA256. Compressed contrasts and paired contrasts can be decoded normally. Temporary deterministic checkpoints omitted. Earlier versions unchanged. Limitations: no priced operations, fixed source cadence and local scope, ten seed clusters per set, simulated ecology, publication-phase coupling and end-of-life censoring. No claim of causality between age/coverage and survival.
