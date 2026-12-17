# Version 034 — Graduated reserve targets and interoperational planning
17 December 2026 | Concord Ethical Kernel Artificial Life Experiment

## Research question and method
After V033's prospective birth-buffer test, examine feedback on ordinary reserve allocation independently and jointly. Alex proposed a resource/population planning architecture that acts in both directions; see also Cross-Domain Research Note 001. Fixed pre-trial protocol defines four arms (base: neither new gate; reserve: V033 birth gate; target: graduated accumulation; both). All use V032 selective expiry-aware rotation. Net accumulation is capped by deficit relative to current population * metabolism * (3 ticks early summer, 6 ticks late summer and winter), counting only usable stock beyond the horizon. Existing physically feasible deposit maximum, fees, energy floor, rotation, food input and high-value preservation unchanged. Below target the existing processing rate applies (not an increased rate); above target do not intentionally destroy resources. Rotation may exchange stock at target. Capped units count otherwise feasible net allocation at that decision, not a measured absolute food saving (units may be reallocated later). Birth gate tests prospective population at three ticks, same as V033. Both share an idealized current census, no future harvest forecast, no distributed access guarantee. The two simultaneous rules have an anticipated compatibility problem: early target supports present population, whereas birth requires a buffer for the additional member. No retuning.

## Validation
640 matched trials, 400 ticks: 2 geographic scales x 2 climates x 2 mobilisation modes x 2 calendars x 2 birth gates x 2 allocation gates x 10 seeds. 320 V033 controls reproduced exact per-tick population trajectories and all common 20-tick samples. Matched founder/pulse schedule and per-tick energy, origin-specific stock and counter conservation verified. 206 Python tests (200 existing and six new) passed; replay mocked DOM/canvas controls passed, not actual browser verification. Full factorial paired contrasts and arithmetic interaction (both-target-reserve+base) recorded; differences are descriptive, not inferential proof.

## Results
| Climate | Calendar | Base | Birth gate | Reserve target | Both |
|---|---|---:|---:|---:|---:|
| Moderate | Unrestricted | 36/40 | 38/40 | 36/40 | 38/40 |
| Moderate | Seasonal | 40/40 | 40/40 | 40/40 | 40/40 |
| Severe | Unrestricted | 7/40 | 12/40 | 7/40 | 21/40 |
| Severe | Seasonal | 40/40 | 39/40 | 40/40 | 40/40 |

Each cell 40 matched runs pooling scale/mobilisation. Severe unrestricted both versus base: 19 saved, five lost, two survive both, 14 fail both; survival net +14/40. Target alone six saved/six lost. Birth gate alone six saved/one lost. Joint-effect survival interaction +9/40 (+22.5 percentage points), not equivalent to nine individual rescues. No-joint severe unrestricted 5/7/5/11 of 20, joint 2/5/2/10. Moderate unrestricted both four saved/two lost. Not proof of generalised synergy; seeds, rule parameters and changes to subsequent stochastic trajectories matter.

## Key means per run
| Climate / calendar | Metric | Base | Birth gate | Target | Both |
|---|---|---:|---:|---:|---:|
| Severe unrestricted | Population-ticks | 6409.25 | 7215.10 | 6583.93 | 9080.35 |
| | Births | 110.53 | 127.97 | 116.47 | 174.97 |
| | End population | 3.42 | 5.50 | 3.58 | 10.47 |
| | Preservation cost | 1172.25 | 1317.12 | 1013.02 | 1430.85 |
| | Expiry | 3.92 | 6.70 | 1.65 | 8.03 |
| | Blocked births | 0 | 2.83 | 0 | 58.20 |
| Severe seasonal | Population-ticks | 10340.75 | 10265.90 | 10517.02 | 8528.38 |
| | Births | 74.90 | 74.03 | 96.75 | 43.30 |
| | End population | 17.62 | 17.23 | 19.27 | 8.50 |
| | Preservation cost | 1689.90 | 1676.20 | 1357.65 | 1030.45 |
| | Expiry | 110.45 | 111.00 | 45.77 | 68.42 |
| | Blocked births | 0 | 0.20 | 0 | 89.00 |
| Moderate unrestricted | Population-ticks | 12682.02 | 12966.90 | 12814.98 | 13302.25 |
| | Births | 238.20 | 242.28 | 247.15 | 249.28 |
| | End population | 22.23 | 23.52 | 22.65 | 23.55 |
| | Preservation cost | 2235.12 | 2292.68 | 1973.00 | 2031.97 |
| | Expiry | 16.05 | 17.45 | 11.57 | 14.62 |
| | Blocked births | 0 | 5.30 | 0 | 71.80 |
| Moderate seasonal | Population-ticks | 11921.50 | 11921.50 | 12075.55 | 9359.95 |
| | Births | 97.53 | 97.53 | 119.70 | 57.88 |
| | End population | 21.35 | 21.35 | 19.95 | 9.82 |
| | Preservation cost | 1986.45 | 1986.45 | 1613.25 | 1180.08 |
| | Expiry | 67.58 | 67.58 | 33.35 | 36.27 |
| | Blocked births | 0 | 0 | 0 | 94.80 |

Severe unrestricted both: +41.7% population-ticks, +58.3% cumulative births, ~3.06 times end population versus base; first winter population 108.30→109.67 entering, 1.80→3.58 exiting, 29→33/40 still alive. Comparative survival improved despite some previously surviving seeds failing. Mean blocked trials 58.20 vs 2.83, most in summer (2213/2328 vs 12/113 for birth gate only). Severe unrestricted total population-tick interaction approximately +1690.57 per run.

Severe seasonal target alone: 100% survival, processing cost down 19.7%, expiry down 58.6%, population-ticks up 1.7%. First winter entering 61.27→73.50, exit 30.10→18.20; both enters 56.60 exits 35.02 but longer-run population-ticks down 17.5% vs base. All 3560 combined blocked trials occur in summer (all eligible calendar opportunities occur in early summer), versus eight in birth-gate-only. Mean blocked proportion 89/132.3=67.3%. Moderate seasonal 100% survival all arms; target costs down 18.8%, expiry down 50.6%, population-ticks up 1.3%. Both population-ticks down 21.5%, 3792 blocked summer trials, ~62.1% feasible attempts. Unrestricted moderate modest gains with both, severe benefit much larger. No uniformly best combination.

## Structural interpretation
The early summer target T=6N prevents ordinary net deposits above provisioning for N current organisms. Birth gate requires stock >=6(N+1); that is six additional units. Hence both policies can create a deliberate growth-headroom gap in precisely the existing breeding window. Above-target stock can still exist through prior stock or high-value deposits, expiry-aware exchanges alter usable quantities, and current population changes, so this is not a mathematically absolute prohibition. The high summer blockade is consistent with this tension. The combined constraint may help unrestricted populations avoid excessive growth but suppresses seasonally restricted populations. No group-ethics proof; both arms retain the same sharing setting. Real systems need explicit expansion reserves in addition to operating and emergency reserves, equitable access and distribution, forecasts, costs, uncertainty and timing. In a future isolated test add a predeclared prospective headroom target (e.g. current N plus an explicitly chosen positive increment) during the breeding window while holding birth gate, rotation, supply, capacity and costs fixed; include V034 both and target-only comparators. This tests whether coherent targets relieve the conflict. Do not assume an arbitrary buffer is optimal or generalize artificial-organism reproduction to human policy. Later pursue a separate reserve forecast and distributed/pooled access model.

## Reproduction
Python standard library. python -m unittest discover -q; python compare.py --scale fine --climate severe --out NEW_DIRECTORY --v33 PATH_TO_VERSION_033 (repeat geography/climate cells with prescribed directory names); python analyse.py. Replay: python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out example_replay --verify; node test_replay.cjs before compression. Decompress replay.html.gz and open locally. All data, source, windows, paired contrasts and replay included.
