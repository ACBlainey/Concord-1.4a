# V062 — Standalone communication architecture comparison

21 December 2026. Research originator: Alexander C. Blainey. AI-assisted implementation and analysis. The preregistered protocol was committed before comparative execution (82451353ccd88e7578e435d7325fbeb9b4a0369c).

## Results

800 new runs: five policies × two spatial scales × two renewal amplitudes × two aid caps × twenty seeds; 400 ticks each. Bridge seeds 1701–1710, fresh 1801–1810. Exact reproduction of 160 matched V061 healthy board and board-loss summaries (only policy and seed-set labels changed). 320 full pre-failure telemetry checks (board through tick 80; peer through 79), 800 exogenous signature and renewal matches and 40 nested renewal checks. The peer outage suppresses admission on tick 80 so that no delivery crosses the tick-81 boundary. Physical rules are unchanged.

### Ordinary operation

Arithmetic means of eight context-level pooled measurements (two spatial scales jointly represented in each context). Logical operations count publication attempts + queries + board replies or attempted direct copies; they are not priced resources.

| Architecture | Coverage | Operations / 1,000 live actor-ticks | Remote plans / 1,000 | Remote exploitation harvest / 1,000 | Final survival | Mature cohort mean lifespan |
|---|---:|---:|---:|---:|---:|---:|
| No communication | 0.00% | 0.00 | 0.00 | 0.00 | 66.25% | 53.87 |
| Healthy shared board | 78.73% | 327.59 | 5.89 | 48.47 | 68.13% | 54.12 |
| Healthy direct peer | 81.33% | 165.76 | 7.17 | 54.13 | 69.38% | 53.98 |
| Board outage | 75.06% | 323.54 | 5.43 | 43.70 | 73.13% | 53.98 |
| Peer outage | 77.70% | 157.63 | 6.75 | 50.81 | 60.00% | 53.83 |

Direct peer exceeded board coverage in 8/8 full-horizon contexts (1.00–3.94 percentage points). All four fresh seed-cluster intervals for peer minus board were positive (lower bounds 1.08–2.14 pp; upper 3.89–5.55 pp). It performed 49.4% fewer logical operations and generated 21.8% more remote plans per actor-tick using the means above. All four fresh context bootstrap intervals for remote-planning rate were positive. Survival and mature lifespan were mixed: one fresh 65% aid-4 survival interval for peer minus board was entirely negative, while the other three crossed zero. Local-only survival was not reliably worse in every context. No claim of universal biological superiority is warranted.

### Phase-dependent advantage

| Healthy architecture | Ticks 1–79 | Ticks 81–160 | Ticks 141–160 | Ticks 161–200 | Full horizon |
|---|---:|---:|---:|---:|---:|
| Shared board | 84.87% | 56.70% | 27.96% | 67.10% | 78.73% |
| Direct peer | 81.79% | 77.18% | 53.68% | 77.17% | 81.33% |

Board coverage exceeded peer in all eight initial-period contexts (2.63–3.45 pp); peer exceeded board in all eight later 81–160 contexts (18.04–23.58 pp) and all eight restoration-interval contexts (3.27–13.24 pp), even in the healthy controls where no communication fault occurs. Ticks 81–160 experienced much lower mean live population than 1–79: healthy board roughly 4.49 versus 42.94 organisms per tick; peer 4.37 versus 43.14. This suggests a scope/density interaction, not proof of causation: season, survival selection, resource scarcity, age of population and other variables co-vary. Board sector size 7 and peer Manhattan radius 12 are not identical access geometries, and selection, latency, persistence and operation accounting also differ. A board reader can only use its own sector's board. A sparse population may therefore face a communication partition despite a geographical peer remaining in range. The next controlled test should vary communication scope and density, not infer a density threshold from this conflated longitudinal contrast.

### Service failure

| Architecture | Healthy coverage ticks 81–160 | Failed coverage ticks 81–160 | Failed last 20 outage ticks | Healthy final survival | Faulted final survival |
|---|---:|---:|---:|---:|---:|
| Board | 56.70% | 10.71% | 0.00% | 68.13% | 73.13% |
| Peer | 77.18% | 28.09% | 0.00% | 69.38% | 60.00% |

Without alternate transport, both mechanisms eventually lost access to all measured valid remote information in the final 20 ticks of the 80-tick outage. Residual peer information remained longer on average. The faulted peer had a lower average survival than its healthy counterpart, and faulted board had higher average survival than its healthy counterpart; fresh context seed-cluster intervals include/touch zero for these fault-vs-own-healthy survival contrasts. These are not reliable causal survival rankings. Failures also have different operational semantics: board's inaccessible service returns empty queries whereas peer transmissions are not attempted. No conclusion about actual comparative power/effort costs follows.

## Verification and reproducibility

Python 3.12, NumPy 2.3.5. From this directory:
- `python -m unittest discover -q` (309 tests; see tests.log).
- `python run062.py` creates/resumes 20 compressed per-configuration bundles with 40 runs each.
- `python analyse062.py` verifies the archive and creates analytical CSVs and fresh 2,000 seed-cluster percentile intervals without multiplicity correction. Both spatial scales are jointly resampled within each seed. Zero-denominator bootstrap draws are excluded and their count recorded; no-op coverage-per-operation is undefined.

The initial new restoration test incorrectly required at least one successful transmission after restoration in a seed where the population was extinct at tick 160. It was replaced by a unit-level dispatch boundary check verifying that restored peer transmission invokes the inherited routine at tick 161, independently of population eligibility; the simulation implementation and comparative results were not changed. This avoids asserting resurrection as a consequence of transport restoration.

Inherited modules and tests are unchanged. `bridge062.json.gz` contains 160 source summaries extracted from V061 bundles whose SHA-256 digests were verified against the prior manifest, including source bundle paths and hashes. All per-run bundles preserve 401-tick selected traces, final full statistics, 20-tick sampled full statistics, founder/lifetime/opportunity/facility outcomes, pre-fault fingerprints and exogenous signatures. They are not full world-state snapshots. `TRACE` in run062.py defines trace column order. The manifest records SHA-256 and bytes per bundle; outcomes, paired comparisons, phase traces, bootstrap results and verification tables are retained. Operation proxies and rates are not energy or actual network resource costs.

## Next step: geographic scope and population density amplitude

The consistent early-versus-late reversal suggests conditional complementarity rather than a simple succession of increasingly superior communication architecture. Test communication scope explicitly (peer range and shared-board sector size), under matched ecology and multiple population-density conditions. Include a mechanism for fair scope interpretation: same nominal cadence, spatial access measures alongside real counts of eligible neighbours/board members, and separate effects of service persistence and selection. Do not assume equal sector size and radius are physically equivalent. Later test cost and readiness amplitudes for parallel or switchable architectures. No new normative Concord architecture is adopted solely from this experiment.
