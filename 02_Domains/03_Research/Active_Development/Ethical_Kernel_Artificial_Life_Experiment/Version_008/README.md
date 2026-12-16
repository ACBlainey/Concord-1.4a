# Version 008 — Anticipation and strategic reserve management

**Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026**  
Model 0.8.0. Extends [Version 007](../Version_007/README.md). Earlier versions preserved.

## Research question

Can a policy that protects accumulated reserves from routine present consumption improve resistance to recurring hardship? Does release timing informed by the known periodic environment yield additional benefits beyond a phase-blind protection rule? This tests access to temporal information under a specified policy; it does not model learning or inference of the seasons.

Version 007 found that pooled stores often behaved as a working resource distribution mechanism rather than an effective emergency stock. The author identified recurring predictable adversity and later proposed hybrid private/collective reserves and contributions to protect statistical outliers. To isolate mechanisms, hybrid contributions are deferred to Version 009, with their combination with foresight planned subsequently.

## Experiment: same stocks, three policies

Retain identical environment, biological capability, strategy rules, reserve modes, capacities (40 per living organism), deposit and withdrawal thresholds (24 and 8), per-action rate (4), overhead (1 each), inheritance, pooled access assumptions, and starts. No additional resources or reduced costs are granted. The new policy constrains withdrawals, not deposits, after previous versions' rules.

1. **Reactive:** unchanged Version 007; if low on body energy, draw from accessible reserves up to ordinary thresholds and rate/cost. No protected quantity.
2. **Fixed protection:** target floor of 10 energy per individual private/inherited account, or 10 times current living population for pooled store. Ordinary requests may only withdraw from available stock above that floor, after paying withdrawal cost. The target persists year-round; it is not guaranteed to be funded.
3. **Seasonal protection:** the exact same protection and emergency rules as fixed, but the floor drops to zero during winter and is restored at the beginning of each summer. No forced deposit and no new reserve is created when the floor is set. This is a supplied perfect seasonal phase (calendar/oracle), not prediction learned by an organism.

For both protected policies, if body energy is at most the ordinary metabolism (two at default settings), the request is treated as immediate starvation risk and the usual reactive withdrawal is permitted even below the floor. The emergency override is still constrained by real available resources, cost and rate; it does not guarantee survival. If there is too little stored energy for overhead, no positive withdrawal occurs. A pooled reserve is accessible to all living members in activation order as in Version 006, so emergency draw by one member can reduce future protection for others. Direct helping and reproduction remain unchanged. A withdrawal may affect subsequent behaviour via body energy, but no other policy uses the phase. Decision assumptions and perfect calendar access are explicit; no additional sensing or computation cost is modelled.

Parameters were fixed before the experiment, not tuned to produce a preferred outcome. The choice of target 10 (25% of nominal per-person capacity) and release at winter onset is an experimental choice, not an optimized allocation. Withholding can sacrifice current opportunities and create adverse outcomes. No separate emergency stock is provisioned; the same store has a protected floor, so capacity and handling costs are comparable across policies.

## Protocol

Moderate and severe seasonal profiles from Version 007, 50 ticks summer + 50 winter × five years. Cross two new policies × three reserve modes (private, inherited, pooled) × five direct sharing configurations × 20 seeds × two seasonal severities = 1,200 new simulations. Compare to the 600 corresponding archived reactive-storage runs from Version 007. No-storage remains an existing benchmark and is not rerun because a reserve protection rule cannot act without a reserve. Rerun the first seed for each mode/strategy and scenario under reactive rules (30 regression controls), check every population tick and all common sampled fields. Preserve baseline hashes/config verification. This identifies the combined effects of reserve protection and time-dependent release; seasonal vs fixed isolates releasing the same floor in winter, but is not a test of endogenous foresight, alternative phase prediction, or optimal thresholds.

Measure per-year survival, end survival, first-crossing summer recovery, population trajectory and actual food generation just as in Version 007, including all extinct worlds. Record pre/post-winter stock, cumulative counts/units of discretionary withdrawal restricted by the floor and emergency release energy (the increment above the discretionary allowance, not total emergency transactions). Withheld-energy counters measure summed desired-but-blocked withdrawals; they are not a measure of unique units permanently saved, since repeated requests can count the same stock. Recovery of the final winter is censored. Compare every matched simulation to its reactive baseline within the same environment, storage architecture, direct strategy and seed; report fixed versus seasonal comparisons separately.

## Execution

Python 3 standard library. From Version_008:

```sh
python -m unittest -v
python compare.py --scenario moderate --baseline-root ../Version_007 --out comparison_moderate_002
python compare.py --scenario severe --baseline-root ../Version_007 --out comparison_severe_002
python run.py replay --strategy mixed_reciprocal --config example_config.json --seed 1 --steps 300 --sample-every 5 --verify --out replay_002
node test_replay.cjs
```

Output directories must be new. All 52 tests passed, including floor enforcement, emergency access, calendar boundary change, pooled floor scaling, validation, matched random streams and the prior model tests. Node mocked DOM/canvas replay test passed; actual real-browser rendering unverified.

## Results

Both 600-run batches completed with conservation checks each tick. All 30 reactive regression controls matched every full population trajectory and every common archived sample. As an additional check of isolated timing, all 600 matched fixed/seasonal pairs had identical per-tick populations through the end of their first summer (ticks 0–50). Timeseries, annual observations and population trajectories are compressed in this repository.

### Survival through five winters (out of 100 configuration/seed combinations per cell)

| Regime | Storage | Reactive (Version 007) | Fixed | Seasonal |
|---|---|---:|---:|---:|
| Moderate | Private | 84 | 80 | 82 |
| Moderate | Inherited | 86 | 84 | 88 |
| Moderate | Pooled | 74 | 72 | 77 |
| Severe | Private | 49 | 34 | 33 |
| Severe | Inherited | 44 | 40 | 32 |
| Severe | Pooled | 45 | 27 | 30 |

Equal-weight totals across the three architectures: moderate 244/300 reactive, 236/300 fixed, 247/300 seasonal; severe 138/300 reactive, 101/300 fixed, 95/300 seasonal. Shared seeds across strategies and architectures mean these configurations are not independent replicates.

For moderate seasons all three calendar-aware groups had higher observed survival than their corresponding fixed-protection groups; two improved over reactive (inherited 88 vs 86; pooled 77 vs 74), private slightly declined (82 vs 84). For severe seasons all protected architectures underperformed reactive on horizon survival. The calendar-aware policy modestly improved pooled survival relative to fixed but reduced it in private and inherited. These are descriptive results for a fixed rule and sample, not evidence that knowledge itself is harmful or that withholding is always detrimental. The paired results contain both newly persisting and lost configurations.

### First winter: pooled reserves and continuity

| Regime | Policy | Mean first pre-winter population | Mean first pre-winter reserve | First winter survivors /100 | Second winter survivors /100 | Fifth winter survivors /100 |
|---|---|---:|---:|---:|---:|---:|
| Moderate | Reactive | 112.70 | 4.19 | 99 | 79 | 74 |
| Moderate | Fixed | 115.81 | 109.96 | 93 | 75 | 72 |
| Moderate | Seasonal | 115.81 | 109.96 | 99 | 83 | 77 |
| Severe | Reactive | 129.13 | 28.38 | 79 | 47 | 45 |
| Severe | Fixed | 130.28 | 229.62 | 63 | 31 | 27 |
| Severe | Seasonal | 130.28 | 229.62 | 81 | 33 | 30 |

The first-summer protected pooled treatments genuinely accumulate more stock than the reactive pool. They have identical first-summer population histories with each other by construction, including mean first pre-winter stock. Under severe seasons the calendar release protects more populations through the first winter than fixed protection (81 against 63) and marginally more than reactive (79); the benefit does not persist over five winters (30 vs 45 reactive).

### Mean total reserve across all five winters, including extinct worlds; mean final population

| Regime | Storage | Policy | Pre-winter reserve | Winter-end reserve | Final population |
|---|---|---|---:|---:|---:|
| Moderate | Private | Reactive | 119.006 | 44.754 | 15.02 |
| Moderate | Private | Fixed | 119.858 | 46.760 | 14.71 |
| Moderate | Private | Seasonal | 126.998 | 45.088 | 14.16 |
| Moderate | Inherited | Reactive | 159.726 | 74.708 | 16.62 |
| Moderate | Inherited | Fixed | 154.880 | 78.536 | 16.48 |
| Moderate | Inherited | Seasonal | 163.164 | 74.746 | 16.44 |
| Moderate | Pooled | Reactive | 38.592 | 2.638 | 13.11 |
| Moderate | Pooled | Fixed | 72.570 | 5.888 | 12.88 |
| Moderate | Pooled | Seasonal | 71.798 | 3.068 | 13.65 |
| Severe | Private | Reactive | 99.812 | 17.474 | 5.68 |
| Severe | Private | Fixed | 99.654 | 17.170 | 4.99 |
| Severe | Private | Seasonal | 98.836 | 12.534 | 4.64 |
| Severe | Inherited | Reactive | 109.638 | 26.350 | 6.13 |
| Severe | Inherited | Fixed | 113.308 | 27.550 | 5.79 |
| Severe | Inherited | Seasonal | 111.478 | 22.548 | 4.85 |
| Severe | Pooled | Reactive | 27.156 | 1.934 | 5.14 |
| Severe | Pooled | Fixed | 63.920 | 1.516 | 3.60 |
| Severe | Pooled | Seasonal | 64.952 | 1.064 | 3.70 |

For severe pooled runs mean summed desired-but-restricted withdrawal energy was 1707.67 fixed and 759.40 seasonal, with mean emergency release increments 525.02 and 139.58 respectively. These counters represent requests and repeated transactions, not unique stock preserved. Fixed protection sometimes leaves stock inaccessible when conditions are poor unless an individual's immediate starvation threshold is met; calendar release allows routine winter use. Higher stock before hardship is not sufficient to secure later continuity. Potential explanations include opportunity cost of delayed aid (wellbeing, consumption, reproduction), shifts in population and resource depletion, costly repeated withdrawal, random activation and effects of initial population bottlenecks. None of those mechanisms' individual causal effects are established by this comparison. Actual regrowth and recovery counts vary; see aggregates and annual records. In severe conditions both policies have lower cumulative population-tick measures than each corresponding reactive architecture.

### Implications and next work

Knowledge of temporal conditions can enlarge available evaluation space, but usefulness depends on how the knowledge is used. An inflexible protection target may trade away immediate capabilities for future stock; an informed policy can still be poorly calibrated. This negative result is retained without threshold tuning. The model tests a binary phase release, not forecast accuracy, self-directed learning, planning horizon, optimal reserve targets, assessment of population need, or a full political or ethical architecture. No real-world empirical generalization follows directly from the sample.

The author's proposed Version 009 should introduce **hybrid private and collective reserves** with variable contributions of actual acquired surplus (illustrative 0%, 10%, 20%, 40%, 60%, 100%), keeping overall capacity, resource extraction and handling costs comparable, including no-levy and entirely shared controls. In particular, compare outcomes for organisms facing low exogenous resource opportunities, not just mean population. Distinguish initial spatial resource exposure from actual harvest (which is endogenous to movement, population, and behaviour). Predefine disadvantage strata using matched initial conditions or independent baseline observations; do not label organisms as disadvantaged only after observing survival. Track individual life/death, energy, contribution and receipt, disparity, and population resilience. Hybrid ownership and contribution policies should be isolated from foresight first, then combine mechanisms in Version 010. Version 011 can combine predictable annual cycles and unexpected environmental disruptions, and Version 012 investigate intergenerational knowledge/forecasting. No contribution or allocation mechanism is assumed intrinsically beneficial or ethical because it is collective.
