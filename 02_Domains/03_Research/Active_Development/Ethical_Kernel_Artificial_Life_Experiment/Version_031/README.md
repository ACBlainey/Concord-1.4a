# Version 031 — Calendar-gated preservation and contextual resilience
17 December 2026 | Concord Ethical Kernel Artificial Life Experiment

## Research question and method
V030 allowed processing ordinary harvest continuously and substantially improved severe survival but increased waste in moderate climates. Can restricting ordinary processing to late summer reduce cost while retaining survival? Protocol fixed before trials. Two treatments: V030 unconditional ordinary processing (base) and ordinary processing only on ticks 21–40 of each 80-tick cycle (seasonal). No change to opportunity preservation, draw, capacity, processing cost, floor, breeding policy, resource input, information, movement or mobilisation. Existing food available in all seasons. Calendar is supplied knowledge of recurring cycles, not learned adaptive forecasting or a forecast of unusual weather. The gate is uniform across both climates. Blocked counter counts harvests >=2 refused by calendar, even if another constraint would otherwise have prevented deposition.

320 runs of 400 ticks across two geographies, climates, mobilisation modes, breeding policies, timing rules and ten matched seeds. All 160 V030 ordinary controls exactly reproduced every-tick population and common 20-tick sample fields. All per-tick stock/energy checks and matched founder/pulse budgets passed. 189 Python tests (184 inherited, five new) passed, including calendar boundaries, withdrawal outside gate, unchanged opportunity deposits and combined conservation. Offline replay smoke test passed with mocked DOM/canvas, not a browser. Raw data and code preserved.

## Results
Each row pools 40 runs per arm (two scales, two mobilisation modes, ten matched seeds).

| Climate | Breeding | V030 continuous | V031 late summer |
|---|---|---:|---:|
| Moderate | Unrestricted | 36/40 | 40/40 |
| Moderate | Seasonal | 40/40 | 40/40 |
| Severe | Unrestricted | 8/40 | 5/40 |
| Severe | Seasonal | 37/40 | 19/40 |

Matched transitions: moderate unrestricted four rescued, none harmed; moderate seasonal all survive both. Severe unrestricted four rescued, seven lost, one survives both, 28 fail both. Severe seasonal two rescued, 20 lost, 17 survive both, one fails both. Severe seasonal no-joint 18→9/20, joint 19→10/20; both arms share truthful information and facilities. No direct ethics or individualistic comparator.

### Severe seasonal breeding
First winter mean entrance population 61.27→89.10; stock 698.27→749.00; mean stock per individual 11.40→8.44; mean exit population 29.65→6.97, all populations still alive. First winter ordinary stock consumption 343.88→660.27: more food drawn but much lower retention. Across five years population-ticks 8411.58→7399.95 (-12.0%), final population 12.32→8.62, births 50.20→91.65, processing expenditure 1310.05→730.62 (-44.2%), expiry 664.90→137.35 (-79.3%), loss on death 440.00→105.00. Mean deposits 1805.28→1324.70 and consumption 562.92→987.17. Thus lower expiry and increased throughput do not imply better resilience, and less processing expenditure frees some resources for births. More mouths relative to stock and different body/landscape state plausibly mediate the reduced resilience; not independently established. Prior V029 opportunity-only severe seasonal survival was 22/40, so this timing rule even underperforms that benchmark in these matched treatments.

Severe unrestricted mean population-ticks 6503.98→6485.40; first winter alive 28→19, ending population 1.68→0.88, overall survival 8→5. This policy cannot be assumed suitable for all severe regimes.

### Moderate climate
Unrestricted breeding mean population-ticks 12522.10→15513.62 (+23.9%), final population 21.65→34.02, births 233.45→355.98, processing expenditure 2163.88→1237.90 (-42.8%), expired 313.52→125.30. Survival improves 36→40. Seasonal breeding mean population-ticks 10304.40→12572.95 (+22.0%), final population 17.12→21.12, births 73.75→170.78, processing expenditure 1653.60→1215.00 (-26.5%), expiry 868.15→563.48 (-35.1%), death loss 667.35→393.15. First winter end population 32.80→13.35, despite long-run population-tick improvement, so the rule also incurs short-term demographic cost. All 80 moderate V031 trials survive. V029 seasonal moderate population-ticks were 13707.65, so V031 recovers part rather than all prior growth while retaining storage.

## Interpretation
Calendar timing improves moderate long-run efficiency but worsens severe survival. No optimal schedule is established. The fixed action rule is not adaptive to severity. This supports the value of contextual evaluation as a research direction, not proof that the ethics kernel alone causes the result. Metrics such as reduced waste or increased births are insufficient in isolation; reserve adequacy relative to demand matters. A stored-food unit and a living organism have distinct roles in a changing environment. Both policies use the same collaborative architecture and ordinary private processing capability. Individual stewardship and collective stewardship remain separate research questions.

## Next step
Compare a graded reserve-target rule against V030 and the late-summer rule: preserve earlier to a partial safety target, then build toward full capacity later, without changing fertility, food supply, processing cost or shelf life. Alternatively test reserve-aware breeding separately to distinguish reproductive expenditure from reserve timing, using known calendar rather than a hidden climate oracle. No retrospective tuning; preserve this adverse severe result. Later test shared processing economies and collective reserves under equal access (rather than granting artificial group resource bonuses). Seasonal forecasts based on observations and longer runs across variable winters can follow.

## Reproduction
Standard-library Python. Run python -m unittest discover -q; then python compare.py --scale fine --climate severe --out NEW_DIRECTORY --v30 PATH_TO_VERSION_030 (repeat all scale/climate cells with original directory names to aggregate with python analyse.py). Replay: python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out example_replay --verify; node test_replay.cjs before gzip. Decompress replay.html.gz for offline use. Full batch records, trajectories, windows, contrasts, replay and source are stored here.
