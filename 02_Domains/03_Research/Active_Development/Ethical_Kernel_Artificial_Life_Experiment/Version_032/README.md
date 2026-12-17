# Version 032 — Circulating reserves and expiry-aware stewardship
17 December 2026 | Concord Ethical Kernel Artificial Life Experiment

## Research question
Can rotating private food stock reduce spoilage and improve survival without adding resource input? Alex's observation about rotating emergency reserves motivated the comparison. V030 continuous ordinary preservation improved severe survival but expired substantial food; V031 restricting processing to late summer reduced costs but harmed severe survival. Here all treatments use continuous ordinary preservation, with no calendar gate. See pre-registered PROTOCOL.md.

Three arms: base (reactive withdrawal, no intentional rotation), continuous (exchange oldest usable stored food for fresh whenever there is spare ordinary processing throughput after net stock growth), expiry (same exchange only with <=10 ticks remaining before expiry). Both exchange treatments preserve equal quantities of actual fresh harvest and consume the old quantities, not a free shelf-life reset. Existing processing max two units/transaction, minimum ordinary harvest two, energy floor 12, one fee per positive transaction, shared private capacity 12, source accounting, withdrawal and ecology unchanged. Rotation-only cost counts fees when no net stock growth. Total consumption is not increased by a swap; old food substitutes for fresh food. No extra resources, transfer, climate oracle or breeding change. The threshold was chosen before trials, not claimed optimal. Opportunity-origin lots can also be consumed in an exchange for ordinary harvest. Continuous is limited by real harvest and affordability, not forced for every unit collected.

## Validation
480 runs, 400 ticks (2 geographies x 2 climates x 2 mobilisation modes x 2 breeding policies x 3 rotation rules x 10 paired seeds). 160 V031 base regressions reproduced every population tick and common 20-tick sampled fields. All per-tick energy and origin-specific inventory conservation, founder and pulse matching passed. 195 Python tests (189 inherited, six new), including full-stock swap, partial net growth, expiry boundary, payment and conservation; replay smoke test with mocked DOM/canvas, not a real browser.

## Results
Each cell represents 40 runs pooled across geography and mobilisation.

| Climate | Breeding | Base | Continuous | Expiry-aware |
|---|---|---:|---:|---:|
| Moderate | Unrestricted | 36/40 | 38/40 | 36/40 |
| Moderate | Seasonal | 40/40 | 39/40 | 40/40 |
| Severe | Unrestricted | 8/40 | 23/40 | 7/40 |
| Severe | Seasonal | 37/40 | 38/40 | 40/40 |

Severe seasonal expiry arm: 37 survive both base and expiry, three formerly extinct rescued, none lost. Both mobilisation modes 20/20. Continuous: three rescued, two lost, 35 survive both. Severe unrestricted continuous: 18 rescued, three lost, five survive both, 14 fail both; expiry: two rescued, three lost, five survive both, 30 fail both. Moderate unrestricted continuous: three rescued, one lost, 35 survive both; expiry: two rescued and two lost. Moderate seasonal continuous one lost; expiry all survive.

### Seasonal breeding (means per run)
| Metric | Severe base | Severe continuous | Severe expiry | Moderate base | Moderate continuous | Moderate expiry |
|---|---:|---:|---:|---:|---:|---:|
| Population-ticks | 8411.58 | 5796.60 | 10340.75 | 10304.40 | 6713.88 | 11921.50 |
| Final population | 12.32 | 5.08 | 17.62 | 17.12 | 8.18 | 21.35 |
| Births | 50.20 | 19.68 | 74.90 | 73.75 | 32.15 | 97.53 |
| Processing cost | 1310.05 | 4106.25 | 1689.90 | 1653.60 | 4861.32 | 1986.45 |
| Expired stock | 664.90 | 0 | 110.45 | 868.15 | 0 | 67.58 |
| Stock lost on death | 440.00 | 265.20 | 597.58 | 667.35 | 396.50 | 791.40 |
| End stock | 137.45 | 60.75 | 198.95 | 193.10 | 96.08 | 242.12 |
| Rotation units | 0 | 7239.70 | 785.30 | 0 | 8589.88 | 1005.67 |
| Rotation-only fees | 0 | 3331.05 | 501.00 | 0 | 3977.25 | 638.42 |

Selective rotation severity: expiry down 83.4%, population-ticks up 22.9%, final population up 43.0%, cost up 29.0%. Moderate: expiry down 92.2%, population-ticks up 15.7%, final population up 24.7%, cost up 20.1%. Fees plus expiry decline severe 1974.95→1800.35, moderate 2521.75→2054.03; including death stock loss totals 2414.95→2397.93 and 3189.10→2845.43, respectively. These are raw per-run totals not controlled for population or total harvest. Other costs and terminal inventories differ; not an exact net-efficiency decomposition. Continuous removes expiry in all 160 continuous runs but has enormous additional costs and reduced population-ticks under seasonal breeding. Across severe seasonal runs, continuous rotates stock with mean remaining life about 63.4 ticks (sum remaining life / total units), expiry arm 9.4 ticks. Severe first winter base and expiry entrance population 61.27, stock 698.27 per run, exit 29.65→30.10; benefit mainly accrues over later years. Severe ordinary preservation is now sufficient for 100% observed survival under these specific seeds/conditions, not proof against all winters or longer horizons.

Unrestricted breeding: moderate base/continuous/expiry population-ticks 12522.10/9653.15/12682.02; severe 6503.98/7194.77/6409.25. Severe continuous considerably improves survival with unrestricted breeding (8→23/40) while births decline 112.60→88.05. Its processing cost rises 1181.62→4523.60. Reduced reproductive expenditure is a plausible mediating mechanism, not separately demonstrated; expiry only 7/40. No universal optimal rule. Expiry-aware timing is one simple implementation of reserve stewardship rather than an optimised equation. The experiments share collaborative architecture and remain private stores; no evidence isolating collective advantage or ethical kernel causation.

## Next step
Isolate reserve adequacy-based population planning, building from the proposed graduated stock rule and reserve-demand equation. Keep selective rotation as an explicit factor/control, distinguish expected future supply and emergency buffers from available storage, and later test group rotation/pooling with equal access and cost. Evaluate larger reserve sizes, variable winter severity, independent seeds and horizons later; pure rotation cannot replace depleted stock if there is no harvest, nor recover losses on death before pooling or inheritance exists. Do not tune this version retrospectively.

## Reproduction
Standard library Python. python -m unittest discover -q; python compare.py --scale fine --climate severe --out NEW_DIRECTORY --v31 PATH_TO_VERSION_031 (repeat each scale/climate using prescribed names for aggregation), python analyse.py. Example replay generated with python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out example_replay --verify; node test_replay.cjs before compression. Decompress replay.html.gz to open locally. Full source, per-batch data, paired contrasts, season windows and replay included.
