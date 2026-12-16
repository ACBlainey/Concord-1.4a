# Version 009 — Hybrid reserves and protection of initially disadvantaged organisms

**Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026**  
Model 0.9.0. Extends [Version 007](../Version_007/README.md) and follows [Version 008](../Version_008/README.md). Earlier versions preserved.

## Research question

Can diverting a fraction of existing personal reserve deposits into an accessible collective account improve population continuity and protect organisms that began with unusually poor local resource opportunities? The author's hypothesis is that shared reserves can redistribute the effects of spatial luck, improving individual survival and hence potentially group resilience. Neither outcome is assumed. They are measured separately.

## Model and controls

Retain Version 007's reactive rules, biology, five direct-sharing configurations, seasonal conditions and matched starting seeds. Do not yet combine with Version 008's anticipatory floor. Each living organism has an unchanged nominal allocation of 40 units of total storage capacity. Test collective fractions 0%, 10%, 20%, 40%, 60%, 100%. Personal capacity per organism equals 40 times the unallocated fraction; collective capacity is 40 times the allocated fraction times living population. There is no additional storage capacity, resource creation or reduced handling cost. At 0% this is private storage; at 100% pooled storage.

Deposit: after direct helping and reproduction, move at most four energy from existing surplus above body-energy threshold 24, paying one energy handling cost. Split the deposit by the prescribed fraction, carrying fractional remainder on the individual account to avoid systematic rounding bias. Reduce or decline the proposed deposit if either component cannot accept its portion; do not reroute it. The remainder is not energy and disappears on death.

Withdrawal: below body-energy threshold eight, draw up to four units from available storage, paying a single one-unit handling cost. Use personal stock first, both for the cost and delivery, then collective stock for unmet need. The shared stock is universally accessible in existing sequential activation order; withdrawals are not limited by past contribution. Deposits are not a levy on all income or existing holdings. The model treats common allocation as a fixed rule, not negotiated or enforced taxation. Private stock is lost at death; common stock remains available except overflow when population-dependent capacity shrinks. No separate inheritance treatment, government, administrative costs, priority queues or protected floor in this experiment.

## Protocol

Two seasonal scenarios: moderate (summer 0.28, winter 0.04 regrowth probability per cell per tick) and severe (0.32, 0); alternating 50-tick seasons over 500 ticks, same nominal mean 0.16. Six allocations × five direct-sharing strategies × 20 matched seeds × two environments = 1,200 simulations, 800 intermediate-allocation runs and 400 endpoint regression runs. Match 0% and 100% endpoints against all archived private and pooled runs in Version 007 respectively, checking every population tick and every shared sampled field. Preserve reference hashes. All simulations run with per-tick energy accounting and occupancy invariant checks.

Define initial opportunity before any interaction: mean initial food in a founder's own cell and valid orthogonal adjacent cells, irrespective of occupancy. Rank all 60 founders by this score (ID as deterministic tie-break) and classify the lowest 15 as initially disadvantaged. Compare founder cohorts by survival at tick 75 (first winter), starvation over lifetime, mean lifespan, collective deposits and receipts. All founders face max age 100; measuring them at the 500-tick horizon would be meaningless. Cohort membership and all initial conditions are checked for equality across treatments. Founder data retains individual IDs, starting locations, strategy, local food, actual harvest, direct sharing and reserve transfer outcomes. Observe total population continuity, recovery, population-ticks and storage transactions separately. All worlds, including extinct ones, are included.

## Execution

Python 3 standard library. From Version_009:

```sh
python -m unittest -v
python compare.py --scenario moderate --baseline-root ../Version_007 --out comparison_moderate_002
python compare.py --scenario severe --baseline-root ../Version_007 --out comparison_severe_002
python run.py replay --strategy mixed_reciprocal --config example_config.json --seed 1 --steps 300 --sample-every 5 --verify --out replay_002
node test_replay.cjs
```

Output directories must be new. The 57 unit tests pass, including all retained 52 Version 008 tests, split rounding, combined withdrawal, death transfer, classification and configuration validation. The rounding test initially exhausted eligible surplus too soon to exercise the intended five deposits and was corrected by lowering its test-only deposit threshold; the actual model and batch parameters were not changed. Node mocked DOM/canvas replay smoke test passed; actual browser rendering not verified.

## Results

All 1,200 simulations completed with per-tick invariants checked. All 400 matched endpoints reproduce archived Version 007 population trajectories and shared sampled fields. All founder starts and classifications matched their zero-contribution controls. Results remain descriptive: the 20 seeds are reused across strategies and fractions, and individual outcomes are clustered inside each world.

### Population continuity and founder outcomes

| Regime | Collective fraction | Horizon survivors /100 | Final population | Mean pre-winter stock | Low founders alive at 75 (%) | Other founders alive at 75 (%) | Low founder mean lifespan | Other founder mean lifespan |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Moderate | 0% | 84 | 15.02 | 119.01 | 33.33 | 34.60 | 64.36 | 67.17 |
| Moderate | 10% | 82 | 14.67 | 118.05 | 33.27 | 34.78 | 64.71 | 67.13 |
| Moderate | 20% | 77 | 13.83 | 107.40 | 34.60 | 32.73 | 66.09 | 67.14 |
| Moderate | 40% | 76 | 12.90 | 87.54 | 31.13 | 31.36 | 65.56 | 67.55 |
| Moderate | 60% | 77 | 14.10 | 70.66 | 31.47 | 30.69 | 67.69 | 67.99 |
| Moderate | 100% | 74 | 13.11 | 38.59 | 28.27 | 26.71 | 69.03 | 68.57 |
| Severe | 0% | 49 | 5.68 | 99.81 | 26.87 | 26.60 | 65.66 | 66.11 |
| Severe | 10% | 41 | 4.37 | 93.95 | 27.33 | 26.47 | 66.02 | 66.49 |
| Severe | 20% | 39 | 4.88 | 84.06 | 24.27 | 25.27 | 64.82 | 66.74 |
| Severe | 40% | 42 | 5.03 | 72.02 | 25.80 | 22.82 | 66.95 | 66.88 |
| Severe | 60% | 40 | 4.61 | 54.63 | 22.27 | 20.87 | 67.45 | 67.01 |
| Severe | 100% | 45 | 5.14 | 27.16 | 20.27 | 19.22 | 68.12 | 67.79 |

No tested positive contribution fraction improves the number of populations surviving five winters over entirely private reserves in either climate. Moderate decline ranges from 2 to 10 surviving configurations per 100; severe decline ranges from 4 to 10. Some matched configurations do newly survive (e.g. moderate 10%: 13 gains versus 15 losses; severe 100%: 24 gains versus 28 losses). Population-ticks are slightly higher for moderate 10%, 20% and 40% (+184, +57 and +54 mean per world), despite fewer survivors. All severe positive rates have lower mean population-ticks. Thus outcome and metric choice matter.

Mean pre-winter total stock decreases as a larger proportion is shared, consistent with earlier observations that freely accessible common stocks operate as ongoing distribution mechanisms rather than long-duration buffers. This is a measured association, not proof of a specific causal pathway; capacity partition, deposit blocking, changed reproduction, competition and density affect later behaviour.

### Testing the outlier hypothesis

Under wholly private storage, the bottom initial-opportunity quartile is only slightly worse off than others at tick 75 in moderate winters (33.33% versus 34.60%), and slightly better off under severe winters (26.87% versus 26.60%). Its mean lifespan is shorter in both, but this is not a strong or consistent measure of lasting poverty. Initial food is local and movement is unrestricted. The initial-position proxy was chosen before observing outcomes and is retained rather than redefining it to obtain stronger effects.

At moderate 20%, low-opportunity survival to tick 75 improves to 34.60%, while others decline to 32.73%; in severe 10% it improves slightly to 27.33% while others decline to 26.47%. Neither improves population horizon survival. Larger allocations generally reduce both cohorts' tick-75 survival. At 100% the low cohort receives more common energy per founder than others (moderate 3.00 versus 2.56; severe 3.16 versus 2.89), but its own tick-75 survival is lower than at 0%. Mean founder lifespan increases at the fully pooled endpoint in both regimes despite lower survival at tick 75, illustrating that mean lifetimes and survival at a fixed time need not move together. Most founders die by starvation under every allocation; there is no robust reduction in lifetime starvation for the initially disadvantaged.

These results offer limited evidence of redistribution, not confirmation that fixed contributions increase the survival of disadvantaged individuals or the collective. Founder transfers are recorded even when their lives end before the horizon, so conclusions do not come from selectively retaining survivors. The low group is initial opportunity, not a persistent socioeconomic class. No offspring opportunity histories were collected.

## Interpretation and next step

The experiment has separated redistribution from long-term continuity. Availability of common funds does not guarantee adequate reserves when the entire population needs them. Relative disadvantage may narrow even as absolute outcomes deteriorate. Neither fact establishes an ethical rule as valid or invalid. The model has no full ethical kernel, recognition, choice of membership, governance or adaptive decision-making. Accessible pooling is assumed and free at infrastructure level; deposit and withdrawal costs remain unchanged.

Fraction of deposits and partition of storage capacity are coupled in this design, so the effect cannot be attributed to contributions alone. The no-rerouting constraint can prevent additional saving when either compartment is full. Tick 75 captures mid-first-winter survival, not the survival of descendants. The finite shared-seed sample and weak initial-disadvantage proxy limit generalisation. Do not optimise retrospectively on this data or interpret the best observed rate as optimal.

Proceed to Version 010 with a pre-specified comparison of hybrid reactive versus protected/seasonally released collective reserves, preserving private-first access and matched capacity and resource parameters. Separate collective stewardship from allocation as far as possible. Existing results, including the negative results, must remain intact. Later models can assess repeated or enduring resource disadvantage, unexpected shocks alongside recurring seasons, independent deposit/capacity allocations, and eventually adaptable rather than fixed contribution/release policies.

## Files

Source, reproducible runner, matched comparison script and unit tests are included. Each comparison directory contains aggregate and per-run summary tables, matched differences, manifests with prior baseline hashes, and compressed full population tick histories, periodic metrics, annual outcomes and individual founder histories. The example replay is a single 20% contribution moderate-regime seed, not a representative or selected success. It is self-contained HTML and can be opened offline.
