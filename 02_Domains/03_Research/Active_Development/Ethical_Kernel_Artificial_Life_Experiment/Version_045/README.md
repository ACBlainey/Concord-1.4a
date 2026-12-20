# V045 — Amplitude evaluation I: resource-renewal stress sweep
20 December 2026 | Concord Ethical Kernel Artificial-Life Experiment.

## Origin and purpose
Alexander C. Blainey proposed using a "volume dial" to reduce the amplitude of measured factors until failure appears. V044's 100%-survival expiry-rotation environment concealed differences in resilience margins. This is a method for expanding the evaluation space: systematically vary a bounded dimension, identify a response profile and transition intervals rather than optimising a setting to achieve a preferred result. Environmental amplitude and mechanism amplitude are distinct: the former varies offered opportunities/adversity, the latter the amount/frequency/strength of a specified behaviour conditional on environment. This experiment varies ordinary renewal only. See preregistered [protocol](PROTOCOL.md), commit 651db7133ee34256e4154f8d763f2ad8c5b0877c. The previously proposed individual-planning ablation is deferred, not cancelled.

## Design and verification
V044 expiry rotation, unrestricted breeding, 400 ticks, two geographical scales, 20 previously used seeds (1–10 and 101–110; earlier holdout seeds are now exposed), advanced individual and collective reserve planning, shared processing and preservation. A: independent/personal; B: local direct aid/personal; C: independent/faithful periodic reports; D: aid/faithful periodic reports. These are two behavioural factors within a common supporting system, not a contrast between entire ethical and unethical populations. Six ordinary-renewal amplitudes: 100, 80, 60, 40, 20 and 0 percent of the original phase-specific probability. Nominal average ordinary renewal probability .08, .064, .048, .032, .016, 0. The initial landscape stock, weather order, cache pulses (2000 units), geography, food capacity, individual resource demands, transfer/cost, rotation and all other rules and exogenous signatures unchanged. Renewal rate is physically multiplied, not supplied as an oracle or fitness modifier; zero ordinary renewal still has initial stock and periodic caches. Actual regenerated energy depends on how much room organisms create for renewal.

160 archived V044 100%-level worlds (unrestricted only, not counted as new runs), 800 new reduced-amplitude trials; eight full exact seed-one 100% regressions. Local V044 source and reference tables checked against Git blobs. The first implementation regression exposed only CSV type representation (harsh-winter 0 vs 0.0); exact numerical histories matched. The 100% wrapper was corrected to preserve the underlying type before comparative sweep; all 8 then matched full histories, individual lives, founder/episode records, archived population and sampled fields. No change to the reduced-level experiment or parameters. Every run checked resource balance and existing invariants. Exactly one random draw per cell per tick, including full cells; identical total per-tick renewal opportunities within scale/seed/level across all arms and 200 adjacent-scale/seed/level comparisons verified **per-tick** nesting between all adjacent amplitude levels, rather than just cumulative totals. Founders, weather and pulse records checked against V044 for every seed and arm. 254 unit tests pass (251 inherited and 3 new); replay checked with a mock DOM/canvas, not actual browser.

## Results
Each cell 40 matched configurations (two scales and 20 seeds), horizon population nonzero count:

| Ordinary renewal amplitude | A independent | B resource sharing | C knowledge sharing | D combined |
|---|---:|---:|---:|---:|
| 100% | 40 | 40 | 40 | 40 |
| 80% | 39 | 37 | 39 | 39 |
| 60% | 29 | 33 | 32 | 31 |
| 40% | 13 | 7 | 11 | 14 |
| 20% | 0 | 1 | 2 | 0 |
| 0% | 0 | 0 | 0 | 0 |

Amplitude is the ordinary renewal probability multiplier, not total resource availability, realised harvesting or a percent of carrying capacity. Every arm's aggregate survival curve declines along this coarse ladder; relative performance changes between levels. B vs A: 80% one gained/three lost survivals; 60% five gained/one lost; 40% two gained/eight lost; 20% one gain/no loss. C vs A: 80% one gain/one loss, 60% eight gains/five losses, 40% eight gains/ten losses, 20% two gains/no loss. D vs A: 80% one gain/one loss; 60% six gains/four losses; 40% nine gains/eight losses; 20% zero gains/losses. These describe matched outcomes, not evidence of uniform superiority. At zero, mean observed survival duration ranges ~80–82 ticks; all fail by 400. A lower amplitude can cause loss in some matched populations but gain in others.

### Mean cumulative population presence and individual lifespan
Per-run means across 40 configurations per cell:

| Amplitude | A population-ticks | B | C | D | A cohort lifespan | B | C | D |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 100% | 9404.0 | 9671.3 | 9848.5 | 9598.3 | 71.91 | 72.33 | 72.45 | 72.36 |
| 80% | 7106.3 | 7024.0 | 7235.8 | 6936.3 | 64.10 | 63.83 | 64.29 | 63.77 |
| 60% | 5043.6 | 4913.7 | 4846.1 | 4903.2 | 54.79 | 54.20 | 54.31 | 54.41 |
| 40% | 3309.4 | 3323.8 | 3302.7 | 3372.1 | 44.00 | 44.33 | 44.35 | 44.91 |
| 20% | 2543.2 | 2542.1 | 2578.4 | 2551.7 | 36.94 | 36.96 | 37.64 | 37.53 |
| 0% | 2179.7 | 2176.8 | 2178.6 | 2172.8 | 32.54 | 32.45 | 32.54 | 32.48 |

Complete-follow-up cohort includes all births by tick 300 with full possible observation to max age 100, not only organisms selected by completed death. Later censored individual histories retained. Population continuity, cumulative occupancy, individual lifespan, per-exposure starvation and distribution are different metrics. The 60% survival gains of B, C and D over A coincide with lower population-ticks and lower mean complete-cohort lifespan than A. At 40% the combined arm has the highest mean occupancy and complete-cohort lifespan but only one net surviving world more than A (nine gains/eight losses). No single factor dominates all conditions or evaluands. The factorial D−B−C+A contrasts and matched world records are preserved, not interpreted as statistically established synergy.

## Transition brackets and non-monotonic response
Prespecified thresholds use the first descending tested crossing, not interpolation:
| Criterion | A | B | C | D |
|---|---|---|---|---|
| First observed failure (&lt;40/40) | 100→80 | 100→80 | 100→80 | 100→80 |
| Below 90% (&lt;36/40) | 80→60 | 80→60 | 80→60 | 80→60 |
| Below 50% (&lt;20/40) | 60→40 | 60→40 | 60→40 | 60→40 |
| Zero observed survivors | 40→20 | 20→0 | 20→0 | 40→20 |

Arrows identify adjacent sampled amplitudes, not exact deterministic critical values. These four curves have the same coarse first-failure and intermediate brackets, so they do NOT demonstrate separated exact thresholds yet. Difference in margin/curve heights can be measured within a bracket. For individual worlds, 18 of 160 arm/scale/seed response curves re-enter survival at a lower amplitude after at least one failure at a higher amplitude (A=5, B=4, C=6, D=3), despite physically nested renewal opportunities. No aggregate survival increase across adjacent levels. This rules out treating individual survival trajectories as monotonic on this grid; coupled population dynamics (including summer growth, demand, allocation and random path divergence) are possible explanations, not isolated mediation. A blind binary search can miss re-entry. This is not evidence that lower resource input generally helps; all aggregate curves deteriorate. Sample 100% survival is not guaranteed future stability, 0% survival is not universal impossibility across configurations, and horizon survival is not a test of group identity continuity.

## Amplitude evaluation as a reusable research technique
- Define the dial's physical or behavioural meaning, units, bounds, what stays fixed, initial state, data semantics and test horizon.
- Sweep broad levels selected before outcomes, paired exogenous draws across treatment and dose. Preserve all failure and adverse cases. Include controls that distinguish environmental support from the mechanism.
- Record **transition intervals** at declared outcome thresholds, not just winners. Measure multiple outcomes, cost, exposure and failure mode. Where first crossing is not observed, say so instead of extrapolating.
- Identify non-monotonic and reentrant outcomes, distinguish aggregate response from individual curves, and compare local response gradients, not just the endpoint.
- Refine intervals with a fresh registered grid and independent new seeds. Narrowing step width improves resolution, but stochastic variation requires estimating a distribution rather than claiming a single exact universal boundary.
- Only then vary the amplitude of the mechanism itself (e.g., allowable gift size, communication cadence, reserve rotation threshold) at fixed matched environmental levels. Include a zero/off condition when meaningful; costs and realised actions can be nonlinear. Vary one axis at a time initially, then prespecify a two-dimensional response surface if needed. No post-outcome tuning to maximise apparent ethical advantage.

## Suggested next work
V046 environmental refinement: place 5-point increments in observed transition regions, initially 85/90/95 for first failure and 45/50/55 for the 50% horizon-survival transition, optionally 65/70/75 for 90% reliability as a separately specified region; explicitly retain sampled endpoints and 20% all-failure contrast. Use same paired configurations to bridge and a fresh seed set (e.g. 201–210) for independent evaluation, without selecting outcome-driven factors or seed exclusions. Register before execution. Different calendars are a future test; V044 expiry fixed-policy calendar equivalence motivated using unrestricted only but need not persist under lower renewal. Then choose fixed pressure levels spanning non-ceiling conditions and compare behaviour amplitude (e.g. direct gift limit 1–4 and off, preserving fees/eligibility), separately from communication cadence and planning ablation. This begins genuine response-surface evaluation; not a claim the Ethical Kernel is fully operationally tested.

## Reproduction and provenance
Run `python compare.py --scale fine --amplitude 80 --out comparison_fine_080 --prior ../V044` and other scale/amplitude combinations; use --amplitude 100 for seed-one regressions (directories regression_fine/regression_broad); `python analyse.py --prior ../V044`; `python -m unittest discover -q`. V044 checkpoint records needed for full regressions and archived baseline renewal-trajectory construction can be regenerated from prior deterministic source/settings; transient checkpoints not published. Archive each new trial's summary, full population and renewal-attempt trajectories, sampled stats, windows, episode/facility/founder/life records, paired contrasts, interaction, transition brackets, individual response curves and per-tick nesting audits. All earlier versions preserved. This research tests idealised model behaviours, not empirical proof about actual species, people, autonomous intelligence or rights.
