# V054 — Shared-information retention amplitude

Completed 21 December 2026, following V053, registered before comparative execution at commit 8d24218cc4c5a6ebbc5e5e46a01ada996c2ccdc1. Alexander C. Blainey observed the model's developmental sequence resembles person-to-person, small-group and shared-noticeboard communication; he asked whether continued exploration might uncover equally valid alternatives to historical development. This is a motivation for structural experiments, not a claim about exact human history or proof of historical convergence.

## Experimental controls and validation
Physical engine, receiver learning and regional/opportunity semantics from V053 unchanged. The local board holds up to 8 regional and 8 opportunity topics per fixed 7×7 sector; no same-tick access; regional observations have an inclusive 20-tick semantic freshness window, opportunities expire at their own expiry tick. Publication and polling every five ticks (subject to conditional publication gate). Only publication retirement varies: 1, 3, 5, 10, 20 ticks. New classes override one attribute. The endpoint classes are identical V053 controls. Board maintenance, access, filtering and receiver processing have no physical energy charge in this model; separate counters describe activity rather than a common cost currency.

400 ticks per run; fine/broad geography, 65/55% ordinary renewal, aid cap 0/4; variable winter and expiry rotation; bridge seeds 901–910, fresh seeds 1001–1010. 800 observations, of which 640 newly simulated and 160 matched archived V053 controls. All 80 input blobs in archive_inputs.json verified against V053 Git hashes (48 source/reference inputs, 32 comparison inputs). All 281 Python tests passed including three new retention tests (exact endpoint classes and cadence; retention and semantic expiry boundaries; matched verified runs). All 640 new simulations passed invariants and all 800 comparisons passed matched founder, opportunity, weather and renewal checks; 40 nested renewal checks. Two scales per seed are jointly resampled in the fresh 2,000-draw paired cluster bootstrap. Other contexts sharing seeds are not independent replicates.

## Results: saturation of coverage
Pooled over 40 runs per cell (20 per seed set):

| Renewal / aid | 1 tick | 3 ticks | 5 ticks | 10 ticks | 20 ticks |
|---|---:|---:|---:|---:|---:|
| 65% / 0 | 37.7% | 68.2% | 75.5% | 77.3% | 78.1% |
| 65% / 4 | 37.9% | 68.4% | 77.0% | 78.5% | 77.7% |
| 55% / 0 | 39.6% | 68.7% | 76.0% | 77.6% | 76.5% |
| 55% / 4 | 38.9% | 67.9% | 75.9% | 77.0% | 77.8% |

All eight separate seed-set × context comparisons attain >=90% of the full 1-to-20 gain at five ticks, the earliest tested duration to do so. Marginal coverage from 1→3 is +14.05 to +16.17 percentage points per added tick; 3→5 +3.21 to +4.89; 5→10 +0.05 to +0.46; 10→20 −0.14 to +0.18. The last interval is negative in five of eight comparisons: do not enforce monotonicity or infer a precise universal optimum. Five-tick coverage is 96.5–100.8% of twenty-tick coverage across the eight comparisons.

## Workload, accessibility and age
Ranges over eight set/context combinations (not confidence intervals):

| Duration | Query yield | Mean board records | Mean age of retained fresh regional records | Mean oldest publication age in reply | Successful replies / 1000 pop-ticks |
|---|---:|---:|---:|---:|---:|
| 1 | 19.8–22.0% | 2.8–3.9 | 10.26–10.43 | 1.00 | 38.8–43.1 |
| 3 | 46.1–48.4% | 5.3–7.2 | 10.65–10.79 | 1.94–2.00 | 90.5–95.1 |
| 5 | 59.1–62.1% | 7.1–10.2 | 11.09–11.16 | 2.81–2.86 | 116.1–121.8 |
| 10 | 65.2–67.9% | 12.0–16.3 | 11.57–11.67 | 4.05–4.18 | 128.0–133.2 |
| 20 | 70.5–72.5% | 19.0–25.2 | 12.01–12.12 | 5.94–6.07 | 138.4–142.3 |

Five-tick record-ticks are 36.4–45.5% of twenty-tick record-ticks (54.5–63.6% reduction). Origin+query rate ratio 0.996–1.0035. Unlike board occupancy, query attempts are not eliminated by shorter retention. Total logical origin+query+reply counts/1000 pop-ticks are 449.3–453.8 at five, 469.9–474.4 at twenty, with different costs per operation unmodelled. The publication age and observation age are distinct. Reports may already be several ticks old upon publication. Remote-guided target age rises from 6.20–6.75 at one tick to 7.89–8.29 at twenty; at five ticks 7.46–7.67. Mean actual food at the remote target, remote harvest per choice, and plan arrival per initiation are descriptive associations with differing action counts and contexts, not causal mediators or skill measures. Remote harvest per choice is 1.55–1.71 at one, 1.38–1.57 at five and 1.38–1.56 at twenty; not interchangeable with coverage. Plan termination, time horizon and movement opportunities affect arrival fractions.

## Registered joint screen
Against 20-tick retention: coverage ≥95%, population-ticks and mature-cohort lifespan ≥95%, survival ≥ reference minus 5 percentage points, origin+query rate ≤110%, record-ticks ≤80%. All must pass in both seed sets for same context.

| Duration | Passing set/context comparisons / 8 | Contexts passing both sets / 4 |
|---|---:|---:|
| 1 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 7 | 3 |
| 10 | 6 | 2 |

Five ticks passes 65% renewal with/without aid and 55% with aid, but fails at 55% without aid in fresh: 8/20 survival vs 14/20 for twenty ticks and occupancy ratio 0.894, despite 1.008 coverage ratio. Ten ticks passes both 65% cases only. Five-tick survival is not universally better; its pooled survival in the four contexts (38,30,22,29)/40 vs twenty (34,29,25,27)/40. Several contexts have mixed outcomes between bridge and fresh. Survival and population are necessary parts of efficiency assessment.

Fresh paired seed-cluster bootstrap: twenty relative to five has descriptive coverage interval above zero only for 65/no aid; at 65/no aid survival difference interval is −30 to −5 percentage points, whereas at 55/no aid +5 to +55 points and population-ticks interval +62.8 to +922.65; other survival intervals include zero. All four storage record-tick difference intervals positive. No multiple comparison correction and only ten independent clusters per set; these are descriptive estimates, not general significance or policy mandates.

## Interpretation and next developmental step
Retention increases temporal availability. At the tested cadence coverage saturates around one poll cycle, while more prolonged retention continues to increase query successes, occupancy and information age. This is a candidate structural-informatics principle: relative timescales of generation, access, semantic validity and decision need matter, not simply the quantity retained. Retention may appear related to polling period, but actual scaling with polling period requires a separate crossed test. The human noticeboard analogy is not evidence that a conventional archive or a short-retention board is optimal. Shared transient information, differentiated memory durations, or selection by relevance could be valid alternatives to indiscriminate persistence. No historical novelty claim.

Next: controlled polling × retention scaling test (including a condition with shorter or longer poll cycles), followed by selective retention/ranking policies using only agent-available data, not privileged truth. Distinguish changing communication cadence from memory rule; charge operational costs in a separate experiment. Monitor whether stronger ecological stress requires alternate policies rather than globally choosing one duration. An adaptive scheme should be independently compared to the fixed controls and not tuned on the test seeds.

## Reproduction and archive
Run python -m unittest discover -q, then jobs.txt with compare054.py as in V053, e.g. python compare054.py --scale fine --amplitude 65 --policy L05 --out comparison_fine_065_L05. Run python analyse054.py with sibling V053 data as verified in archive_inputs.json. Archive contains deterministic runner, source, checks, summaries, manifests, founder/lifetime/opportunity/facility records, time series, renewal/population trajectories, paired contrasts and bootstrap. Temporary checkpoints omitted; each run can be regenerated from configuration, class and seed. Preserve PROTOCOL.md unchanged. Registered thresholds are descriptive design gates rather than formal equivalence tests.
