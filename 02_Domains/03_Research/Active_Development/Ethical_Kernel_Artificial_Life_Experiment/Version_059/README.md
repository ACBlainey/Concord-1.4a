# V059 — Periodic fallback amplitude

21 December 2026 | Ethical Kernel Artificial Life Experiment | A.C. Blainey

**Outcome:** Receiver-side insufficiency can subsume mandatory periodic retrieval. This is not merely a plateau in mean outcomes: at T12, F15, F20 and no-periodic-fallback are exactly identical across matched summary and history records (apart from policy label). At T21, F20 and off give exactly identical substantive records, with differences solely in fallback/stale attribution. The significance is that usage telemetry, alone, may misidentify an overlapping mechanism as independently necessary. Removing F10 at T21 saves 16.4–20.7% of requests, while removing it at T12 saves almost none. Neither removal universally passes all physical/workload planning screens.

## Provenance

Prior V058 commit bcd1388f41e1f533e37401b51f21782685818942. Protocol registered before execution in 4e6f254eb8043f1016aba71268cb83edee6d0013. See PROTOCOL.md for preregistered design and diagnostic definitions. 298 automated tests passed. 1,760 matched observations, 240 exact V058 fresh-seed references reused as bridge, 640 new bridge and 880 new fresh. All 40 nested renewal checks and signature checks passed; 352 compressed history files in 44 configurations verified against local originals. Inputs checked against Git blob hashes, previous versions unchanged. Reproduce with bash run_all059.sh, exposing exact archived Version_058 as sibling V058 (the path expected by analyse059.py); supplement with python verify_equivalence059.py. Source and raw evidence retained. Supplementary exact endpoint comparisons were added after observing terminal curve equality, transparently separated from preregistered analysis, using all recorded columns and rows except explicit identity/reason fields. No physical communication cost charged.

## Design

Cross thresholds T12 and T21 (V058 S3 and S21) with F5, F10, F15, F20 and off, retaining exact fixed five-tick polling control L10. Age insufficiency: no remote regional observation younger than T. First query and three-tick cooldown unchanged. Mandatory fallback tests time since previous query with precedence over stale trigger, when both eligible. Off uses 1,000,000,000-tick sentinel, so periodic fallback cannot activate during the 400-tick horizon; all off trials verified zero fallback count. Publication5 conditional, retention10, valid report age 0..20 inclusive, scope/capacity, no entry/plan trigger, zero message energy, same planning/ecology and variable winters. Bridge 1401–1410, fresh 1501–1510, fine/broad, renewal65/55%, aid cap0/4. Two seed sets × four renewal/aid contexts; twenty matched observations per cell, with two scales co-clustered. 

## Registered amplitude outcomes

Unweighted means over eight unpooled context estimates, with range of context means in parentheses. Coverage is eligible agent-ticks with at least one semantically valid remote regional report, not truth or decision-specific sufficiency. Work rates per 1,000 population-ticks. Survival is nonextinction at tick 400. Operations = origin events + queries + attempted payload copies. No cost units inferred.

| Policy | T | F | Coverage % | Queries | Origin+query | Logical operations | Survival % |
|---|---:|---:|---:|---:|---:|---:|---:|
| L10 fixed5 | — | — | 78.15 (77.03–79.76) | 196.30 | 332.77 | 465.62 | 64.38 |
| T12F5 | 12 | 5 | 82.56 (81.63–83.88) | 254.24 | 390.78 | 539.04 | 65.00 |
| S3 | 12 | 10 | 82.04 (80.96–82.96) | 207.53 | 344.08 | 458.79 | 70.62 |
| T12F15 | 12 | 15 | 82.02 (80.90–82.83) | 205.26 | 341.89 | 455.08 | 66.88 |
| T12F20 | 12 | 20 | 82.02 (80.90–82.83) | 205.26 | 341.89 | 455.08 | 66.88 |
| T12Foff | 12 | off | 82.02 (80.90–82.83) | 205.26 | 341.89 | 455.08 | 66.88 |
| T21F5 | 21 | 5 | 81.49 (80.73–82.39) | 229.17 | 365.19 | 502.03 | 68.12 |
| S21 | 21 | 10 | 80.15 (79.04–81.23) | 156.80 | 293.24 | 377.27 | 66.25 |
| T21F15 | 21 | 15 | 79.90 (79.24–80.67) | 135.70 | 272.07 | 339.03 | 64.38 |
| T21F20 | 21 | 20 | 78.83 (77.92–80.02) | 127.84 | 264.18 | 323.76 | 65.00 |
| T21Foff | 21 | off | 78.83 (77.92–80.02) | 127.84 | 264.18 | 323.76 | 65.00 |

At both thresholds the no-fallback endpoint retains >=95% of the maximum observed coverage in all eight cells. Query rate nonincreasing on F5→10→15→20→off in 7/8 T12 cells and 8/8 T21 cells. Coverage nonincreasing in 2/8 and 5/8 respectively; no reliable monotone coverage/survival optimum. T21 F5 to off reduces queries by ~44.2%, operations ~35.5%, coverage by 2.66 percentage points. T12 F10 to off saves ~1.1% mean queries (range −0.07 to +2.58%); T21 saves 16.41–20.65% (~18.5% mean), while coverage retains 96.61–100.30% of same-T F10. T12 coverage retention 98.54–101.49%. Mean held-report age barely changes: 11.66→11.69 and 11.84→11.81 respectively (age of records retained, not overall accuracy or coverage). See outcomes.csv, outcomes_by_stratum.csv and fallback_curves.csv for exact stratum details and slopes.

## Mechanism interaction and exact equivalence

| T | F | Fallback reason share % | Stale reason share % | Mean completed gap | Max completed gap |
|---:|---:|---:|---:|---:|---:|
| 12 | 5 | 40.94–43.16 | 49.92–51.61 | 3.94–3.98 | 5 |
| 12 | 10 | 12.30–13.05 | 77.54–79.47 | 4.80–4.88 | 10 |
| 12 | 15,20,off | 0 | 90.65–91.67 | 4.85–4.94 | 11 |
| 21 | 5 | 63.25–65.93 | 26.42–28.40 | 4.39–4.44 | 5 |
| 21 | 10 | 37.67–40.74 | 47.96–50.43 | 6.35–6.58 | 10 |
| 21 | 15 | 21.91–23.53 | 63.15–64.87 | 7.25–7.51 | 15 |
| 21 | 20 | 6.66–7.84 | 76.57–80.18 | 7.59–7.89 | 20 |
| 21 | off | 0 | 84.41–86.84 | 7.59–7.89 | 20 |

Remaining share is first queries. T12 off vs F10 replaces 78.20–101.33% of removed fallback rate with stale-trigger rate (ratio of aggregate rate changes, not event matching); T21 replaces 46.57–58.94%. T21 total reply rate drops 23.10–25.23 per 1,000 population-ticks relative F10. Query rate interaction (T21 off−F10)−(T12 off−F10) −30.20 to −22.64 per 1,000 population-ticks; coverage interaction −3.04 to +0.11pp; physical interaction varies. Off completed maximum gap 11/20 respectively, despite no periodic constraint; this depends on receiver freshness plus observation ages and update implementation. Gaps are completed, not death/horizon censored. Trigger precedence can mask the true overlap: F20 at T21 records 6.66–7.84% fallback reason, even though the exact same actions would occur without it.

Supplementary exact endpoint verification (verify_equivalence059.py, endpoint_equivalence.csv, logs/equivalence.log):
- T12 F15 vs F20: 160 matched summary runs and 37,551 total recorded rows across summary and eight history datasets, all columns identical except policy label.
- T12 F20 vs off: same 160 runs and 37,551 rows, all identical except policy label.
- T21 F20 vs off: 160 matched summary runs and 37,513 total rows; 34,313 rows identical except policy label, all 37,513 identical when also excluding four reason-attribution fields (pull_fallback, pull_stale, pull_reply_fallback, pull_reply_stale). Every other recorded field matches. The primary off_diagnostics.csv exact metric count for this comparison is zero specifically because it includes reason counters; supplementary analysis resolves this apparent discrepancy.

This is bounded, model-specific counterfactual redundancy. It is stronger than similar means but does not prove equivalence in other environments or with new trigger semantics. Comparisons test authored mechanisms, not spontaneous invention. Telemetry showing that a mechanism fired is not sufficient evidence of its marginal contribution. Distinguish **activity, action, outcome and counterfactual necessity**.

## Planning and physical outcomes

Seven-part screen as V058, both seed sets separately in same context. 5/72 joint passes: against fixed5, T21 F15 passes 55% renewal aid4; T21 F20 and off each pass both renewal conditions aid4 (identical substantive outcomes); none pass aid0. No tested F!=10 passes all seven against same-T F10 in both sets in any renewal/aid context. In particular, T21 off vs F10 saves 16.4–20.7% query demand (not uniformly >=20% threshold), population ratio 92.15–105.55%, lifespan ratio 97.31–102.14%, survival delta −10 to +5pp. T12 off vs F10 population ratio 92.03–104.02%, lifespan 96.90–101.21%, survival delta −25 to +15pp. The exact off/F20 equivalence does not imply off/F10 equivalence. T21 off vs fixed5 in aid4 meets all planning criteria in both contexts, but the absence of an aid0 pass precludes unconditional recommendation.

Fresh paired 2,000 cluster bootstrap: off vs F10 at T21 reduces query rate by 28.05–30.06 per 1,000 population-ticks, all intervals below zero. Coverage difference −0.53 to −1.82pp, descriptive intervals exclude zero in 65% contexts, include zero in 55% contexts. Survival, population-ticks and life intervals include zero in all four, not equivalence evidence. At T12 off vs F10 coverage intervals include zero in all four; query-rate intervals exclude zero in 65% contexts only; mature cohort lifespan intervals below zero in aid4 contexts (−1.34 and −1.54 ticks observed difference). No multiplicity correction, shared seeds, ten paired clusters per context; don't infer stable physical outcomes from communication coverage alone.

## Structural Informatics implication

The effective communication interval may be determined by whichever condition becomes active earliest. Adding a periodic check alongside state-dependent retrieval creates functional overlap. If both conditions request the same action, reason attribution may change while actual action, downstream state and system performance are unchanged. An observer counting trigger activations would misattribute independent utility to the periodic channel at T21 F20. The counterfactual ablation and matched execution are therefore essential. This suggests evaluating alternative and partially overlapping information pathways as mechanisms, not just traffic channels; distinguish genuine resilience through independent failure modes from dormant redundancy and duplicate triggers. The apparent redundancy proved here is not proof that backup checks can safely be removed in a real communication system; model assumes functioning local clock, validity management and query evaluation.

**Next V060 proposal:** selectively vary information insufficiency from "any valid report" toward decision-specific sufficiency (e.g., availability of valid information for a pending regional objective/plan); introduce a separate controlled condition in which report validity/trigger evaluation can fail only if needed to evaluate backup resilience. Hold publication and geography/ecology fixed; compare against V059 exact no-fallback and periodic controls, keep query attribution separate from actual use. Define conditions before running; avoid assuming a more complex mechanism will be better.

## Evidence

PROTOCOL.md and inherited source; fallback059.py, compare059.py, analyse059.py, test_fallback059.py, run_all059.sh, verify_bundles059.py, verify_equivalence059.py, archive_inputs.json and jobs.txt. outcomes.csv, outcomes_by_stratum.csv, fallback_curves.csv, off_diagnostics.csv, interaction_contrasts.csv, endpoint_equivalence.csv, query_reasons.csv, gate_telemetry.csv, planning_candidates.csv, shared_candidates.csv, contrasts.csv.gz, paired_contrasts.csv.gz, fresh_cluster_bootstrap.csv, data_origins.csv, exogenous_signature_checks.csv, renewal_nesting_checks.csv. Each configured directory has summary.csv, manifest.json and trajectories.tar.gz with eight compressed CSV histories. logs/tests.log, logs/runs.log, logs/analysis.log, logs/bundles.log, logs/equivalence.log.
