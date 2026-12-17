# Version 033 — Reserve-aware population planning
17 December 2026 | Concord Ethical Kernel Artificial Life Experiment

## Research question
Can a prospective reserve-to-population calculation improve survival when combined with V032 expiry-aware rotation? Alex proposed using reserve adequacy both to guide growth and direct resource collection. Here isolate growth guidance; no change to reserve accumulation policy. See preregistered PROTOCOL.md.

At any otherwise feasible birth trial (energy, probability, calendar, adjacent space), calculate R = population's total existing stored units with expiry strictly greater than tick+3. Pmax=floor(R/(3*metabolism)); gate birth if current live population plus one would exceed Pmax. No future harvest, no body-energy credit, no reserve transfer, no resource creation. Count the identical diagnostic in control without enforcement. The prospective census sees actual live population/stock at action time, including prior births. Three ticks (six units at normal metabolism, half nominal private capacity) is a fixed illustrative short-term safety buffer, not a calculated guarantee of winter sustenance. Perfect census is an optimistic new information assumption; private reserves are not necessarily accessible to each member. No additional communication cost or approval system is modelled. Existing V032 expiry-aware rotation and resource rules remain identical, with unrestricted or early-summer breeding.

## Validation
320 trials at 400 ticks: 2 patch scales x 2 climates x 2 mobilisation modes x 2 breeding calendars x 2 reserve gate settings x 10 seeds. 160 V032 expiry controls reproduced exact per-tick populations and all common 20-tick sample fields. All per-tick energy, food-origin and birth-attempt conservation, matched founders and opportunity input schedules verified. 200 Python tests (195 inherited and five new) passed, including exact boundary, expiry, disabled policy diagnostics and combined integration. Integration test forces a higher birth probability/lower threshold in the toy fixture to ensure blocked trials occur; original study settings are unchanged. Replay mocked DOM/canvas controls passed (not actual browser testing).

## Results
| Climate | Breeding | No reserve gate | Reserve gate |
|---|---|---:|---:|
| Moderate | Unrestricted | 36/40 | 38/40 |
| Moderate | Seasonal | 40/40 | 40/40 |
| Severe | Unrestricted | 7/40 | 12/40 |
| Severe | Seasonal | 40/40 | 39/40 |

Each row 40 matched runs per arm pooling geography and mobilisation. Severe unrestricted six rescued, one lost, six survive both, 27 fail both; moderate unrestricted two rescued, none lost. Severe seasonal one lost; moderate seasonal identical trajectories and results (no blocked birth in any run).

### Unrestricted breeding
| Mean per run | Severe control | Severe gate | Moderate control | Moderate gate |
|---|---:|---:|---:|---:|
| Population-ticks | 6409.25 | 7215.10 | 12682.02 | 12966.90 |
| Births | 110.53 | 127.97 | 238.20 | 242.28 |
| Final population | 3.42 | 5.50 | 22.23 | 23.52 |
| Feasible birth attempts | 110.53 | 130.80 | 238.20 | 247.57 |
| Shortfalls | 2.10 | 2.83 | 3.85 | 5.30 |
| Actual blocked births | 0 | 2.83 | 0 | 5.30 |
| Preservation cost | 1172.25 | 1317.12 | 2235.12 | 2292.68 |
| Expired stock | 3.92 | 6.70 | 16.05 | 17.45 |

Severe unrestricted +12.6% population-ticks, +15.8% lifetime births; a plausible restraint advantage but only 2.83/130.80 (2.2%) actual feasible attempts blocked. Small changes to births change later stochastic trajectories, so these 40 matched seeds do not establish a reliable general effect or optimum. First summer starts and first winter entrances are identical under each paired treatment (no births blocked in first summer). Severe mean entering winter 108.3 population and stock 981.08, end 1.80→2.23; first-winter survival 29→31/40. 92 of 113 blocked trials occurred during first winter. Moderate 123 of 212 blocked trials occurred during first winter; end population 8.12→7.92. Severe unrestricted no joint survival 5→7/20, joint 2→5/20. Moderate no joint 16→18/20, joint 20→20/20.

### Seasonal breeding
Severe only eight total blocked trials (all second summer), population-ticks 10340.75→10265.90 (-0.7%), births 74.90→74.03, final population 17.62→17.23, preservation cost 1689.90→1676.20, expiry 110.45→111.00. Moderate none blocked, all measures identical, mean births 97.53, population-ticks 11921.50. Seasonal breeding rule already avoids most candidate shortfalls under this particular buffer; adding a simple gate to it gives little benefit and may disturb a viable trajectory. Tested seasonal rule does not automatically generalise to irregular or unusually long winters.

## Conclusions and limitations
This is a first calculated planning rule, not a validated carrying-capacity model. Population growth is constrained relative to current usable stock only, no equation for remaining seasonal demand, forecast harvest, spoilage/collection costs, expected age losses or reserve redistribution. Perfect census is not the same as universal food access. The intervention is infrequently binding; an observed improvement in unrestricted survival is suggestive, not conclusive. No human policy or ethical prescription follows from an artificial organism reproduction experiment. Both controls use sharing; this does not isolate ethics or collective advantage.

Next: separate reserve-target allocation rule; evaluate graduated reserve targets (relative to expected deficit) and then combine with planning including empirical observations of harvest and uncertainty. Expand or pool reserve access only in separate version, test irregular climate and independent seeds before claiming reliable generalisation. Retain V032 strong seasonal baseline. No retuning of V033.

## Reproduction
Standard-library Python. python -m unittest discover -q; python compare.py --scale fine --climate severe --out NEW_DIRECTORY --v32 PATH_TO_VERSION_032 (repeat geography/climate cells using prescribed comparison folder names for python analyse.py). Replay via python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out example_replay --verify; node test_replay.cjs before compression. Decompress replay.html.gz and open locally. Full per-run datasets, windows, sources, matched contrasts and replay included.
