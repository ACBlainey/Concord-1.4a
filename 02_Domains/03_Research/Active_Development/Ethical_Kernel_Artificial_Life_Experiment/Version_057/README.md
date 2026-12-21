# V057 — Conditional retrieval and bounded discovery

Completed 21 December 2026. Registered protocol at c9a4dca54d8ccbeb0a5ab5511465e2dc765b43b5 before comparative execution. Continues V056 and Alexander C. Blainey's inquiry into natural and alternative civilisational communication architectures. Conditional publication limited write volume; V057 examines actor-local demand-driven pull with guaranteed discovery opportunities. These are deliberately authored retrieval policies, not autonomous invention by the organisms.

## Design and verification
Five-tick conditional publication; 10-tick shared board retention; existing semantic TTL (20 ticks for regional records) and opportunity expiry; same per-sector scope (7×7), 8+8 retained topics, reply selection/ranking, movement, reproduction, energy model, geography and planning. Exact V056 controls fixed poll3 (P03R10), poll5 (L10), poll10 (P10R10). Refactored publication057.py changes only the polling predicate to a method; fixed hook tested trace-equivalent. ConditionalRetrieval uses actor-local states and last actual attempt (including miss), not board contents.

E3: entry/cooldown3. S3: stale/cooldown3 (no remote region report aged <12 ticks). ES3: entry OR stale/cooldown3. ES5: same union/cooldown5. ESP5: union plus plan need, defined as no plan, no opportunity commitment and own energy>8/cooldown5. First activation query, fallback at age10 of last attempt. Entry while blocked by cooldown latched/coalesced; only current sector queried. Reason precedence first→fallback→cooldown block→entry→stale→plan→sufficient. No privileged inspection of board contents; local trigger check is done at each activation, unpriced like board storage, queries and publication. Clock and phase of actual queries change as an inherent feature of adaptiveness; no independent phase claim here.

1,280 matched observations: 1,040 new verified simulations and 240 exact prior V056 bridge controls. 400 ticks, 65/55% ordinary renewal, aid0/4, both geographic scales, variable winter and expiry rotation. Bridge seeds 1201–1210; fresh seeds 1301–1310. 101 prior hashes checked (65 source/reference, 36 comparison inputs). All 292 automated tests passed including four new tests (exact controls/hook parity, cooldown/pending-entry/fallback, freshness and plan thresholds, matched verified runs). All 1,280 matched founder/pulse/weather and renewal signatures, all 40 nested renewal checks. Each new adaptive run verified exact reason accounting, minimum/maximum completed query gaps and live-agent gap bound. All 256 gzip files in 32 trajectory bundles verified bytewise. Each seed forms one joint geography cluster; contexts sharing seeds are dependent.

## Results: demand vs fixed retrieval
Ranges across eight separate seed-set × renewal × aid contexts; not confidence intervals.
| Policy | Coverage % | Queries/1k pop-ticks | Query yield % | Origin+query/1k | Logical ops/1k | Mean report age |
|---|---:|---:|---:|---:|---:|---:|
| Fixed3 | 79.5–82.4 | 326.8–327.7 | 54.3–59.0 | 461.4–464.8 | 640.7–654.6 | 11.23–11.29 |
| Fixed5 | 76.6–79.0 | 196.0–196.5 | 65.6–69.3 | 331.0–333.5 | 461.9–467.1 | 11.62–11.70 |
| Fixed10 | 65.6–67.4 | 98.0–98.3 | 71.5–73.2 | 232.7–235.6 | 304.1–305.9 | 12.11–12.18 |
| E3 | 72.4–74.3 | 146.7–150.1 | 65.7–68.3 | 281.1–286.8 | 380.6–385.8 | 12.09–12.18 |
| S3 | 80.4–82.8 | 206.2–211.4 | 52.2–56.7 | 341.8–347.9 | 457.3–461.3 | 11.65–11.76 |
| ES3 | 80.6–82.7 | 233.7–237.8 | 54.9–58.1 | 368.5–374.4 | 504.1–505.9 | 11.63–11.74 |
| ES5 | 77.6–79.8 | 176.4–179.1 | 62.6–66.5 | 311.3–314.9 | 425.4–429.1 | 11.78–11.87 |
| ESP5 | 77.8–80.4 | 187.2–188.4 | 62.4–65.6 | 322.8–325.2 | 441.4–446.4 | 11.73–11.83 |

Coverage is fresh remote regional records present / eligible agent-ticks, not information correctness or physical outcome. Compared to fixed5, E3 query reduction 23.6–25.3%, origin+query reduction 14.0–15.5%, absolute coverage ratio 91.7–95.5%, and reports older; query yield similar. S3 absolute coverage 101.8–106.0% of fixed5, queries +5.0–7.7%; total logical ops near fixed5, but physical outcomes mixed. ES5 relative coverage 98.3–102.7%, query reduction 8.7–10.2%, origin+query reduction 5.1–6.1%; not our predeclared 20%/10% reduction bar. ESP5 relative coverage 98.7–103.2%, smaller workload reduction (4.0–4.7% query and 2.3–2.7% origin+query). Memory occupancy ranges differ with population; no equivalent hardware cost claim.

Against fast fixed3, S3 coverage 99.7–101.8%, query reduction 35.4–37.0%, origin+query reduction 24.9–26.4%; ES3 coverage 98.9–103.0%, query reduction 27.3–28.5%, origin+query reduction 19.0–20.1%. Both have somewhat older mean accessible fresh records relative to fixed3. No universal survival improvement. Raw survival ranges over contexts fixed3 45–90%, fixed5 45–90%, fixed10 50–90%; E3 50–100%, S3 40–85%, ES3 50–90%, ES5 45–95%, ESP5 55–90%. Nonrandom differences in survival/occupancy also change population and record-tick counts.

## Seven-gate predeclared joint screen
Coverage/occupancy/lifespan each ≥95%, survival delta≥−5pp, query rate≤80%, origin+query≤90%, record-ticks≤110%. All seven required in bridge and fresh separately for same context:
| Adaptive | vs fixed3 /4 | vs fixed5 /4 | vs fixed10 /4 |
|---|---:|---:|---:|
| E3 | 0 | 0 | 0 |
| S3 | 1 | 0 | 0 |
| ES3 | 2 | 0 | 0 |
| ES5 | 0 | 0 | 0 |
| ESP5 | 0 | 0 | 0 |
Three of 60 shared candidate contexts pass: S3 vs fixed3 at 55%/aid4; ES3 vs fixed3 at 65%/aid0 and 65%/aid4. Against fixed5, E3 passes in two fresh cells (65/aid4 and 55/aid4) but not corresponding bridge cells. No robust primary pass, as required reductions are stringent. Against fixed3, individual set/context pass counts E3 0/8, S3 4/8, ES3 5/8, ES5 3/8, ESP5 3/8; not every matched pair replicates.

Fresh 2,000 seed-cluster bootstrap vs fixed5: all four E3 coverage intervals negative, all four S3 and ES3 positive, one ES5 and one ESP5 positive, remaining include zero. E3, ES5 and ESP5 query-rate intervals all negative; S3/ES3 all positive. For survival, one S3 interval entirely negative, other 19 intervals include zero. One E3 occupancy interval negative; others include zero. Ten clusters per fresh set, no multiplicity correction or proof of equivalence.

## Trigger attribution and fallback
| Adaptive | Mean completed gap (ticks) | Fallback % of attempts | Fallback query yield | Entry yield | Stale yield | Plan yield |
|---|---:|---:|---:|---:|---:|---:|
| E3 | 6.70–6.87 | 36.3–38.8 | 71.7–76.5% | 68.1–73.0% | — | — |
| S3 | 4.74–4.87 | 12.0–13.0 | 84.1–89.4% | — | 49.7–54.8% | — |
| ES3 | 4.18–4.26 | 5.6–6.3 | 86.8–90.6% | 69.0–73.2% | 46.9–51.0% | — |
| ES5 | 5.68–5.78 | 5.9–6.8 | 88.6–90.4% | 70.2–76.6% | 60.4–65.2% | — |
| ESP5 | 5.37–5.41 | 1.5–2.1 | 86.4–91.8% | 70.3–75.1% | 58.3–61.4% | 78.5–82.7% |

Max completed gap 10 ticks in all five mechanisms in all eight contexts. First-query yield ranges 24–36%, partly reflecting initial empty boards and incoming membership conditions; exact causal attribution not isolated. Fallback queries are productive despite lacking an affirmative trigger, with 84–92% yield in stale/combined treatments. Do not infer fallback should be removed or that a longer gap causes more value: deterministic precedence selects different timing and states. Entry trigger accounts for 49.1–52.3% of E3 attempts; stale trigger 78.5–79.4% of S3; ESP5 plan trigger 11.8–13.3%. Novel regional reports per query: fixed3 0.256–0.279, fixed5 0.312–0.337, fixed10 0.360–0.383, E3 0.371–0.387, S3 0.271–0.298, ES3 0.285–0.310, ES5 0.334–0.358, ESP5 0.327–0.345. Novelty is not automatically material utility.

Every adaptive policy performs a local condition evaluation every eligible activation; query per evaluation ranges E3 14.9–15.3%, S3 21.0–21.5%, ES3 23.8–24.2%, ES5 18.0–18.3%, ESP5 19.0–19.2%. The cost of these local checks is unpriced, so traffic savings are not total computational/energy savings.

## Isolating changes among adaptive designs
ES3 vs E3: +7.3–9.8pp coverage, +85.2–89.5 queries/1k, all eight positive coverage. ES3 vs S3: −1.4 to +1.4pp coverage (4 positive/4 negative) but +24.0–29.7 queries/1k, showing overlapping/redundant triggers in this configuration. ES5 vs ES3: −1.7 to −4.2pp coverage and −59.0 to −56.1 queries/1k, all eight, mean age +0.10–0.21 ticks, mixed survival. ESP5 vs ES5: −1.3 to +2.6pp coverage (6 positive/2 negative), +9.3–11.4 queries/1k, accessible record age lower by 0.001–0.093 ticks across all eight, remote plans started +1.6–8.15 per run, but survival/occupancy mixed. No causal mediation by plan starts or record age established. Trigger attribution reflects precedence, not individual marginal benefit.

## Structural Informatics interpretation and next test
Conditional pull distinguishes visible actor-local need from discovery of unknown new information. Proactive fallback can be useful even if no actor-recognised trigger occurs; too many overlapping conditions can increase traffic with little coverage gain. The combination of conditions and limits matters. Combined publishing/retrieval state machines can support alternate flows tailored to environment and task. The tested policies were authored, not spontaneously evolved. A high-yield fallback is a descriptive observation, not proof of its necessity or optimal frequency, and high yield is not always relevance. This is synthetic evidence suited to design of Concord civic and technical communication, not validation of particular existing Concord protocols or human historical novelty.

Next V058 proposed: amplitude test of S3 freshness threshold (e.g. 6/9/12/15/18 ticks, with fixed cooldown and 10-tick fallback), isolate relative effect of fallback interval separately once threshold response established; test explicit cost of conditional evaluations/queries later. Selective polling should avoid learning from unqueried private/public board contents; held-out seeds protect against tuning on outcomes. Event-triggered change notifications and differentiated retention remain alternative future designs.

## Reproduction and archive
python -m unittest discover -q; bash run_all057.sh (WORKERS optionally set); individual run python compare057.py --scale fine --amplitude 65 --policy ES3 --out comparison_fine_065_ES3. python analyse057.py reads V056 controls using summary and gzip bundles when files not extracted; verified by archive_inputs.json. Each directory has summary.csv, manifest.json and trajectories.tar.gz (eight gzip CSVs); verify_bundles057.py checks compressed files and local equality if unpacked. Full reason metrics, contrasts, bootstrap and environmental checks retained; temporary deterministic checkpoints omitted. Earlier versions unchanged. Decisions: one fixed age threshold, 3/5-tick cooldown and 10-tick fallback, local definitions of sector and plan, unpriced evaluation. No globally optimal rule or historical conclusion established.
