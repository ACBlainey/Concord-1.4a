# Baseline artificial-life model — v0.1.0

**Date:** 16 December 2026. **Project:** Concord 1.4a, Ethical Kernel Artificial-Life Experiment.

This first implementation establishes an independent-organism baseline. It does not implement ethics, communication, memory, attack, predation, alliances, genotype evolution, or group survival. These are later research stages, not absent results. All individuals have the same biological parameters. The model was written for this project, using general ideas illustrated by [NetLogo Wolf Sheep Predation](https://ccl.northwestern.edu/netlogo/models/WolfSheepPredation) and [Mesa core model examples](https://github.com/mesa/mesa/blob/main/mesa/examples/README.md), including Sugarscape. No upstream code was copied. Standard-library Python was chosen to make the entire mechanism inspectable and reproducible without external packages.

## Run it

Python 3.10 or newer (tested with 3.12.16). From this directory in a terminal:

```sh
python -m unittest -v
python run.py run --seed 1 --steps 500 --verify --out my_run
python run.py batch --seed 1 --runs 30 --steps 500 --sample-every 10 --verify --out my_batch
python run.py replay --seed 1 --steps 300 --sample-every 5 --verify --out my_replay
```

On Windows use `py` rather than `python` if necessary. Each output directory must not already exist; choose a new name when repeating. Open `my_replay/replay.html` in your browser. The replay is an offline record of the actual Python run, with play/pause, stepping, seek, reset and speed controls. It uses no network or external assets. The blue circles show agents and their energy bars; square patches vary in brightness with food. These shapes are distinguishable without hue.

A ready-generated example is in `example_replay/replay.html`: download the file and open it locally, rather than expecting GitHub's source preview to play it. No Python is required to watch the saved replay; Python is required to generate a new one.

For parameter overrides, create a JSON file such as `{"regrowth":0.08,"initial_population":80}` and add `--config parameters.json` to any command. Unspecified parameters retain the defaults; every run records the effective configuration and seed in its manifest. Batch mode uses consecutive seeds starting from `--seed`. `--sample-every` changes recording frequency, not the model. Tick 0 and the last tick are always recorded.

## Rules and scheduling

1. Fixed rectangular grid (40 × 28 by default), hard edges, one agent per cell. At tick zero each cell receives a uniformly random integer amount of food in [0, capacity]; initial organism cells are sampled without replacement. No fixed food patches, group territories or population-wide rewards.
2. At each tick every non-full food cell independently has a probability of gaining one food energy unit. Food sources are an explicit exogenous energy input.
3. Shuffle the agents present at tick start using the seeded generator. Each acts once in that random order, paying metabolism and incrementing age. If energy becomes zero, it dies of starvation. If age reaches max_age, it dies of old age (starvation takes precedence).
4. Randomly choose an empty von Neumann neighbour or stay in place, uniformly. The agent has no food-seeking policy, explicit perceptual sharing or long-range information. Occupancy is updated sequentially.
5. Harvest up to intake, remaining food and remaining body-energy capacity; one food unit becomes one body-energy unit.
6. When energy reaches birth_threshold, an agent attempts reproduction with birth_probability. If an adjacent site is vacant, split current energy approximately in half (integer remainder retained by parent) and place a newborn there. Newborns occupy space but do not act until the next tick. All other traits are fixed. Residual body energy on death leaves the model; it is not converted to food or transferred.
7. Record counts, food and energy. Extinction is absorbing for organisms; food continues regrowing through the chosen horizon. The reported extinction time is the first zero-population tick, or blank if not observed. Survival does not mean indefinite persistence.

The scheduler, move and reproduce rules are design choices for the initial baseline, not established biology. In later comparative experiments activation scheduling, spatial arrangements and resource flow need sensitivity tests; the same rules should apply across strategies except the expressly manipulated variable.

## Default configuration

| Parameter | Default |
|---|---:|
| Initial world | 40 × 28 |
| Initial organisms | 60 |
| Initial and maximal body energy | 14, 40 |
| Metabolism per tick | 2 |
| Per-cell food capacity | 8 |
| Maximum intake per turn | 4 |
| Food growth probability | 0.16 |
| Reproduction threshold, probability | 24, 0.10 |
| Max age (ticks) | 100 |

All parameters are arbitrary exploratory units, not fitted to a species or optimised for longevity. Food regeneration and initial resource availability strongly affect the baseline. There is no death or birth bonus for any ethical category: there are no categories yet.

## Initial baseline observation (not an ethical experiment)

Saved results in `baseline_batch/`: default configuration, seeds 1–30, 500 ticks, samples every 10 ticks, conservation checked at every tick.

- 30/30 runs retained organisms at tick 500; extinction was not observed by that horizon.
- End populations: minimum 38, mean 51.37, maximum 64.
- Peak populations: minimum 61, mean 70.40, maximum 78.
- Mean completed lifespan across the 30 per-run means: 50.36 ticks (excludes organisms still alive at the horizon, so not unbiased lifetime expectancy).
- Across runs, mean cumulative births 466.4, mean starvation deaths 394.27 and mean age deaths 80.77.

These are descriptive statistics from the selected parameters and seeds. They are not evidence that cooperation works, nor that the baseline survives indefinitely. No calibration sweep or holdout seed set has yet been performed. This run is developmental reference material, not a preregistered test.

## Verification

Nine standard-library unit tests passed: determinism and seed differences, accounting and occupancy, forced starvation, forced age death, birth energy conservation, newborn scheduling, blocked birth in a full grid, sampling invariance, invalid parameter rejection and initial extinction (some covered within the same test). The 30-run batch and the saved replay also passed conservation assertions. The replay's JavaScript playback, stepping, scrubbing and reset logic was exercised using a mocked DOM/canvas under Node. A full browser rendering test could not be completed in the execution environment because no runnable Chromium executable was installed; visual appearance and browser compatibility remain to be checked on the user's computer.

Data schema: `manifest.json` stores version/config/seed list/horizon/sampling; `summary.csv` stores each run's peak, extinction and last-tick stats; `timeseries.csv` stores each sampled tick by seed. Empty means no applicable observation. All energy counters are cumulative; living age and completed lifespan include different samples. The generated replay stores sampled world states and the same statistics.

## Next milestone

Add an explicitly costed interaction mechanism and matched noncooperative control, then compare across seeds and environmental regimes. Keep this baseline version unchanged as a developmental reference. Later versions should record actual communication and assistance, distinguish individual from aggregate/group outcomes, and test failures as well as advantages. No empirical claim about real civilisation follows solely from a synthetic model.
