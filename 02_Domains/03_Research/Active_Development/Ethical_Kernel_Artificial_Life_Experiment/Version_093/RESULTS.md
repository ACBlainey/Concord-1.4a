# V093 — Peaceful distance, independent fallback and reciprocal access: results
23 December 2026. Phase III, parent V092 08a5ca29c9d10afabaa7006d8b292f7c8fd76ea1. Preregistered protocol commit d02f61f00b1106a66f93954ed835fd0af9394e3a. Geographic branch: outcome levels are not comparable to V092's repeated pair-project model. No conflict or violence introduced yet; voluntary access, local priority, private holdings and independent alternatives are isolated.

## Execution and main outcomes
4 risk contexts × 4 independent-capacity settings × 4 reciprocal-visitor-quota settings × 2 visit costs × 72 matched seeds (48 discovery, 24 holdout): 9,216 population trajectories, 442,368 rounds, 28,311,552 potential founder-rounds. Each begins with 64 founders distributed equally among four home regions (fixed home identity, visits only). 12 local project slots per region. Costs include infrastructure from initial personal stock (5 per independent place, e.g. 80 total for four places per region) and resource expenditure per actual visit. No grant to ethical participants and no artificial performance bonus: different physical access rules and conditional production risks. Aggregate wealth is final private liquid holdings, not a communal treasury or valuation of well-being. All values below are means of 72 seeds unless otherwise noted.

### Primary environment: partially correlated regional risk, visit cost 1
| Protected local places S | Visitor quota Q | Survival % | Poorest initial quartile survival % | Final holdings | Local project activities | Visits | Independent protected activities |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 98.16 | 96.35 | 4274.75 | 1667.31 | 0 | 0 |
| 4 | 0 | 99.91 | 99.74 | 5115.17 | 1671.01 | 0 | 767.01 |
| 0 | 4 | 98.11 | 96.18 | 4295.08 | 1666.86 | 32.71 | 0 |
| 4 | 4 | 99.91 | 99.83 | 5124.85 | 1670.94 | 17.88 | 765.64 |
| 8 | 8 | 99.93 | 99.74 | 5357.61 | 1671.12 | 16.69 | 1028.18 |

Baseline survival is near the ceiling: low but visible mortality differences, not an environment of extremely high persistent deprivation. Reciprocal access alone adds only 20.33 holdings and slightly lower mean survival (-0.05 pp, not a demonstrated increase or decrease); higher expected production can still carry costly failure. Independent capacity adds 840.42 holdings net of capital expense and +1.75 pp survival. Combined gives +850.10 holdings and +1.75 pp survival. This is *not* evidence of universal super-additive synergy: combined result yields less wealth than the sum of the separate benefits, since safe independent options substitute for some visits. Both safe and visitor choices can be enabled simultaneously; actual activities compete for the one action per person-round. No cost of establishing the access agreement is charged apart from travel, so the small material benefits of access should not be overstated.

| Contrast | Discovery survival delta pp [95% interval] | Holdout survival delta pp [95% interval] | Discovery wealth delta [95% interval] | Holdout wealth delta [95% interval] |
|---|---:|---:|---:|---:|
| Visits vs baseline | -0.03 [-0.13,0.07] | -0.07 [-0.20,0.00] | 20.56 [16.77,24.31] | 19.88 [10.83,30.00] |
| Combined vs baseline | 1.69 [1.24,2.25] | 1.89 [1.11,2.67] | 851.85 [843.12,860.52] | 846.58 [825.95,868.50] |
| Combined vs safe only | 0 [0,0] | 0 [0,0] | 9.50 [6.48,12.60] | 10.04 [4.38,16.04] |
| Interaction combined-safe-visit+baseline | 0.03 [-0.07,0.16] | 0.07 [0,0.20] | -11.06 [-15.38,-6.79] | -9.83 [-17.62,-1.83] |

Paired 2,000-resample bootstrap intervals per split conditional on model and seed design; not human empirical confidence and not multiplicity adjusted. Combined poorest-quartile survival benefit vs baseline +3.26 pp [1.95,4.56] discovery and +3.91 pp [2.08,5.99] holdout. All 4,408 intervals preserved. Under S=4,Q=4, actual travel expense 17.88 units, initial capital 80; gross resource output and net production are separated in summary files.

## Amplitude: independent fallback and correlated failures
Partially correlated regional risk, no visitor access (Q=0), C=1. Shared fallback uses exactly the same partial regional hazard tape but protected facilities inherit project failure probability instead of independent .10 risk.

| S per region | Independent-risk holdings | Independent-risk survival % | Independent capacity utilization % | Shared-risk holdings | Shared-risk survival % | Shared capacity utilization % |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 4274.75 | 98.16 | — | 4274.75 | 98.16 | — |
| 2 | 4695.72 | 99.78 | 100.00 | 4522.72 | 99.41 | 76.56 |
| 4 | 5115.17 | 99.91 | 99.87 | 4764.82 | 99.46 | 76.09 |
| 8 | 5350.94 | 99.96 | 67.06 | 4705.58 | 99.20 | 43.16 |

Independent capacity benefits saturate: S=2 provides much of the survival improvement, S=4 near full utilization and S=8 lower utilization but more holdings. Shared-failure capacity shows a non-monotonic wealth curve and survival reversal between S=4 and S=8; charging extra capital for capacity that becomes unattractive precisely in severe shocks means more backup is not necessarily better. At S=4 the independent-risk facility supplies 180 severe-home person-rounds per trajectory vs zero shared-risk facility activities (shared risk makes expected returns fall below private alternative in severe blocks). This is not an empirical cost optimum: the facility's output, independent-failure assumption, cost and choice thresholds are explicit model inputs. Explore independent-facility reliability and capital costs before treating specific amplitudes as design thresholds.

## Geographic correlation and interoperability
S=0,Q=4,C=1:

| Regional shock synchrony | Visits | Severe-home visits | Visitor-quota utilization % | Wealth with access | Wealth without access |
|---|---:|---:|---:|---:|---:|
| Asynchronous | 60.31 | 35.10 | 7.85 | 4246.15 | 4214.01 |
| Partial | 32.71 | 17.32 | 4.26 | 4295.08 | 4274.75 |
| Synchronous | 4.58 | 0 | 0.60 | 4176.36 | 4170.01 |

In synchronous severe blocks, no neighbor has a suitable project, so there are zero severe-home visits; small remaining visits in nonsevere blocks can fill unused capacity. All three contexts preserve the regional marginal shock distribution. Realized correlation varies by finite matched seed blocks. Under partial risk, cost 2 instead of cost 1 reduces visits from 32.71 to 3.06 and severe-home visits from 17.32 to .49 (S=0,Q=4), wealth gain over isolated baseline from 20.33 to 3.15. Visits to moderate-risk regions cease to be attractive at cost 2, and some visits fail with cost paid. Q=2/4/8 is not a large lever in these settings; under partial C=1 and S=0, wealth 4274.75/4291.86/4295.08/4296.49 at Q=0/2/4/8. Independent fallback and geographic access have distinct but partially substitutable failure domains.

### Post-hoc opportunity funnel (diagnostic, not preregistered contrast)
Visitor-only S=0,Q=4,C=1; mean severe-home person-round counts, not unique individuals. Within living founders at severe home: willing, not independent-only, stock>C; then at least one neighboring acceptable and positive expected net above private; then at least one such neighbor has unoccupied resident-first capacity before visitor allocation; finally actual visits. Repeated opportunity counts overlap competing candidates and are not guaranteed admissions.

| Environment | Living severe-home | Willing + affordable | Suitable neighbor | Vacancy after residents | Actual visit |
|---|---:|---:|---:|---:|---:|
| Async | 734.17 | 499.85 | 458.75 | 103.07 | 35.10 |
| Partial | 714.32 | 486.82 | 230.00 | 48.36 | 17.32 |
| Sync | 761.76 | 519.22 | 0 | 0 | 0 |

The distinction between opportunity availability and realized access is crucial: mutual recognition, permission and willingness cannot create spare productive slots. Several candidates can compete for the same open slot. The local-priority allocation rule deliberately does not displace residents. The quota dial therefore saturates quickly. Inferred mechanism: design target should account for spare/contingent capacities and correlation of shortages, not merely add interoperability permissions. This is a diagnostic derived from validated trajectories, not a new experiment, and does not resolve the ideal level of regional reserve.

## Concord implications to test
- Safe separation plus selective interoperation is compatible with preserving affiliation and private ownership. Explicitly separate permission to access from capacity to deliver.
- A shared failure domain can defeat apparently abundant redundancy; independent capability can matter more than reserve count. The Legacy Ladder, stewardship, inter-colony aid, communications and geographic distribution can reuse this distinction; no operational change inferred solely from these model outputs.
- Interoperability is contingent: access breadth, distance/coordination expenditure, independent or synchronized shocks, and spare receiving capacity jointly determine value. This links previous information-value, timeliness and amplitude studies to resource capability.
- Optional fallback and cross-group access act as partly substitutable layers in this test; no forced movement or abandonment of affiliation. Respect for autonomy remains independent of wealth outcome.
- Reserve architecture may require explicit capacity earmarked for mutual aid and/or rapid temporary expansion, not just access to unused capacity. Model next V094 should isolate standby cost, activation delay, independent capacity and cross-region access under more severe/longer shocks, using paid capacity and resident-protection controls. No tactical conflict model. This is a necessary bridge before studying direct intergroup disputes or abstract harm and non-aggression, and should remain part of the established ethics coverage review.

## Integrity and limitations
Raw action and stock ledgers in eight NPZ files; deterministic seed tapes generated by model093.py. Action codes 0=inactive/deceased, 1=private, 2=protected independent, 3=local project, 4..7=visitor destination0..3. Shape (round,capacity/quota cell,seed,founder), stock array includes initial post-capital state. Run model093.py, validate093.py, analyse093.py, diagnostic093.py in this folder. Seeds and time curves archived compressed; exact checksums and file hashes recorded. Full resource and participation checks for 9,216 trajectories passed; exact independent, scalar round-by-round action and stock replay for 256 trajectories (first seed of each split per cell). Complete validation enforces capacity, resident-first rank winners, risk and willingness, affordability, mortality, production and cost conservation; scalar comparison checks second-stage choice and quota allocation. Analytical seed resource-total identity also checked. All 128 cells preserved; 4,408 paired bootstrap intervals. Diagnostic is explicitly post-hoc.

No physical conflict or coercion, real emergencies, migration, transfer of food, territorial or property disputes, actual psychological choice, monitoring costs, continuity between generations, or strategic capacity management. Infrastructure constructed at time zero with prepaid cost and independent option always outside membership. Risk state known perfectly and announced; actual outcome not known until activity completed. Four-round block risk and choices stylized; stochastic model outputs are not external empirical validation. Mortality near ceiling under baseline is a limitation for detecting differential risk, and this result must not be read as proving that reciprocal access is insignificant under harsher conditions. Costs of agreement, communications, and implementing independent failure domains are not estimated. Output advantages do not establish ethical validity.
