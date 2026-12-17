# Version 027 — Seasonal reproductive restriction and anticipatory preservation
Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 17 December 2026 · 0.27.0

Continues [V026](../Version_026/README.md). The author proposed limiting continuous conversion of abundance into births, inspired by seasonal reproduction in biological systems. [Protocol](PROTOCOL.md), source, tests and factorial design committed before running the full comparison (9704d247ee7e35a6f9127b1ff54f70252e840018). All 320 simulations completed, 168 software tests passed, 80 exact V026 baseline regressions (every-tick population and common 20-tick sampled fields), matched founder and annual opportunity pulse checks, energy accounting every tick. Same 40-tick summer/40-tick winter, 400 ticks, 2 geographical scales, 10 matched seeds per scale. Both collection arms use sharing, truthful information and identical shared processing infrastructure, but food ownership remains private. Individual denotes individual opportunity collection (not an independent/non-sharing strategy).

Breeding restricts births to first 20 ticks of summer (one quarter of annual cycle; no change to probability or cost when permitted). Planning protects stored food during the second half of summer by reducing withdrawal target to 3 body-energy units from 8, and lowers deposit body-energy floor from 12 to 8 in a facility. No change to existing physical constraints, 24-tick preservation extension, maximum personal inventory 12, throughput, setup payments, or food ecology. Calendar supplied rather than learned. Neither factor is compulsory human reproductive policy: these are artificial organism behaviour rules. Exact timing and thresholds chosen as explicitly fixed exploratory parameters rather than inferred from biology.

## Survival and population
Each row has 20 matched seed/scale runs. Counts surviving tick 400:

| Climate | Collection | Baseline | Breeding | Planning | Both |
|---|---|---:|---:|---:|---:|
| Moderate | Individual | 16 | 19 | 20 | 20 |
| Moderate | Joint | 17 | 20 | 14 | 20 |
| Severe | Individual | 0 | 13 | 0 | 8 |
| Severe | Joint | 0 | 12 | 0 | 9 |

Pooled across both collection modes (40 runs per arm):

| Climate | Arm | Survived 400 | Survived first winter | Mean population-ticks | Mean births | Mean starvation deaths |
|---|---|---:|---:|---:|---:|---:|
| Moderate | Baseline | 33 | 38 | 14,194.3 | 395.25 | 425.0 |
| Moderate | Breeding | 39 | 40 | 13,603.8 | 178.85 | 160.4 |
| Moderate | Planning | 34 | 39 | 14,250.85 | 402.9 | 428.075 |
| Moderate | Both | 40 | 40 | 13,475.25 | 177.0 | 159.8 |
| Severe | Baseline | 0 | 1 | 5,786.825 | 143.75 | 203.75 |
| Severe | Breeding | 25 | 40 | 8,685.35 | 104.3 | 133.475 |
| Severe | Planning | 0 | 2 | 5,783.525 | 143.95 | 203.95 |
| Severe | Both | 17 | 40 | 8,256.7 | 99.125 | 134.125 |

Severe breeding-alone survival rises from zero to 62.5%, and population-ticks by 50.1%. All restricted arms survive their first severe winter. Moderate breeding reduces cumulative occupancy by 4.2% although more populations survive, reflecting fewer births and lower peak demand. Starvation death counts are much lower but partly reflect fewer births; do not confuse death counts with per-person risks. Planning alone yields mixed results; adding it to breeding raises moderate survival from 39 to 40 but reduces severe survival from 25 to 17. The severe survival risk-difference interaction is -20 percentage points (both minus breeding minus planning plus baseline). These are descriptive matched results, not inferential significance or proof of an optimal calendar.

## Resource retention and the first winter
Stock is preserved food only (not total landscape stock or net surplus). Per capita is the mean of run-level ratios among populations present at the summer boundary.

| Climate | Arm | Mean summer-end population | Mean stored food | Mean stock/person | Mean winter-end population |
|---|---|---:|---:|---:|---:|
| Moderate | Baseline | 95.675 | 30.125 | .315 | 3.45 |
| Moderate | Breeding | 72.325 | 34.45 | .475 | 14.825 |
| Moderate | Planning | 96.3 | 36.125 | .375 | 3.325 |
| Moderate | Both | 72.05 | 37.725 | .524 | 14.625 |
| Severe | Baseline | 137.2 | 45.125 | .331 | .025 |
| Severe | Breeding | 94.55 | 47.1 | .497 | 6.6 |
| Severe | Planning | 136.425 | 52.65 | .389 | .05 |
| Severe | Both | 94.35 | 51.45 | .544 | 6.625 |

Breeding alone reduced severe summer-end population by 31.1%, increased aggregate stocks by only 4.4%, but increased stock per capita by 50.2%. This supports the proposed demand-channel mechanism rather than assuming unused reproductive energy is automatically transferred to a store. Baseline severe stock is tiny compared to 40 winter ticks at metabolism 2; ordinary food remaining on the landscape and body energy are also important. Combined gives more stock per organism but inferior final severe survival: at first winter end it has a comparable population, then diverges over subsequent seasons. More storage is not necessarily beneficial under finite preservation horizon, costs and changed intake/movement choices. Across the full severe horizon mean food expired is 26.475 baseline, 55.05 breeding, 28.0 planning and 59.85 both; greater longevity can increase total opportunities to store and expire. This is not a causal decomposition of the disadvantage. Do not retrospectively tune the policy to fix the outcome.

Joint vs individual collection does not show a consistent survival advantage in this version. With breeding alone in severe climate, 12/20 joint vs 13/20 individual survive. Both collection arms are social sharing configurations, not a test of the entire kernel or civilisation. Context: no shock experiment, agriculture, learned seasons, resource transfer between stored-food lots, pooled ownership or differential fertility timing tested here. The first-half summer restriction is a proxy, not evidence of universal breeding season timing. The observed gain is not evidence for regulating human reproduction.

## Next experiment
Isolate longer shelf life and storage capacity, retaining both restricted/unrestricted reproduction comparators where feasible. A good first step is duration independent of capacity, with predeclared processing costs. Measure resource retained at summer and winter boundaries, cost, actually consumed stock, spoilage, survival and population-ticks; preservation must be feasible and usable before a pooling or productive reinvestment experiment. The current result demonstrates why population growth cannot serve as the sole objective or surplus proxy. No civilisational take-off has yet been observed.

## Reproduction
Run `python -m unittest discover -q`, then `python compare.py --scale broad --climate moderate --out rerun --v26 ../Version_026` (adjust archive path for local layout); four combinations fine/broad × moderate/severe. `python analyse.py` expects the four original-named comparison folders. Exact trajectories, sampled series, founders, opportunities, joint events, facility and alert records, and seasonal windows are included. Contrasts and paired differences include the interaction difference-of-differences. Example replay with both mechanisms, moderate climate seed 1, 300 ticks, extract example_replay/replay.html.gz and open locally. Recreate with `python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out example_replay --verify` (directory must not exist); Node replay control smoke test passed with mocked DOM/canvas, not real browser.
