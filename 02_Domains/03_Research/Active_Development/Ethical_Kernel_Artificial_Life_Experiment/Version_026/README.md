# Version 026 — Seasonal resource economy
Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 17 December 2026 · 0.26.0

Continues [Version 025](../Version_025/README.md). The author proposed recurring scarcity, resource longevity, and shared infrastructure as potential sources of civilisational resilience. See fixed [protocol](PROTOCOL.md) committed with source and tests before full batch results. This version changes the timing of resources, not storage strategy or processing physics. 40-tick summer, 40-tick winter; five cycles, 400 ticks. Same expected annual ordinary renewal and exact annual opportunity input; realised ordinary renewal differs with stochastic draws and saturation. Moderate: .12/.04 renewal and 60/20 stock per eight-tick pulse. Severe: .16/0 and 80/0. Constant: .08 and 40 per pulse. Every 80-tick year gets 400 gross cache energy, each run 2,000; 0-stock pulses still preserve seeded locations. Ordinary landscape fertility checkerboard remains fixed. Private preservation extends original six-tick cache expiry by 24 ticks, carry capacity 12, reactive deposit/withdrawal triggers retained; no pooled stores, seasonal forecasts, cultivated production, or shock experiment.

360 simulations: two landscape scales, ten matched seeds per scale, sharing direct-transfer strategy held constant, 3 climates × 2 mobilisation modes × 3 provision configurations = 20 runs per cell. All 120 constant prefixes (exact every-tick population, common 25-tick fields) reproduced V024 no-carry or V025 preserved/private/shared. 161 software tests (156 inherited + five new). Matched founder state, identical seeded cache centres across climate/behaviours and exact per-year cache supply verified, tick-level energy and stock conservation. Model logs renewal attempts and saturation separately. The constant control has pseudo summer/winter windows purely for alignment; no true season. Means include extinct runs as zero occupancy rather than discarding them.

## Outcomes

| Climate | Individual no carry | Individual private | Individual shared | Joint no carry | Joint private | Joint shared |
|---|---:|---:|---:|---:|---:|---:|
| Constant | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| Moderate | 17/20 | 19/20 | 16/20 | 18/20 | 17/20 | 17/20 |
| Severe | 0/20 | 0/20 | 0/20 | 1/20 | 0/20 | 0/20 |

Surviving at tick 400: 120/120, 104/120 and 1/120, respectively. First winter end at tick 80: moderate 18,20,19,20,19,19 surviving out of 20 per arm; severe 1,3,1,2,0,0. No sustained benefit of existing shared processing demonstrated for survival, and the severe environment nearly eliminates all treatments. Moderate individual private vs no carry: +2 survivors (3 matched gains, 1 loss), +8.94% population-ticks; shared vs private -3 survivors (1 gain, 4 losses), -11.60% population-ticks. Moderate joint shared vs private: same survival (two gains/two losses), +3.50% population-ticks; joint shared vs joint no carry -1 survivor and -4.51% population-ticks. These small samples do not establish statistical superiority. Severe joint no carry survivor is one observation, not evidence of superiority.

### First winter — population at risk

| Climate | Collection | Provision | Mean population at summer end | Mean population at winter end | Mean food inventory at summer end | Mean food later drawn in first winter |
|---|---|---|---:|---:|---:|---:|
| Moderate | Individual | None | 98.7 | 3.5 | 0 | 0 |
| Moderate | Individual | Private | 96.3 | 4.0 | 31.5 | 30.2 |
| Moderate | Individual | Shared | 95.3 | 3.6 | 29.2 | 27.4 |
| Moderate | Joint | None | 100.0 | 3.0 | 0 | 0 |
| Moderate | Joint | Private | 96.2 | 3.6 | 33.6 | 33.0 |
| Moderate | Joint | Shared | 96.0 | 3.3 | 31.1 | 32.2 |
| Severe | Joint | Shared | 135.9 | 0.0 | 44.7 | 36.5 |

Stock and draw are population totals averaged across runs; winter draw can include new winter deposits. Severe summer peaks around 135–138 organisms/arm, with nearly all gone by tick 80. On moderate climate, 40 winter ticks and metabolism two units/tick mean a substantial bridge is needed; actual ordinary forage partially supplies it. Private carrying capacity is 12, maximum body energy 40, and combined intake capped at four; severe no-renewal winter can be survived only if residual ordinary stock and/or reserves suffice. Much of the summer abundance is either consumed or converted into births before winter; available private storage is tiny relative to the aggregate requirement. The fixed surplus trigger stores without anticipating winter, and the preserved expiration extension 24 ticks does not guarantee survival to the end of a 40-tick winter. No immediate starvation rescue events (specific pre-metabolism counter) occurred, although stored food was consumed in winter, usually past natural expiry. The original goal is not thereby disproven; these are results of specified model constraints.

### Potential vs realised renewal

| Climate | Mean stock-renewal attempts | Mean realised regrowth | Mean blocked via full cells |
|---|---:|---:|---:|
| Constant | 35,923.75 | 33,567.73 | 2,356.03 |
| Moderate | 35,895.45 | 26,737.55 | 9,157.90 |
| Severe | 35,894.30 | 14,197.22 | 21,697.08 |

Aggregated across 120 runs each. Identical nominal annual renewal probability does not guarantee realised availability; capacity saturation and extinction feed back on successful supply. Severe summer growth saturates many cells, then no winter growth; after extinction the world fills and attempts are blocked. This is a genuine endogenous difference, not a secretly changed nominal budget. It also makes full-horizon realised regrowth a consequence as well as a potential driver of population outcomes. All opportunity pulses remain exactly budget-matched. Detailed 40-tick window and paired results retained. Mean winter retention is defined only for at-risk start populations and can exceed 1 when a tiny surviving group rebounds; use absolute means, first winter and final extinction counts rather than that ratio alone.

## Next research question

Before introducing a still harder black-swan scenario, test anticipatory adjustment and preservation horizon at the same seasonal settings. Compare independently available strategies: reactive fixed threshold versus season-aware surplus allocation, and existing 24-tick extension versus longer explicitly costed shelf life and higher capacity, varied separately and factorially rather than hard-wiring success. Record size of reserves per capita at season boundary, resource losses, preservation cost, reproduction trade-off, and actual winter starvation/retention. A simultaneous jump to full group pooling would obscure mechanism; compare private vs pooled ownership only after adequate temporal capacity and planning are isolated. Severe baseline is useful as a limiting case; consider moderate severity first with preset sensitivity, not tune to force expected survival. This is also evidence of a need to represent group stewardship of resources across time, beyond temporary collection/processing. The experimental result must be preserved without retrospective parameter fixes.

## Reproduction
From this folder run `python -m unittest test_model test_mobilisation test_preservation test_infrastructure test_seasonal_ecology -q`; `python compare.py --scale broad --climate moderate --out rerun` (six combinations fine/broad × constant/moderate/severe, original archive directories required for constant check), then `python analyse.py`. Tables include exact population trajectories, 20-tick samples, 40-tick seasonal windows, founder and pulse records, invitations, groups, processing facilities and manifests. Example moderate scenario 300 ticks, extract example_replay/replay.html.gz; replay control check using mocked DOM/canvas, not real browser. Recreate using `python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out rerun_replay --verify`. Example one seed is illustrative, not representative.
