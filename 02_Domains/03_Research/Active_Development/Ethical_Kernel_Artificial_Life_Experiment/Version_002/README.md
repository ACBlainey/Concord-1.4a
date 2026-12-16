# Version 002 — costly resource sharing (v0.2.0)

**16 December 2026 — Concord 1.4a, Ethical Kernel Artificial-Life Experiment.** Extends [Version 001](../Version_001/README.md) without changing its files. Stage 2 tests one behavioural operation, not the complete Ethical Kernel.

## Mechanism

Default biology and world dimensions are unchanged. Every organism still has the same mobility, metabolic consumption, reproduction rules and lifespan. Three initial conditions are available: independent (no sharing), sharing (all share), mixed (half share, randomly assigned; for odd populations, round sharers down). Offspring inherit the parent's strategy without mutation. There are no groups, reputation, reciprocity, memory, predation, negotiation or information sharing yet.

After harvesting and before reproductive evaluation, a sharing agent may transfer energy once to a randomly chosen adjacent living organism of either strategy whose energy is at or below 8. The donor retains at least 18 units after paying both the amount delivered (up to 4 units) and a 1-unit overhead. Transfer is limited by the recipient's capacity; no cost is paid if no positive transfer occurs. Recipient and donor types, total transferred energy and cost are recorded. An independent agent can receive but cannot give. Sharing is mandatory for eligible model agents, not a simulation of consent, morality, cognition or subjective experience.

Agents activate in shuffled order; a recipient may have acted already or may act later, and newborns can receive before their first activation. Dead agents cannot be rescued. Equal biological rules are unchanged across strategies, but assistance can alter subsequent births, movement opportunities and survival. A donor gives to needy adjacent recipients without in-group preference. No fitness premium or additional resources are introduced.

### New configuration
| Field | Default |
|---|---:|
| strategy | independent |
| share_amount | 4 |
| share_cost | 1 |
| donor_reserve | 18 |
| recipient_threshold | 8 |

The ranges are validated in Config. These are illustrative parameters, not empirically calibrated or inferred ethical principles.

## Matching and scheduler changes

Version 002 introduces separate pseudorandom streams for environmental regeneration, initial strategy assignment and target choice. Each regeneration opportunity uses one draw per cell per tick, even at capacity; this aligns external random opportunities across treatments with the same seed. Initial food and locations are generated identically within matching seeds. Treatment states diverge, so realised growth and activation draws can differ: this is not a replay of identical histories. Consequently the independent control in this version is the appropriate comparison, and the original Version 001 trajectories need not be reproduced exactly. We preserve Version 001 as a baseline reference.

## Reproduction

The default run and batch commands are as in Version 001; add `--strategy` to specify treatment or use JSON configuration. With Python 3.12.16:

```sh
python -m unittest -v
python compare.py --runs 20 --seed 1 --steps 500 --sample-every 25 --out my_comparison
python run.py replay --strategy mixed --seed 1 --steps 300 --sample-every 5 --verify --out my_replay
```

The output directories must not exist. Download `example_replay/replay.html` and open it locally to watch a saved mixed run. Squares denote sharers, circles independent organisms; the dashed line shows sharers, solid line total population. No external dependencies or live server. Python emits the frames, so playback is not a second simulation.

Run `node test_replay.cjs` for the optional replay control smoke test. All 15 Python tests passed: the nine from V001 plus exact donor cost, no independent transfers, reserve, matched external RNG opportunities, mixed-population conservation and inheritance. All 180 comparison runs passed per-tick accounting checks, including separate conservation of each strategy's population, overhead, and recipient totals. The replay control test passed with mocked DOM/canvas; full browser rendering was not independently tested.

## Exploratory comparison 001

Three levels of food regrowth (0.08, 0.16, 0.24), three treatments, seeds 1–20 in every condition, 500 ticks. All biological quantities otherwise fixed. 180 runs total. Conditions and transfer parameters were selected before these runs, not tuned to the result. The comparison is exploratory (no independent holdout, formal significance claims or parameter sweep).

| Resource regime | Strategy | Survived to tick 500 | Mean final population | Mean observed survival ticks | Mean completed lifespan* |
|---|---|---:|---:|---:|---:|
| Scarce | Independent | 17/20 | 11.00 | 447.10 | 40.82 |
| Scarce | Sharing | 19/20 | 14.85 | 487.55 | 42.01 |
| Scarce | Mixed | 18/20 | 16.50 | 485.70 | 42.01 |
| Reference | Independent | 20/20 | 53.40 | 500.00 | 50.47 |
| Reference | Sharing | 20/20 | 52.45 | 500.00 | 52.09 |
| Reference | Mixed | 20/20 | 50.20 | 500.00 | 50.65 |
| Abundant | Independent | 20/20 | 91.85 | 500.00 | 54.70 |
| Abundant | Sharing | 20/20 | 87.75 | 500.00 | 57.79 |
| Abundant | Mixed | 20/20 | 85.90 | 500.00 | 56.28 |

*Mean of per-run mean ages at death only, excluding organisms alive at the horizon. It is not an unbiased life expectancy estimate. Mean observed survival ticks are restricted to the 500-tick horizon, not predicted extinction times of survivors.

### First observations and qualifications

- Under scarce resources, sharing had two fewer extinctions than independent and mixed one fewer. On 14/20 matched seeds each of sharing and mixed ended with more organisms than independent (six fewer). The survival sample is too small to establish a reliable effect. Scarcity might be a context in which this mechanism is beneficial.
- Under reference and abundant resources all populations persisted; mean final counts were lower for sharing and mixed than independent. Sharing nevertheless had a larger mean completed lifespan in these samples. Population size, individual age at death and population persistence measure different properties; none alone measures civilisation or even defined group longevity.
- Sharers started as 50% of mixed populations. Final mean sharer/independent counts were 4.9/11.6 (scarce), 15.2/35.0 (reference), and 29.55/56.35 (abundant). These aggregate counts suggest share-strategy decline relative to independence under the model, but do not establish what happened in every seed or why. Low frequency may impair interaction benefits. The model permits free receipt of costly support; this is not a test of reciprocity or autonomy.
- Mean transfer counts over 500 ticks for all-sharing populations were 19.65, 102.65 and 261.45 respectively in scarce, reference and abundant regimes. Aid is rare under scarcity because surplus is rare. The mechanism and costs are explicit; more transfers are not a success criterion.

The distributions and matched differences, including negative cases, are retained. No claims of proof, optimality, or real-world effects are warranted. The experiments test unaffiliated local resource sharing, not information fusion or civilisational-scale intelligence. Future experiments should vary overhead, threshold, relatedness, reciprocity and environmental disturbances with predetermined parameter sets and new seed ranges. Group survival requires introducing an explicit definition of a group. A separate future treatment can model conditional reciprocal assistance and distinguish stabilised exchange from indiscriminate sharing.

## Data preservation

`comparison_001/manifest.json` contains design parameters; `summary.csv` one row per run; `aggregate.csv` nine cell means and survival counts; `paired_deltas.csv` same-seed treatment differences versus independent; `timeseries.csv.gz` losslessly compressed complete sampled histories. Open the gzip with 7-Zip or decompress using Python's gzip module. `example_replay/` contains separately generated seed 1, mixed/reference, 300 ticks and samples every five ticks. The tables are descriptive without sampling adjustment or formal uncertainty estimates. All records remain available alongside code.
