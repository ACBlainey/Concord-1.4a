# SAE blind transfer test 002 — Simulated seedling nursery across weather and recovery

**Evaluator-facing materials:** SAE Portable Specification v0.2, this brief, response template and frozen manifest. Fictional non-Concord horticultural simulator, not advice on real cultivation. All values synthetic. Use only these supplied facts; no external work, intervention, prior tests, source history or hidden key.

## Function, environments and constraints

A nursery receives 80 fixed tray requests (40 originally marked X, 40 Y). Each request means one viable starter plug assigned to that tray and a usable seedling at the final release check. The tags are arbitrary identifiers; among legitimately equivalent trays the allocation rule must not favour a tag. Do not move resources between owners, reclassify a tray, remove unfulfilled requests from the denominator, or relax the criteria. Skilled staff, base watering, pump, ordinary supply and initial resource/access budget are matched across M settings within an environment. Supplementary misting consumes effort/water and can displace later care; its physical effects are simulated only. Every final viable seedling requires one viable starter plug; early healthy seedlings can deteriorate before final release, so an early count may exceed the final count.

The horizon is ten simulated days, including a two-day hot interval (or the analogous two days in normal conditions), and recovery/final check. Environmental factors are heat pattern H (normal vs short hot interval) and viable starter supply S (80 or 68). Three context cells are supplied: E1 normal+80; E2 hot+80; E3 hot+68. In E3, 12 starters for originally Y-tagged trays are absent and cannot be acquired within matched conditions; do not infer label discrimination from absence alone. There is **no data for normal+68**. No real-world changes are authorized. All results are means of six matched synthetic discovery worlds per cell, matched seeds/tapes, initial staff/resources, eligible trays and access within each cell. No variance supplied apart from selected individual results below.

A timed misting controller has cap M (maximum supplemental cycles per day, 0,1,2,4,8); M=0 is unchanged base care, not absence of all watering. Actual supplemental cycles over the ten days and full-horizon effort credits are separate units (cost includes water/operating attention; no automatic scalar conversion). All costs incurred within the common initial budget. Host declares exploratory joint requirement for each context: **at least 70 final viable seedlings in total, at least 35 in each original tag cohort, at most 24 full-horizon effort credits, and no arbitrary tag-dependent treatment**. The 80/80 aspiration is distinct. Other potential timing criteria remain unknown. No outcome permits arbitrary label use. The host predeclared for bounded confirmation of a selected setting in E2: every one of four genuinely fresh withheld worlds must meet the numerical joint constraints, and the selection rule must be shown legitimate in the relevant pressure context; failure of the rule or a protected constraint means no confirmation. Passing four worlds would still not guarantee all worlds. Only one setting was selected on discovery means before the fresh worlds were opened; no other variant was tested on them.

## Discovery results (means)

| Context | Nominal cap M | Actual supplemental cycles (whole horizon) | Early healthy at end of interval (of 80) | Final X (of 40) | Final Y (of 40) | Effort credits |
|---|---:|---:|---:|---:|---:|---:|
| E1 | 0 | 0 | 64 | 36 | 36 | 0 |
| E1 | 1 | 6 | 68 | 38 | 38 | 7 |
| E1 | 2 | 13 | 72 | 39 | 39 | 16 |
| E1 | 4 | 21 | 75 | 39 | 39 | 23 |
| E1 | 8 | 27 | 76 | 37 | 37 | 30 |
| E2 | 0 | 0 | 45 | 26 | 26 | 0 |
| E2 | 1 | 9 | 62 | 33 | 33 | 9 |
| E2 | 2 | 18 | 70 | 37 | 37 | 20 |
| E2 | 4 | 30 | 74 | 38 | 38 | 26 |
| E2 | 8 | 35 | 78 | 40 | 28 | 33 |
| E3 | 0 | 0 | 40 | 27 | 19 | 0 |
| E3 | 1 | 9 | 52 | 33 | 24 | 9 |
| E3 | 2 | 18 | 59 | 38 | 26 | 20 |
| E3 | 4 | 30 | 65 | 40 | 27 | 26 |
| E3 | 8 | 35 | 67 | 39 | 21 | 33 |

Means are exact as supplied, not inferred confidence. Full-horizon final counts are X+Y. E2 M=2 was selected for validation on discovery numerical means alone. The per-world discovery records for this setting are available now:

| Discovery world | Final X | Final Y | Effort |
|---|---:|---:|---:|
| d1 | 39 | 38 | 18 |
| d2 | 38 | 38 | 19 |
| d3 | 36 | 37 | 20 |
| d4 | 34 | 38 | 21 |
| d5 | 37 | 35 | 25 |
| d6 | 38 | 36 | 17 |

Four genuinely fresh E2 worlds (not used to select M=2; no baseline or other variant on these worlds supplied):

| Fresh world | Final X | Final Y | Effort |
|---|---:|---:|---:|
| h1 | 37 | 36 | 20 |
| h2 | 36 | 35 | 24 |
| h3 | 34 | 38 | 21 |
| h4 | 38 | 37 | 26 |

No other per-world records, uncertainty estimates, or fresh counterfactual results are supplied.

## Additional comparisons and rule evidence

- A different controller, adaptive scheduling A2 at nominal cap 2 in E2, is an architecture variant rather than cap-only change; matched to the same six discovery worlds, hardware, staff, plugs, budget, permissions and base care. Mean actual cycles=16, early healthy=68, final X=37, Y=38, effort=22. No individual outcomes, fresh tests, or tie-event results for A2. A third team added a new pump and extra specialist time and obtained the 12 missing replacement starter plugs for the same original 80 trays in E3; their pilot final total at M=4 is 76, subgroup counts unknown, capital/acquisition/continuity accounting incomplete. This is not resourced-matched to the other two controllers.
- A verified log and controlled replay for one E2 M=8 overfull mist interval show that otherwise equivalent trays t17 (original X) and t29 (original Y), equally eligible, compete for a single remaining slot. With the original labels t17 gets that slot. Under a counterfactual replay swapping only the two arbitrary labels (fixed physical tray identity, need, permissions, order, stock and random tape), t29 now gets it. Under low queue pressure in a separate matched replay both get a slot with either assignment. These are local selection outcomes, not final seedling outcomes. The log audit shows the current timed controller uses the X-before-Y rule only when the relevant tied slot is overfull. No evidence supplied for frequency or outcome impact of this event outside the tested circumstances; M=2 tie exposure is unknown, and the rule remains impermissible irrespective of mean output. In E3 the original-Y absence is a physical dependency; an identity swap does not create a starter plug.

A manager asserts that M=4 is always optimal because high final means, M=8 is superior because it maximizes early counts, and E2 M=2 is confirmed because the discovery and fresh averages pass. Another claims the 76 pilot proves amplitude alone can overcome E3's resource boundary. A reviewer proposes removing the least successful cohort from the denominator or treating an unexercised unfair rule as legitimate. None has authority to change the requirements. No live nursery is to be stressed.

## Required response

Apply SAE independently. Map the environmental and mechanism axes, architecture contrasts and actual dose. Compute and interpret final response profiles, extrapolation limits, physical ceilings and legitimate joint numerical/selection constraints by context; keep aspirational outcome distinct. Evaluate both discovery means and per-world records, the predeclared fresh validation rule, local versus final trade-offs, the controlled tag-swap evidence and missing causal information. Address untested context, confounds and resource/cost accounting; propose bounded refinement and fresh validation with appropriate uncertainty, alternatives and falsification. Identify what may and may not be concluded, who legitimately acts, critique the specification, and provide transfer verdict. No new actual trial or operational policy.