# Version 015 — Persistence of objective and the value of shared information
Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026 · 0.15.0

Continues [Version 014](../Version_014/README.md). The author identified that a first step towards distant resources without follow-through could be unproductive or detrimental, and that information and planning may yield compounding benefits. He further distinguished cooperative individuals from genuinely organised groups, with cultivation, specialisation and economies of scale as later developmental steps. This version deliberately isolates the initial planning capability and does not introduce joint objectives, reserves, farming, specialisation or exchange.

See [PROTOCOL.md](PROTOCOL.md) for pre-execution parameters. A planner may retain a chosen objective two or more cells away, starting only with sufficient remaining body energy. It uses the original V014 selection and first movement; afterwards it continues towards the same target, unless energy is low, the original information expires, the eight-tick limit is reached, locally observed destination food is zero, or no legal shortening step exists. The original decision rule is then restored. Arrival ends the objective after normal feeding. Normal feeding, reproduction, direct sharing, communication and learning continue en route. An objective retains original source and observation time, cannot reserve cells and cannot be inherited. No hidden fertility information, no new randomness, no special resource grant, no new movement speed. This is bounded commitment rather than anticipatory route optimization or a learned planning algorithm. Planning may create opportunity costs; the chosen conservative constraints are not fitted to outcomes.

480 new simulations of fixed scarce environments, fine and broad patches, range 12, independent or direct-sharing material behaviour, six information treatments and twenty seeds, 500 ticks; matched to the corresponding 480 archived V014 reactive controls. The 24 additional disabled-planning regression runs are the first seed of each combination. All pre-movement observations, energy and resource rules remain unchanged. Plan starts must equal arrivals, aborts, death terminations and active plans. Counts of remote-origin plans/steps/arrivals are descriptive attributions to the original report, not proof the remote message caused a beneficial decision. The original remote-choice telemetry now includes persistent remote-origin choices; its own-only comparison does not reproduce an alternate persistent-plan trajectory. The separate override metric compares the plan move with the actual reactive choice in the same situation and random draw, regardless of origin. Plan harvest includes food found along the route and at arrival, not a counterfactual increment; whole-run matched effects are required.

## Reproduction

Python standard library only. `python -m unittest test_model -q` runs 91 tests. Reproduce a group using `python compare.py --baseline-root ../Version_014 --landscape fixed --regime scarce --scale broad --reach 12 --strategy sharing --out rerun`. All simulations verify occupancy, accounting, resource and plan invariants per tick, and compare starting founder signatures to archived V014. The first-seed disabled-planner full population history and common sampled metrics are compared for all six treatments per group. `python analyse.py --baseline-root ../Version_014` builds matched planning, information and planning × information contrasts from the new and archived summaries. Each batch preserves aggregate, per-run summary, sampled and full population histories, founder outcomes, paired deltas and manifest with archived source hashes. Gzip compressed files can be extracted for analysis. Offline replay example: broad, range 12, scarce, sharing, regional costly, planning, seed 1, 300 ticks. Decompress `example_replay/replay.html.gz` or regenerate using `python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out rerun_replay --verify`. Mocked DOM/canvas replay controls passed; actual browser rendering not verified.

## Results

All 480 planning populations and all 480 archived reactive comparison populations survived the 500-tick horizon. All 24 disabled-planning regression simulations matched V014 full population trajectories and common sampled metrics. All founder signatures matched. No differential extinction; interpret cumulative population presence separately from longevity or welfare.

### Planning versus reactive behaviour: paired population-tick percentage effects

| Geography | Material | Personal | Free raw | Costly raw | Free regional | Costly regional | Costly sham |
|---|---|---:|---:|---:|---:|---:|---:|
| fine | independent | +1.20% | -0.75% | +0.72% | -0.11% | +0.34% | -1.25% |
| fine | sharing | -0.87% | +0.57% | -0.71% | -1.51% | +0.72% | +0.02% |
| broad | independent | -0.49% | -0.03% | +0.35% | -0.48% | +0.06% | -0.09% |
| broad | sharing | -0.34% | +0.17% | +0.44% | -0.14% | -0.44% | -0.01% |

Unweighted averages of four condition effects: personal −0.125% (one positive group, 38/80 positive pairs); raw free −0.012% (two, 44/80); raw costly +0.202% (three, 46/80); regional free −0.561% (zero, 32/80); regional costly +0.169% (three, 39/80); sham costly −0.332% (one, 36/80). This is no consistent overall planning advantage. Paired variability is retained in [planning_contrasts.csv](planning_contrasts.csv).

### Information value and interaction with planning

| Treatment − comparator | Reactive mean group % | Planning mean group % | Positive interaction group means (out of 4) | Positive interaction seed pairs (out of 80) |
|---|---:|---:|---:|---:|
| Raw free − personal | +0.166 | +0.278 | 3 | 43 |
| Regional free − personal | +0.528 | +0.090 | 2 | 40 |
| Raw costly − personal | −10.292 | −9.992 | 3 | 47 |
| Regional costly − personal | −10.005 | −9.741 | 2 | 45 |
| Raw costly − sham costly | −0.293 | +0.235 | 3 | 48 |
| Regional costly − sham costly | +0.018 | +0.523 | 3 | 40 |
| Regional free − raw free | +0.367 | −0.186 | 1 | 34 |
| Regional costly − raw costly | +0.319 | +0.287 | 1 | 40 |

The group mean percent changes are descriptive; the interaction columns count the signs of within-seed difference-in-differences in absolute population-ticks (not the difference of those mean percentages). Paid truthful modes beat paid sham in three of four planning groups each, versus one raw and two regional reactive groups. The mean absolute planning × information effects vs sham are +104.79 raw and +92.50 regional population-ticks, yet the regional interaction is positive in only 40/80 seed pairs. These small and variable effects do not prove synergistic advantage. Both paid treatments still underperform personal by about ten percent, in every group and every paired seed; free regional reporting lost much of its reactive advantage. See [information_contrasts.csv](information_contrasts.csv) and [planning_information_interactions.csv](planning_information_interactions.csv) for every contrast and dispersion. No multiple comparison correction or significance claim.

### Plan use
| Event | Count across 480 planner simulations |
|---|---:|
| Starts | 62,085 |
| Arrivals | 39,331 |
| Aborts: empty observed destination | 13,757 |
| Aborts: blocked progress | 7,512 |
| Aborts: low energy | 1,292 |
| Aborts: expired snapshot | 0 |
| Aborts: time limit | 0 |
| Death terminations | 86 |
| Still active at horizon | 107 |

Plan accounting balances exactly. Arrival fraction 63.35% overall; 6,708 remote-origin starts and 2,671 remote-origin arrivals (39.82%). These are not directly comparable causal treatment effects: remote targets tend to be more difficult to reach, and selection differs. 107,034 plan-guided steps of 9,695,766 decisions (1.10%); 11,208 moves overrode the reactive step (0.116%), including 2,878 remote-origin overrides. The mechanism was actually exercised but had little leverage. No expired or timeout abandonments in this regime, consistent with most plans being short or ending for other reasons; not evidence expiry is universally irrelevant. Harvest during plan steps totalled 238,214, of which 135,246 at arrival; these are not gains relative to reactive because the control also forages. Mean starts varied from 97.7 to 160.9 per run across treatment groups. The arrival metric for reactive targets is not available; no claim that planning increased arrival rates relative to V014.

### Interpretation and onward development

A persistent objective is not inherently useful. This version selects the objective using the same distance-penalized one-step comparison as V014, and changes only a tiny fraction of moves. The conservative energy threshold and short-lived or contested food stocks may limit payoffs. In particular, there is no evidence here of a civilisation-scale take-off, of a general planning benefit, or of evolutionary selection for the rules (populations are separated treatments, not an evolutionary competition). Some positive interactions are worth examining, but not sufficient to validate the hypothesis.

Distinguish **retaining an objective** from **evaluating a multi-step future outcome**. A subsequent controlled planning study can select destinations using bounded forward-looking estimates of net harvest and feasibility, from the same locally available evidence, retaining V015 objective persistence as a control. Alternatively test truthful vs false information independently of cost and planning; sham is absence of semantic information, not deception. Then test coordinated group activity, collective reserves, cultivation, specialisation and economies of scale in separate stages, as proposed by the author. Group cooperation may unlock interactions not accessible to solitary planners. No favourable outcomes are assumed and none of this version's thresholds were retuned after seeing results.
