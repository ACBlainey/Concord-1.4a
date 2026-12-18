# Version 039 — Separate continuity and development reserve accounting

Concord Ethical Kernel Artificial Life Experiment — 18 December 2026. See the [registered protocol](PROTOCOL.md), committed before comparative trials. Prior versions and the protocol remain unchanged.

## Implementation and provenance

The earlier instance reported 310/480 trials in progress but its executable and partial outputs were not available in this instance's workspace. This is a **fresh, independent reconstruction from the archived V038 code and the unchanged registered V039 protocol**, not a continuation of those unpublished trial outputs. No tuning was performed. The six arms were tested over the same 400 ticks, ten seeds, two geographies, two mobilisation modes and two reproductive calendars. Reconstruction retained the 225 inherited unit tests and added six targeted unit tests (231 passed).

For the split arms, qualifying stock S covers the existing population's requirement C=N*P, then the prospective member's development surplus D=P; reproduction requires S≥C+D. P is the allocation planner's per-person target, and H (3 or 6 ticks) is its existing stock-qualification horizon. The experiential and adverse-memory policies retain the existing bounded historical forecasts. A single pending expansion request adds one prospective member's requirement while reproduction is allowed and expires at the next early/late regime boundary or is fulfilled by a successful birth. Stock ownership, withdrawals, supply, processing, capacity, rotation, and random-number policy are unchanged. Continuity and development are **logical accounting categories**, not physically protected stores. Physical-capacity conflict is a separate overlapping diagnostic, based on existing members' capacity, not an additional disjoint shortfall category.

## Matched results

Each row pools both landscapes and mobilisation modes (40 runs). Population-ticks include the initial population; cost is cumulative preservation cost; survival means nonzero population at tick 400.

| Calendar | Policy | V038 survived /40 | V039 survived /40 | V038 population-ticks | V039 population-ticks | V038 final population | V039 final population | V038 cost | V039 cost |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| unrestricted | fixed | 36 | 40 | 12444.30 | 10734.92 | 19.70 | 14.78 | 1909.83 | 1393.85 |
| unrestricted | latest-winter | 39 | 35 | 10719.35 | 13045.08 | 14.28 | 16.02 | 1335.12 | 1483.95 |
| unrestricted | risk-sensitive | 36 | 37 | 12037.70 | 12677.23 | 19.85 | 17.27 | 1744.78 | 1505.53 |
| seasonal | fixed | 40 | 40 | 10734.92 | 10734.92 | 14.78 | 14.78 | 1393.85 | 1393.85 |
| seasonal | latest-winter | 40 | 40 | 9737.38 | 9737.38 | 10.05 | 10.05 | 1111.95 | 1111.95 |
| seasonal | risk-sensitive | 40 | 40 | 10458.02 | 10458.02 | 12.12 | 12.12 | 1250.55 | 1250.55 |

The 40 matched unrestricted fixed-split trajectories are identical at **every tick** to their corresponding V038 seasonal fixed trajectories. This is a structural consequence of the coupled rules: the late fixed continuity requirement is P=12, the per-existing-member inventory capacity is also 12, and any expansion requires (N+1)*12 from at most N*12. It cannot be satisfied while the late target holds. Early-summer expansion is the same as V038. This is a derived architectural restriction, not a spontaneous seasonal instinct, and does not establish a universal optimum.

The latest-winter policy can reduce P below capacity and permit additional development after observations; the risk-sensitive version may raise P on remembered adverse experience. Relative to the matched unrestricted original policy, cumulative population-ticks change by −13.7%, +21.7%, and +5.3% respectively. Survival changes by +4, −4, and +1 runs. In the paired seed/landscape/mode strata, fixed gained 4 and lost 0 survivals; latest-winter gained 1 and lost 5; risk-sensitive gained 4 and lost 3. These are descriptive paired observations, not statistical proof of superiority. Fixed and risk-sensitive preservation costs fell 27.0% and 13.7%; experiential increased 11.1%. Peak populations fell in every split arm, illustrating that cumulative capacity, peak capacity, final population, survival and resource cost are different evaluands.

### Diagnostic shortfalls — unrestricted split arms

Mean counts per five-year trial, recorded on a feasible reproductive attempt before the reserve gate. Capacity conflicts overlap continuity/development-only shortfalls.

| Policy | Continuity shortfall | Development-only shortfall | Physical-capacity conflict | Total blocked attempts | Expansion requests | Requests fulfilled |
|---|---:|---:|---:|---:|---:|---:|
| fixed | 336.32 | 173.40 | 464.00 | 509.73 | 42.77 | 35.05 |
| latest-winter | 198.65 | 181.43 | 222.22 | 380.07 | 124.30 | 118.25 |
| risk-sensitive | 242.28 | 194.60 | 307.02 | 436.88 | 101.10 | 94.40 |

Seasonal negative controls have only early-window attempts: zero physical conflicts in all three policies. They may still lack continuity or development stock; their trajectories and all original sampled fields exactly match V038.

### Adverse winter and recovery

For unrestricted policies, fixed/experiential/risk originals begin 78/79/78 of 80 harsh windows alive and end 76/79/76 alive; split arms begin 80/77/79 and end 80/75/77. Of 60 scheduled post-harsh summers, the original arms end 56/60/56 alive and split arms 60/57/59 alive. The split risk-sensitive arm's average post-harsh summer ending population is 25.57 versus its original 18.55. Outcomes are seasonal windows within trials and not independent experimental replicates. Retention includes births, not individual survival probability.

## Structural Informatics implications

- An explicit constraint can arise from the joint operation of otherwise reasonable rules and actual physical capacity. The architecture effectively defines an admissible operating space: the fixed late allocation target consumes all possible pre-birth storage capacity. Neither a calendar restriction nor modified individual intelligence is needed to produce the same population trajectory.
- A development decision needs both an independently meaningful continuity requirement and knowledge of surplus/physical feasibility. Merely requesting more resources cannot resolve a physical-capacity conflict. Distinguish unmet present need, unmet incremental need and infeasibility under existing constraints.
- More informative accounting is not automatically better on every objective. Latest-winter split accounting increased cumulative capacity but decreased survival; the risk-sensitive version changed survival and capacity differently again. Preserve adverse and null results in accordance with ESCP.
- Analogous system questions may arise for production and civilisational planning: distinguish resources necessary to sustain existing operations from incremental expansion resources; ask whether the intended expansion is physically feasible, rather than treating every shortfall as an instruction to accumulate. This is a hypothesis for cross-domain testing, not an empirical claim about actual organisations.
- Logical allocation does not protect actual access or enforce consent. No conclusion about rights or ethical legitimacy follows from superior survival.

## Validation and reproducibility

All 480 trials passed per-tick conservation and matched founder signatures, pulse locations, opportunity inputs and weather sequences against archived V038. Exact full population trajectories and all shared fields sampled every 20 ticks matched V038 for 240 original-policy controls and 120 seasonal split negative controls. All 120 unrestricted split runs matched their originals for ticks 0–20 with shared sampled fields. The 40 unrestricted fixed-split versus seasonal fixed trajectory equivalences were independently checked after completion. 231 Python unit tests passed. The 300-tick unrestricted split risk-sensitive example replay completed with verification and passed the Node mocked DOM/canvas controls; no manual browser review was performed.

To rerun, use Python 3 (standard library only). From this directory, run e.g. `python compare.py --scale fine --climate moderate --mode joint --v38 ../Version_038 --out reproduced_fine_joint` (repeat for fine/broad and joint/none). The runner checkpoints each complete run to permit interruption recovery; retain the archived output directories rather than overwriting them. Run `python analyse.py` with the four completed comparison directories and `python -m unittest discover`. The archived per-run summaries, trajectories, season windows, sampled series, exogenous signatures and event records are provided; transient local full-history checkpoints are not uploaded because the reproducible outputs and runner are retained. New split-specific diagnostic fields are zero in original controls because they were not measured for those controls.

## Next research

A natural next isolated test is a feasibility-aware expansion-demand signal: distinguish a hard capacity conflict from a remediable resource shortfall before issuing a request. Do not add resources, capacity, future weather knowledge or change the continuity target. Separately consider how planning may signal a required capacity change rather than treating an impossible development target as ordinary accumulation demand. No endorsement of a particular policy is inferred before comparison.
