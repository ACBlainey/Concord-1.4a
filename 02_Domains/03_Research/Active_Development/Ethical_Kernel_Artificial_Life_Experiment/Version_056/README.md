# V056 — Publication × polling cadence and phase timing

Completed 21 December 2026. Registered protocol commit 627671a4a0b58ba56c80f16edf47c7c6c1c4afb0 before comparative execution. Development follows V055 and Alexander C. Blainey's inquiry into whether the artificial-life sequence will uncover valid alternatives to historical communication architectures. No claim of historical novelty or inevitable progression.

## Design and validation
Full factorial of 3,5,10-tick publication eligibility × 3,5,10-tick polling, fixed 10-tick retention. Three extra equal-frequency conditions delay polling by one tick relative to each agent's own publication slots. Both schedules staggered by ID; not global synchrony. No same-tick retrieval; own reports excluded; sector scope 7×7, 8+8 bounded topics, inclusive 20-tick semantic regional TTL and opportunity expiry, conditional publication gate thresholds unchanged. Publication slots are ability to offer observations, not generation of all raw observations. Source file publication056.py is a deliberate copy of publication.py changing just cadence guard and phase predicate/property; existing V055 classes exactly reused at pub5 phase0. Trace parity tested for all three controls; phase and publication slots verified tick-by-tick at every treatment. Four new tests; all 288 automated tests passed.

1,920 matched observations: 1,680 new verified simulations, 240 exact V055 bridge controls. 400 ticks, 65/55% ordinary renewal, aid cap0/4, fine/broad geography, original variable winter and expiry rotation, bridge 1101–1110 and fresh 1201–1210. 94 archived hashes verified (58 source/reference blobs plus 36 bundled comparison input blobs); all 1,920 matched exogenous signatures and 40 nested renewal checks; 384 gzip history files within 48 bundles verified bytewise. Ten independent seed clusters per set, two scales resampled together, contexts share seeds. No charge to physical energy for storage, processing or communications.

## Publication amplitude and conditional suppression
Ranges across zero-phase poll × context × seed set (24 cells per publication interval):

| Publication cadence | Slots/1k pop-ticks | Publication attempts/1k | Triggered / slot | No change / slot |
|---|---:|---:|---:|---:|
| 3 ticks | 326.7–327.8 | 166.3–168.9 | 50.8–51.5% | 43.3–44.2% |
| 5 ticks | 196.1–196.8 | 134.7–137.4 | 68.6–69.9% | 25.1–26.1% |
| 10 ticks | 97.8–98.4 | 87.3–88.6 | 89.0–90.3% | 4.6–5.5% |

Three vs five: slots +66.4–66.8%, realized publication attempts +21.7–24.1%. Faster eligible slots need not yield proportionally more traffic with conditional new/change/refresh admission, and some slots are blocked by energy/no payload. This is not a measure of intrinsic information value or actual bytes. Five vs ten: roughly halving eligibility reduces actual publication by approximately 35%; slower publication increases the fraction of slots triggering. No-change suppression, not merely physical opportunity, shapes realized volume.

## Factorial coverage and workload
Ranges across eight seed-set × renewal/aid contexts per policy. Coverage is fresh remote region-record covered agent-ticks / eligible agent-ticks.

| Publication / poll | Coverage % | Origin+queries/1k pop-ticks | Total logical operations/1k | Mean records |
|---|---:|---:|---:|---:|
| 3/3 | 82.5–84.4 | 493.3–496.5 | 697.1–704.5 | 13.7–19.3 |
| 3/5 | 77.7–79.9 | 363.2–364.7 | 495.6–502.0 | 14.7–19.7 |
| 3/10 | 66.9–69.0 | 264.4–266.9 | 336.8–339.6 | 14.5–20.0 |
| 5/3 | 79.5–82.0 | 462.4–464.8 | 640.7–655.1 | 12.5–16.5 |
| 5/5 | 76.6–79.2 | 331.0–333.5 | 461.9–467.8 | 11.7–16.3 |
| 5/10 | 64.9–67.3 | 233.3–235.6 | 303.9–305.9 | 12.9–15.9 |
| 10/3 | 74.3–77.1 | 414.6–416.2 | 558.1–567.6 | 8.8–11.7 |
| 10/5 | 69.7–72.1 | 283.5–285.4 | 391.1–398.3 | 8.4–11.6 |
| 10/10 | 58.7–61.1 | 185.5–186.6 | 248.7–250.8 | 8.7–11.1 |

Faster publication (3 vs 5) at the same poll raises coverage by 1.12–4.14pp at poll3, −1.24 to +3.26pp at poll5, and +0.35–2.97pp at poll10. The fresh-record mean age falls by about 0.04–0.19 ticks. Slower publication (10 vs 5) reduces coverage across all 24 matched cells, while origin+query rates fall 10.3–21.1%. Retrieval cadence has a substantial independent effect; a ten-tick publication/three-tick poll policy covers more agent-ticks than three-tick publication/ten-tick poll, but costs higher aggregate logical traffic; no equal cost superiority.

Registered interaction: (coverage pub3 minus pub10 at poll3) minus (same contrast at poll10) ranges −1.71 to +2.09 percentage points; positive 4/8, negative 4/8. Publication extreme effect positive in all contexts at both poll3 (+7.32–9.64pp) and poll10 (+7.52–10.32pp); no consistent sign of interaction. Population interaction −798.25 to +612.85 ticks, origin+query rate interaction −1.11 to +2.37/1k. Do not infer separability beyond tested design.

## Phase-only treatment: one tick delayed relative to own publication schedule
Same publication/poll frequencies, retention unchanged. Report offset minus aligned:
| Period | Coverage change (pp) | Cells with ≥2pp absolute change | Fresh regional observation age increase (ticks) | Origin+query rate delta/1k |
|---|---:|---:|---:|---:|
| 3 | −2.88 to −0.18 | 1/8 | +0.034 to +0.079 | −0.43 to +2.08 |
| 5 | −4.20 to −1.14 | 4/8 | +0.011 to +0.158 | −0.82 to +0.94 |
| 10 | −5.33 to −2.22 | 8/8 | +0.091 to +0.224 | −0.38 to +0.77 |

All 24 set/context cells have lower coverage and older fresh regional information after phase shift, 13/24 meet the 2pp materiality threshold. Oldest publication age per reply also rises in all 24. Origin+query workload nearly unchanged (relative ratio 0.998–1.004 across phase conditions), storage occupancy and survival mixed; no consistent physical survival improvement or decline. Exact one-tick timing effect in this model is conditional on staggered schedules, update latency and other model mechanics. Do not extrapolate to a global clock, general phase optimum, all possible offsets, central coordination or real history. Mechanism remains a hypothesis: phase interacts with movement, gating, observation and retrieval/commit order.

Fresh 2,000 paired seed-cluster resamples: 7/12 individual phase coverage intervals entirely negative (all four at period10, three at period5, none at period3); remaining include zero. Fresh phase mean information age intervals entirely positive 9/12; reply publication-age intervals positive 8/12. Phase survival intervals include zero in 11/12, one positive. Same-poll faster/slower publication coverage intervals 12 negative, 6 positive, 6 include zero; no multiplicity correction. Finite ten-seed clusters and dependent contexts limit conclusions.

## Registered six-gate efficiency screen — null result
Relative to pub5 same-poll or 5/5 reference or equal-cadence zero-phase, require coverage ≥95%, occupancy ≥95%, mature lifespan ≥95%, survival delta ≥−5pp, origin+query rate ≤90%, record-ticks ≤110%. No joint pass in any of 136 set/context tests or 68 two-set candidate contexts (24 same-poll, 32 global reference, 12 phase); repeated contrasts across categories count separately, not independent evidence. Faster publication exceeds traffic threshold; slower publication usually fails coverage. Only one of 24 slow same-poll cells passes coverage (fresh 65/aid4 pub10/poll3) but occupancy 93.3% and survival −25pp fail. All phase conditions fail the specified 10% workload-reduction criterion, which was not a claim of phase-efficiency equivalence. These criteria test a specific joint efficiency objective, not all useful trade-offs; nonpassing configurations can still be desirable under different constraints. Population survival not deducible from coverage. Distinct communication, memory and processing work not a common cost currency.

## Structural Informatics interpretation and next developmental test
Temporal organisation itself can contain useful system-level information. Availability of the publication channel, gating, retrieval scheduling, semantic expiry, board persistence and the lifetime of decisions are separate design dimensions. Different periods yield different traffic/age/access tradeoffs; phase alone alters accessibility without materially changing gross origin/query operation counts. This is a model-specific analogue relevant to reasoning about the Concord Civilisation Clock and shared temporal conventions, not direct validation of the clock architecture or global synchronous practice.

Because a publication gate already avoids many unnecessary writes, next explore a symmetrical reader-side conditional retrieval architecture: compare regular polling to retrieval triggered by local information state (entry into a sector, current report age/availability, active plan needs), with bounded fallback polling so dormant information is discoverable. No privileged knowledge of board contents; distinguish skipped polling from triggered queries, cost proxies, novelty, information coverage and physical outcomes. Later compare explicitly budgeted change notifications/subscriptions vs polling and selective retention/ranking using fresh seeds; no tuning on held-out test outcomes. This is a proposed next step, not a tested finding.

## Reproduction and archive
Run python -m unittest discover -q, or bash run_all056.sh (WORKERS optionally set). Example python compare056.py --scale fine --amplitude 65 --policy S03P03H1 --out comparison_fine_065_S03P03H1. The runner writes actual publication period and phase in its manifest; frequency nominal convention is 500 / publication period. python analyse056.py reads matched V055 summaries and gzip histories directly from trajectories.tar.gz when not unpacked. Eight gzip history files per configuration bundled as in V055, summaries/manifests visible, contrast tables compressed, checkpoints omitted. python verify_bundles056.py records byte hashes and verifies archive structure/readability. Earlier versions preserved. Decisions: fixed ten-tick retention, three publication/poll intervals and one phase shift; no energy pricing, no selective retrieval, no general schedule optimum established.
