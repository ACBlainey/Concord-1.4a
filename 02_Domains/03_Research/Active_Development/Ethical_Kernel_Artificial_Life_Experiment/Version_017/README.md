# Version 017 — Regional objectives and exploitation
Concord 1.4a · Ethical Kernel Artificial-Life Experiment · experiment initiated 16 December 2026 · 0.17.0

Continues [Version 016](../Version_016/README.md). V016 introduced a simple prospective evaluation but 50.63% of selected plans aborted at an observed-empty destination. Nearly all selected targets were estimates of a region, yet the action policy treated them as point destinations. This version changes the execution of selected regional goals while retaining the identical V016 forward evaluator. See [PROTOCOL.md](PROTOCOL.md) for fixed pre-execution rules and implementation clarifications.

A selected regional goal denotes the same 4×4 statistical bin; an organism outside moves a legal step nearer its boundary, choosing higher currently observed intake among equally progressing alternatives. On entry (including starting already inside), it searches and feeds within the bin, favouring observed intake first, unvisited cells on a tie, same random draw otherwise. It may stay and reharvest; this does not guarantee any production or imply ownership. The objective lasts at most the original eight actions including travel. It ends earlier on low energy, expiry before entry, blocked travel, death, or two consecutive sub-metabolic exploit harvests (checked next turn). Raw point goals retain their original rules. The centre can be empty without invalidating estimates for the wider area. No hidden map, new RNG, energy bonus, group membership, shared destination, stores or cultivation.

The V016 forecast still uses centre distance and the original candidate first step, and assumes distinct potential harvest cells. The action policy may instead enter earlier, revisit cells or fail to enter. Thus projected returns are not calibrated predictions of the modified behaviour, and aggregate actual harvest is not a causal gain. Entry (an organism is in its target bin) is distinct from completion (reaching the eight-action horizon after entry). Prior point arrivals are not directly equivalent to area completions. The inherited terminal plans_arrived counter now combines raw point arrivals and area completions; area-specific metrics separate entry, terminal completion, exploitation and remote-origin outcomes. An initially-inside objective counts as entry upon its first harvest decision, even if harvest is zero. Regional novelty and centre-based remote telemetry retain their earlier definitions, not measures of actual region-wide forecast accuracy.

480 new simulations matched to 480 archived V016 point planners and contextualized against 480 V015 persistent planners, fixed scarce, fine/broad, reach 12, independent/sharing, six information modes, twenty seeds, 500 ticks. All per-tick resource, occupancy and plan invariants retained; compare all founder starting signatures; first-seed disabled-regional regression for 24 conditions. Primary endpoint population-ticks; secondary survival, harvest, plan usage, geographic cohort survival, entrance and exploitation. No claim that population size alone represents welfare or civilisation.

## Reproduction

Python standard library. `python -m unittest test_model -q` (105 tests). Example `python compare.py --baseline-root ../Version_016 --landscape fixed --regime scarce --scale broad --reach 12 --strategy sharing --out rerun`. `python analyse.py --baseline-root ../Version_016 --persistent-root ../Version_015` rebuilds population and information contrasts, including matched difference-in-differences. Four result directories each retain seven files including compressed sampled histories, exact population trajectories, founder outcomes, per-run summaries and paired deltas, aggregate, and manifest with archived hashes. Replay: regional costly, broad, reach12, scarce, sharing, seed1, 300 ticks; extract `example_replay/replay.html.gz` or regenerate with `python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out rerun_replay --verify`. Node replay controls passed against mocked DOM/canvas, not a live browser.

## Results (completed 17 December 2026)

All 480 new populations survived the 500-tick horizon, as did the 480 matched V016 point and 480 V015 persistent controls. All 24 disabled-region regressions exactly matched prior population histories and common sampled metrics; founder signatures matched. No differential survival at this horizon.

### Area exploitation minus point planning: population-ticks (%)

| Geography | Material | Personal | Free raw | Costly raw | Free regional | Costly regional | Costly sham |
|---|---|---:|---:|---:|---:|---:|---:|
| fine | independent | -2.09% | -1.11% | -2.03% | -0.95% | -3.49% | -1.77% |
| fine | sharing | -0.48% | -2.30% | -1.21% | -2.34% | -1.09% | -2.12% |
| broad | independent | -0.33% | +0.01% | -0.47% | +0.25% | -1.06% | -0.56% |
| broad | sharing | +0.02% | +0.03% | -0.44% | -0.18% | -0.43% | -0.60% |

Unweighted mean of condition-level percentage changes: fine −1.748%, 0/12 positive condition means and 67/240 positive seed pairs; broad −0.314%, 4/12 positive and 95/240 positive pairs. Across both scales, mean per-run harvest delta −777.36 fine and −192.96 broad. Total harvest across 480 matched runs declined from 21,199,914 to 20,967,036 (−1.10%). The proposed execution policy did not improve the primary endpoint in the majority of conditions; longer local exploitation may impose opportunity costs compared with continuing mobile exploration, but the experiment does not isolate the causal contribution of the boundary, selection changes, duration or depletion threshold.

### Communication effects (unweighted mean group percentage differences)

| Treatment − comparator | V015 persistent | V016 point | V017 area |
|---|---:|---:|---:|
| Free raw − personal | +0.278% | −0.102% | −0.222% |
| Free regional − personal | +0.090% | −0.174% | −0.257% |
| Costly raw − personal | −9.992% | −9.751% | −10.037% |
| Costly regional − personal | −9.741% | −9.969% | −10.692% |
| Costly raw − costly sham | +0.235% | −0.152% | +0.077% |
| Costly regional − costly sham | +0.523% | −0.392% | −0.651% |
| Free regional − free raw | −0.186% | −0.072% | −0.035% |
| Costly regional − costly raw | +0.287% | −0.241% | −0.728% |

Costly raw vs sham has positive mean in all four V017 groups, but the average is only +0.077%; costly regional vs sham negative in all four. The matched area × information interaction vs point for costly raw vs sham averages +44.52 population-ticks, positive in 3/4 group means and 37/80 seed pairs; regional costly vs sham −49.48, 2/4 and 36/80. Free regional vs personal −15.33, 2/4 and 40/80. No consistent amplification of communication from the regional exploitation policy, no survival separation and no claim of a statistical generalisation. The 24 [region contrasts](region_contrasts.csv), 96 [information contrasts](information_contrasts.csv) and 64 [interaction contrasts](region_information_interactions.csv) preserve matched effects and dispersions.

### Actual use of regions

| Count | V017 |
|---|---:|
| All objective starts | 737,159 |
| Regional objective starts | 736,983 |
| Already within selected bin at start | 482,115 |
| Registered regional entries | 732,589 |
| Remote-origin regional starts | 31,704 |
| Remote-origin entries | 30,864 |
| Regional completions | 328,588 |
| Remote-origin completions | 6,716 |
| Regional exploitation actions | 4,135,882 |
| Actual food harvested while exploiting a region | 10,236,354 |
| Exhaustion/depletion aborts (two sub-metabolic harvests) | 324,279 |
| Low-energy aborts | 65,585 |
| Blocked aborts | 3,614 |
| Empty point aborts | 56 |
| Stale or timeout aborts | 0 |
| Death terminations | 7,524 |
| Still active | 7,439 |

Plan accounting balances (terminal combined raw arrivals + regional completions 328,662). Registered entry 99.40% includes 65.42% of starts already inside a target bin; it is not a migration success measure. Remote-origin entry 97.35% also need not imply long-distance travel; remote-origin completion 21.18%. Overall regional completion 44.59% is persistence to the fixed horizon, not evidence of profit. Depletion aborts 43.99% of all objectives. Actual region harvest per entry 13.97, 5.65 exploitation actions per entry, and 4.97 distinct visited cells per terminated regional objective (including non-entry and early termination). Plan-guided movement overrides 22.28% of all decisions versus 13.44% in V016. Harvest during plans increased from 3,384,161 (15.96% of total harvest) to 10,268,664 (48.98%). This is substantial activity within the new policy, not added productivity; whole-run harvest declined. Comparing mean predicted and realised totals does not measure calibrated forecast error because objectives may end early, include initially inside regions, and allow revisits; prior point plans also ended at arrival.

## Interpretation and next step

The empty-centre artefact was removed and region exploitation occurred at scale, but constraint to a bin for up to eight actions was generally inferior to the more mobile point policy. This is useful negative evidence: the value of information and persistence depends on the continued relevance of the objective, costs of spatial restriction, and the productive environment. Region boundaries are arbitrary learning bins, not settlements or true renewal classes. Strong evidence of communication or civilisation take-off is absent. These are pre-agrarian individuals consuming naturally replenished resources, not cooperative productive organisations; benefits of organised resource creation, resource stores and specialisation remain untested here. A later study can isolate flexible exit/re-evaluation from prolonged exploitation, but avoid repeatedly retuning the same model. Next examine truthfulness/reliability versus absent and false information using fixed architectures and equal costs, before introducing genuinely coordinated group objectives and eventually cultivation. Retain all negative and null outcomes.
