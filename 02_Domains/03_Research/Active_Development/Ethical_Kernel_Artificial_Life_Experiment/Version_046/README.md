# V046 — Fine amplitude evaluation and fresh-seed validation
20 December 2026 | Concord Ethical Kernel Artificial-Life Experiment

## Purpose and provenance
Follow-up to [V045](../Version_045/README.md), which introduced Alexander C. Blainey's Amplitude Evaluation methodology. Registered [protocol](PROTOCOL.md) at commit 7883a9b088caa2aba6399bf1dca64e78040fa748 before executing comparative trials. The V045 physical model (version 0.45.0), observation code, four behaviour arms, 400-tick horizon, common reserve architecture, weather, pulses, geography scales, reproduction and costs remain identical. Model and observer hashes exactly match V045; 47 archived input files verified by Git blob hash against V044/V045. No model tuning. Only ordinary stochastic renewal probability is multiplied. Interpret the percent relative to V045 renewal probability, not total resources or carrying capacity; at zero, initial stock and cache pulses remain.

Grid: 100,95,90,85,80,75,70,65,60,55,50,45,40,20,0%. Bridge seeds 1–10 (two scales; 480 archived endpoint runs, 720 new refinement runs). Fresh seeds 201–210 (two scales; 1200 new runs). V045 seeds 101–110 excluded as specified (not a selective exclusion based on observed outcomes). Each set contains 20 matched configurations per arm/level; pooled 40. Two scales share seeds, so they are not 40 independent draws. 1920 new, 480 archived, 2400 response points. 254 automated tests passed; 2400 full founder/pulse/weather signature checks, matching renewal opportunities within runs at a given scale/seed/level; 560 adjacent-grid per-tick renewal nesting checks. All initial/fresh data retained. Source and result files preserve developmental path in a new experiment version; reproduction uses V045 physics, not a revised 0.46 engine.

A independent/personal, B direct local aid/personal, C independent/faithful regional and opportunity communication, D aid/faithful reports. All share other common support; these arms are not measurements of the entire Ethical Kernel. Horizon survival is nonzero population at tick 400, not absolute indefinitely secure viability or identity continuity. Mean lifespan uses all births by tick 300, allowing complete possible observation to age 100.

## Horizon survival counts
Counts (out of 20 per set, out of 40 pooled); columns A/B/C/D.
| Amplitude | Bridge | Fresh | Pooled |
|---:|---|---|---|
|100|20/20/20/20|20/20/19/20|40/40/39/40|
|95|20/20/20/20|19/20/20/20|39/40/40/40|
|90|19/18/20/20|20/20/20/19|39/38/40/39|
|85|20/20/19/20|19/18/20/19|39/38/39/39|
|80|20/19/20/19|20/18/17/20|40/37/37/39|
|75|19/17/20/18|17/18/19/17|36/35/39/35|
|70|16/18/16/18|15/16/16/17|31/34/32/35|
|65|13/18/17/12|13/14/16/15|26/32/33/27|
|60|13/15/15/16|13/13/16/10|26/28/31/26|
|55|12/13/14/12|11/11/10/13|23/24/24/25|
|50|14/8/10/14|8/10/8/9|22/18/18/23|
|45|5/4/11/7|8/5/8/10|13/9/19/17|
|40|7/3/5/7|4/3/3/3|11/6/8/10|
|20|0/1/2/0|0/0/0/0|0/1/2/0|
|0|0/0/0/0|0/0/0/0|0/0/0/0|

V045's broad deterioration generalises; there is overwhelming pressure at 20% and zero across fresh worlds. Fresh C at 100% failed in one world, despite complete survival in the V045 archived baseline. This illustrates why observed 100% survival in a finite seed set does not guarantee stability. At 70%, all three collaborative arms are at least as good as A in both sets (C ties A in bridge), with D +2 survivors in each pool and B +2/+1 (bridge/fresh). At 75/65/60%, C exceeds A in both sets, with differences +1/+2, +4/+3, +2/+3 respectively. At 65% C has pooled 82.5% vs A 65% (7 net, 9 gains/2 losses), where fresh +15 percentage points has seed-cluster 95% descriptive bootstrap interval -15 to +50 points; at 60% fresh C +15 points, -15 to +45 points. These are promising repeat-direction observations, not statistically conclusive superiority. Fresh B has greater survival than A at 65% but lower population-ticks; fresh C exceeds A in occupancy and lifespan at 65 and 60. At 45% C and D have higher occupancy and lifespan than A in both sets, but C's gain in survival is not replicated in fresh (tie). See outcomes and paired contrasts for all cases, including negative results.

Combined mode is not automatically strongest. D vs A at 60%: bridge +3 (16 vs 13), fresh -3 (10 vs 13), yielding precisely zero pooled difference; at 65% bridge D below A, fresh D above A. The effects of mechanisms and interactions are conditional. The D−B−C+A contrast at 65 is -0.5 bridge and -0.1 fresh on horizon survival; nonadditivity here is descriptive, not causal mediation. At 55% mean D occupancy and lifespan exceed A in both sets and D has equal/greater survival, worthy of later decomposition. No mechanism is established universally best.

## Planning thresholds
Lowest sampled amplitude at which the survival criterion holds at that level AND all higher sampled levels, rather than an isolated local peak.

| Criterion | Arm | Bridge | Fresh | Pooled | Both sets (max) |
|---|---|---:|---:|---:|---:|
|90%|A|75|80|75|80|
|90%|B|80|75|80|80|
|90%|C|75|85|75|85|
|90%|D|70|80|80|80|
|50%|A|50|55|50|55|
|50%|B|55|50|55|55|
|50%|C|45|55|55|55|
|50%|D|50|55|50|55|

Both-set max is an exploratory conservative comparison of the preregistered per-set tail criteria, not a statistical confidence limit or guaranteed minimum. The higher tested levels matter: pooled C at 75% 97.5% appears excellent, yet in the fresh set it has 85% at the higher 80% level, preventing a fresh 90% tested-tail threshold below 85%. Thus the 90%-tail minimum for any strategy across both sets is 80% or 85%, versus 55% at the 50% criterion. Every arm in both sets meets at least 90% horizon survival across the 85–100% samples; every arm in both sets meets at least 50% across 55–100%. This is the empirical cohort profile for this model, not a recommendation to run real systems near the edge. No universal collapse point; future interventions should consider buffer, depletion and reliability target. High-pressure 45–65% region and moderate 70–80% region are suitable for discrimination; 20% fresh extinction and near-ceiling 95–100% are poor for measuring small survival improvements.

First failure and threshold crossings in transition_brackets.csv retain exact sampled brackets (first failure at 100 in fresh C has no higher bracket observed). There were 54/80 reentrant bridge curves and 60/80 fresh curves (114/160 total); 22 aggregate upward adjacent transitions across bridge, fresh, pooled curves (5 pooled). Same exogenous renewal opportunity nesting; lower amplitude can produce survival after higher-amplitude failure. More grid samples increase chance to detect this, so do not infer an increased underlying phenomenon versus V045's coarse grid. Possible mechanisms include population load and release from competition, different decisions and stochastic path divergence; no mediation isolated. Planning with single first crossings, binary search or linear interpolation is inadequate. Use ranges, risk tolerance and measured response profiles; plan reserves before crossing adverse regions. The measured dial is renewal probability, and multiplying it does not generate a directly proportional realised harvest or safe population size.

## Next stage: mechanism amplitude
Choose pressure conditions before measuring outcomes, e.g. 75%, 65%, 55% as three discriminating regions and 100% reference; vary a single mechanism's allowed dose while retaining costs, capacity, eligibility and environmental amplitude. Direct aid amount 1–4 plus off, with faithful communication as a separately controlled factor, enables separating cost and dose effects. Reporting cadence or communication range is a separate mechanism dial. Include same-seed pairs and fresh confirmation; measure realised aid/messages and cost as well as survival, lifespan, population, distribution and resource throughput. V046 shows neither full strength nor combined mechanisms necessarily dominate. Also future: compare calendar/advanced planning ablations and examine structural information, reserve management and population feedback. Do not infer ethical value, rights, or actual civilisational performance from idealised ecological simulations.

## Reproduction
In this directory run `python compare.py --scale fine --amplitude 65 --out comparison_fine_065 --prior ../Version_044` for a batch (repeat both scales and all grid levels). Then `python analyse.py --prior ../Version_045 --baseline ../Version_044` and `python -m unittest discover -q`. Local experimental workspace names are V044/V045, the default analysis paths, while repo directories are Version_044/Version_045. All 30 new batch manifests, summaries, population/renewal trajectories, sampled histories, windows, founders, life, opportunity and facility records are archived here. Bridge endpoints in V044/V045 are linked by data_origins.csv, not duplicated; transient raw checkpoints remain local and can be deterministically regenerated. Aggregates, separate scale and seed-set strata, paired contrasts, factorial interactions, adjacent comparisons, individual curves, brackets, tested tails, fresh seed-cluster bootstrap (2000 deterministic resamples) and nesting/signature checks recorded. Bootstrap intervals are descriptive, not multiplicity-adjusted significance tests, and 0%/100% degenerate bootstrap intervals do not imply certainty. No tuning or optional stopping. No browser replay changes or visual testing needed for this pure numerical follow-up.
