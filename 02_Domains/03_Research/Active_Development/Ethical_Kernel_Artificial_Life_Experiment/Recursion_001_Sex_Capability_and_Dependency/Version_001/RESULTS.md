# Recursion 001 / Experiment 001 — Results (27 December 2026)

Research direction: A. C. Blainey. Parallel developmental branch after V100: original V001–V100 preserved. Protocol fixed before the run in commit 2458eb75950e88e401ece6e1645c32be42662cc2 (24 December 2026). Original V001 source blob c726a6978f7cf92ae18476bf12259891d2e26b3f. Original replay: nine tests passed; all 30 saved historical summaries reproduced exactly (30/30 extant at cycle 500, mean terminal population 51.37). Recursion uses original ecological and movement parameters but separate matched RNG streams and a new scheduler. New homogeneous control: 48/48 extant, mean 50.04 at original regrowth .16. 17 designs x 2 ecologies x 48 matched seeds = 1,632 trajectories, 500 ticks each. Discovery 8201–8232 (32); holdout 8233–8248 (16). No ethics fitness bonuses, institutions or resource sharing.

## Results: all 48 seeds per arm

Survival is percentage of worlds with any living organism at horizon; both sexes is merely a necessary condition for further pair reproduction, not evidence of sustained viability. Terminal populations include extinct worlds. Mean rates are per-world rates. The synthetic capacity is per harvesting action; it is not a human physical capability calibration.

| Arm | .16 extant % | .16 both sexes % | .16 population | .24 extant % | .24 both sexes % | .24 population |
|---|---:|---:|---:|---:|---:|---:|
| solo_fixed | 100.00 | 100.00 | 50.04 | 100.00 | 100.00 | 90.31 |
| solo_var | 100.00 | 100.00 | 46.75 | 100.00 | 100.00 | 86.88 |
| solo_d05 | 100.00 | 100.00 | 46.02 | 100.00 | 100.00 | 88.15 |
| solo_d1 | 100.00 | 100.00 | 45.42 | 100.00 | 100.00 | 85.23 |
| pair_r1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| pair_r3 | 0.00 | 0.00 | 0.00 | 22.92 | 18.75 | 1.46 |
| pair_r6 | 16.67 | 8.33 | 0.88 | 100.00 | 100.00 | 56.46 |
| pair_r12 | 89.58 | 87.50 | 24.35 | 100.00 | 100.00 | 69.96 |
| pair_r68 | 83.33 | 83.33 | 28.31 | 100.00 | 100.00 | 74.38 |
| pair_var_r12 | 77.08 | 68.75 | 12.75 | 100.00 | 100.00 | 66.81 |
| pair_var_r68 | 85.42 | 77.08 | 21.10 | 100.00 | 100.00 | 68.04 |
| pair_d05_r12 | 56.25 | 52.08 | 6.83 | 95.83 | 95.83 | 52.69 |
| pair_d1_r12 | 14.58 | 6.25 | 1.17 | 89.58 | 87.50 | 29.17 |
| pair_d05_r68 | 60.42 | 54.17 | 10.67 | 97.92 | 97.92 | 51.92 |
| pair_d1_r68 | 20.83 | 16.67 | 1.98 | 87.50 | 83.33 | 25.90 |
| pair_skew_r68 | 79.17 | 75.00 | 16.90 | 100.00 | 100.00 | 59.29 |
| pair_d1_skew_r68 | 14.58 | 10.42 | 0.94 | 62.50 | 54.17 | 9.40 |

## Observations and interpretation

1. **Reproductive encounter bottleneck.** At .16, fixed-capability pair arms surviving at radius 1,3,6,12,68: 0,0,8,43,40 of 48 (both reproductive classes: 0,0,4,42,40). At .24: 0,11,48,48,48 (both classes: 0,9,48,48,48). Radius denotes abstract encounter availability (not actual travel or distance expenditure). The 12-to-map-wide contrast in .16 is uncertain: discovery paired survival difference R12 minus R68 +3.1 pp (unadjusted bootstrap 95% interval -12.5 to +18.75); holdout +12.5 (0 to +31.25). More connectivity increased mean births from 235.60 to 282.38 at .16, but did not reliably improve persistence; cannot establish an optimum.

2. **Capability asymmetry interacts with reproductive complementarity.** Solo uncorrelated variable vs delta1 at .16: all 48 worlds persist in each; end population 46.75 vs 45.42. Map-wide pair variation without sex linkage vs delta0.5 and delta1: population 21.10,10.67,1.98; survival 41/48,29/48,10/48; both classes 37/48,26/48,8/48. At .24 same contrasts: population 68.04,51.92,25.90; survival 48/48,47/48,42/48; both classes 48/48,47/48,40/48. Paired mean population change delta1 vs uncorrelated variation .16: discovery -20.19 [-24.69,-15.50], holdout -17.00 [-26.19,-7.18]; .24 discovery -42.81 [-49.28,-36.31], holdout -40.81 [-52.94,-27.19]. Survival contrasts .16 discovery -75 pp [-90.62,-59.38], holdout -43.75 pp [-75,-12.5]. All intervals are exploratory unadjusted paired seed bootstrap, not human population inference. Common expected initial mean capacity 4, with hypothetical class means 3/5 at delta1; distribution overlap exists. Association with sex also increases overall variance, so a matched-total-variance uncorrelated control should be added to isolate correlation from additional variance. Initial global capacity is not held exactly constant per seed and selection changes realized population mean over time.

3. **Individual versus collective success.** In .16 solo delta1, F and M starvation rates are 19.25 and 13.73 per 1,000 scheduled actions, respectively (world means); mean founder survival to cycle 50: 34.93% and 52.29%. Pair delta1 map-wide yields 18.74 and 6.07; founder survival 33.33% and 61.81%. F class disproportionately limited under the assumed harvest cap and rigid threshold even while the M class has lower starvation rates in a sparse population. At .16 mean births fall from 239.94 (map-wide, uncorrelated variable) to 71.56 (delta1), mean blocked-mate proposals increase from 126.54 to 208.58 despite fewer proposals. At .24 means 588.33 vs 234.42 births and 182.40 vs 572.19 blocked-mate proposals. These are compatible with a reproductive complementarity bottleneck: resources or capability concentrated in one complementary role cannot substitute automatically for another role's eligibility. We have not tested resource transfer as a remedy yet. Mean rate denominators differ with population and lifespan, so a lower individual action-based starvation rate need not mean better long-term persistence. F/M labels are reproductive classes rather than social gender; there are no discriminating behaviours, permissions, role rules or institutions. Even fixed-capability paired cases have some F/M outcome asymmetry from the stipulated birth placement in F's neighbourhood and integer rounding of equal cost contributions; cannot attribute every group difference to harvesting ability.

4. **Unequal contribution.** With delta1 and map-wide encounter, raising F contribution from approximately half to 75% reduces .16 survival 10/48 to 7/48 and end population 1.98 to .94. Discovery and holdout effects disagree on survival (+6.25 pp and -31.25 pp), so do not claim robustness there. At .24, survival decreases 42/48 to 30/48; end population 25.90 to 9.40; paired population reductions discovery -14.12 [-21,-7.09], holdout -21.25 [-31,-12.56]. Birth requires each parent to meet threshold independently regardless of contribution fraction. This is only a toy material cost, not gestation or real sex differences.

## Concord implications and next experimental phase

- Capability, need, consent, productive contribution, reproductive role, autonomy and authority must not be collapsed to one variable. Lower productive capacity is not reduced rights or competence.
- In complementary systems, aggregate abundance alone does not ensure all required roles have adequate resources. Test critical-role reserve coverage, transfers, shared risk, and how much of the apparent effect comes from eligibility thresholds.
- Stage 002: isolate childhood dependency from age restrictions (same-capability maturity-only control, age-dependent capability, material transfers, caregiver available time and combined constraints). Keep birth energy, metabolism and ecology explicit; dial dependency duration and growth shape; replicate matched seeds. Distinguish independent child survival, early parental care, two-parent care, and later voluntary communal care, with no involuntary assignment or assumption that material dependence confers general authority. Test caregiver survival, orphan survival, survival to maturity, reproductive replacement, overall group persistence and household/individual outcomes. Later revisit sharing, reserves, truthful communication, mutual aid, specialised tasks, non-discrimination and cooperative planning across V001–V100. Add matched-variance controls, swapped birth placement and exact equal-cost rounding as sensitivities.
- Findings are conditional computational evidence about model mechanisms, not empirical validation of actual human sex differences, ethics or civilisational outcomes. No actual child dependency, gestation, maturity gating, gendered occupations, allocation of work, physical conflict or cooperative ethics is introduced yet. Newborns become productive after one tick as in original V001. No real-world extrapolation of the numerical effect sizes. Pair vs solo includes consent, location and eligibility as well as contribution rules.

## Reproduction and provenance

Python 3 with NumPy; run `python replay_original.py`, `python run_r001.py`, `python analyse_r001.py`, `python validate_r001.py`. Results preserve all 501 aggregate ticks per trajectory, individual life records with genealogy, complete per-seed metrics and discovery/holdout paired contrasts. Full spatial frames are not separately retained; deterministic source and seeds reconstruct the trajectories. Independent validator confirmed both environments' full tick-by-tick conservation and genealogy/population reconstruction and 68 exact sampled new replays (2 per design per ecology), in addition to within-run invariants. Raw data encoded losslessly by lossless_archive.py to reduce transfer size; decode after rejoining parts as described in ARCHIVE.md. Validated equality of array values and uncompressed life files, although compression container bytes may differ. No changes to original model or preregistered treatments.
