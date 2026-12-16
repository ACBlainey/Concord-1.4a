# Version 013 — From observation to regional inference
Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026 · 0.13.0

Continues [Version 012](../Version_012/README.md). The author proposed geographic heterogeneity; V012 measured the effect of communicating individual stock observations in that setting. This version tests whether a simple form of learning and communicating a regional pattern has additional value. See [PROTOCOL.md](PROTOCOL.md), fixed before execution.

The organisms have no access to fertility, renewal class, phase or other hidden state. Local stock is observed in the current cell and cardinal neighbours; only pre-movement observations enter the regional learner. A single tick contributes an average per observed 4×4 bin; the last 12 means over at most 20 ticks are stored in up to eight bins. A regional estimate requires at least three distinct ticks and is a local sampling statistic, not a map-wide average, forecast, causal model or estimate of renewal. The estimate targets the centre of the bin using the fixed scoring rule. First-hand reports carry the mean, newest sample tick, sample count and source; no relaying. The raw report uses the original V012 rule. No material reward for learning or reporting. All six treatments have the same regional learning algorithm; the remote region cache is empty in nonregional modes. Memory is bounded; costs are per packet, independent of payload size. Sham sends no observations, not deceptive claims.

Matched fixed/shifting geography × scarce/reference renewal × independent/sharing material strategies × six information treatments × 20 seeds × 500 ticks. The primary endpoint is cumulative population-ticks (includes tick zero); survival at tick 500, harvest, final population, cost and movements recorded separately. No claim that population size alone measures civilisation, welfare, ethics or longevity. Remote guidance is counted when a remote packet supplies the chosen target; the changed-choice metric contrasts that decision with a choice based on currently retained own observations and regional estimates, using the same random draw. Remote raw reports can overwrite older own observations, so this is a local counterfactual, not a full what-if history. Region-target reported stock is a sampled mean, whereas actual stock is at the target centre; their difference is not an estimate of region-wide forecast accuracy.

## Reproduction and verification

Python standard library only. Run `python -m unittest test_model -q` (78 tests, including six regional-learning tests). With V012 archived comparison directories available, e.g. `python compare.py --baseline-root ../Version_012 --landscape shifting --regime scarce --strategy sharing --out rerun`. Each batch verifies exact archived founder signatures and reproduces V012 seed 1 personal and costly truthful trajectories and common sampled metrics with learning disabled. All simulation accounting and occupancy invariants checked at each tick. `python analyse.py --out treatment_contrasts.csv` rebuilds the cross-treatment table. The 56 result files preserve per-run summaries, sampled history, full population trajectories, founder outcomes, paired deltas, aggregates and manifests with archived baseline hashes. Extract the gzip CSV files for inspection; gzip files are reproducible with `gzip -n -k`.

Example replay from shifting reference sharing, regional costly, seed 1, 300 ticks: decompress `example_replay/replay.html.gz` to HTML and open offline. Alternatively `python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out rerun_replay --verify`. The optional Node replay control smoke test passed with mocked DOM/canvas, not a real browser.

## Results

All **960/960** populations survived 500 ticks; all 16 disabled-learning regression runs matched the archived V012 full population trajectory and common sampled metrics. No survival separation at this horizon.

### Matched mean population-tick differences

Positive denotes higher cumulative presence. Descriptive comparisons only, no multiple-comparison correction.

| Geography | Renewal | Material | Regional free − raw free | Regional costly − raw costly | Regional free − personal | Regional costly − sham |
|---|---|---|---:|---:|---:|---:|
| fixed | reference | independent | -81.80 | -52.60 | +82.75 | +61.15 |
| fixed | reference | sharing | -18.30 | +96.00 | +70.95 | +105.85 |
| fixed | scarce | independent | -96.35 | -190.05 | +198.90 | -244.35 |
| fixed | scarce | sharing | -178.40 | -107.45 | -164.45 | -144.20 |
| shifting | reference | independent | -112.95 | +40.90 | -42.65 | +6.15 |
| shifting | reference | sharing | -2.25 | +72.80 | +81.30 | +52.05 |
| shifting | scarce | independent | +118.60 | +153.75 | -110.80 | +56.20 |
| shifting | scarce | sharing | -15.10 | -65.05 | -10.50 | +55.45 |

Free regional reporting exceeded free raw reporting in only one of eight groups (68/160 paired seeds); paid regional exceeded paid raw in four groups (82/160 pairs). Their unweighted averages across eight groups of percentage effects on population-ticks were −0.166% and −0.092%, respectively. Free raw exceeded personal in seven groups, while free regional exceeded personal in four (mean group percentage changes +0.177% and +0.009%). Paid raw and paid regional were worse than personal in every group and every matched seed (mean group percentage changes −8.186% and −8.271%). Paid regional exceeded sham in six of eight groups but had a negative unweighted mean percentage effect (−0.116%), owing to the negative fixed-scarce groups; 83/160 individual pairs were positive. Do not infer a general paid communication advantage from group win count. See all 64 contrasts and positive/zero/negative seed counts in [treatment_contrasts.csv](treatment_contrasts.csv).

Actual use: own-only learners selected a regional target in 1.99–3.26% of decisions; all regional reporting treatments selected regional targets in 2.64–4.74%, and remote region estimates selected in 0.85–1.76%. Regional packets changed movement relative to retained own information in 0.41–0.90% of decisions. Raw communication changed movement in 0.69–0.90%. Regional reports were transmitted in substantial numbers (mean 2,607–7,605 non-dropped regional reports per run across groups), but there was little leverage over decisions. Equal cost per packet does not mean equal number of packets or net expenditure.

The model therefore does not demonstrate a reliable advantage of coarse learned stock summaries over direct reports, or a net benefit to paid communication. This is evidence about the particular mobility, observation, aggregation and action heuristic, not about truthfulness or the general usefulness of distributed knowledge. The small patch size, four-cell communication radius, stale and biased samples, arbitrary bin centre and competition between immediate and distant targets may limit value. One-step movement is not planning; no joint action, shared task allocation, long-range infrastructure or forecast of renewal is provided. These limitations are hypotheses, not established mechanisms. Region targets and coefficients were fixed before running. The stronger claim that collapse could be prevented is untestable in this batch because no population collapsed.

The archived V012 columns in paired_deltas compare personal, raw and sham with their matched original modes; for regional modes the archive comparator is V012 raw at the same cost, while the direct regional-versus-raw learner contrast is in the separate table. No archived results were altered.

## Next step

Test whether information has more leverage when it crosses a meaningful perceptual boundary: use broader spatially coherent abundant/deficit areas and controlled communication distance as separate factors, retaining all V013 baselines. Compare free and costly communication with personal and sham; record novelty, distance from recipient, resulting decisions and harvest, not merely message count. A later model can test longer-horizon action selection or explicit resource forecasts independently, before coordinated planning or truthfulness under conflict. Do not retune the present version to obtain a desired outcome.
