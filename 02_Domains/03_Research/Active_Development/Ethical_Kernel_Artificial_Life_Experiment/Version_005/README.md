# Version 005 — Individual resource storage

**Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026**  
Model 0.5.0. Extends [Version 004](../Version_004/README.md); earlier versions preserved.

## Research question

Does ability to preserve individually acquired surplus improve population resistance, recovery and continuity relative to the same strategies without a dedicated store? This is the benchmark for subsequent collective resource storage. Individual ownership is represented as exclusive access by the organism carrying the reserve, not a legal or normative theory of ownership.

## Mechanism

Retain the same biology, environmental shock schedule, initial position/energy, movement, food rules, cooperation and reproduction. Add a private energy reserve carried by each organism. All five strategy configurations have equal access to this new capability; individuals start with empty reserves. Default capacity zero disables storage and preserves Version 004.

Comparison parameters fixed before observing results:

| Parameter | Value |
|---|---:|
| Capacity per organism | 40 energy |
| Body energy threshold to retain when depositing | 24 |
| Body energy target when withdrawing | 8 |
| Maximum deposit or withdrawal per action | 4 |
| Deposit overhead per successful action | 1 energy |
| Withdrawal overhead per successful action | 1 stored energy |

At the beginning of its turn, before metabolism, an organism below 8 body energy may draw enough from its reserve to reach 8, limited by the rate and stored energy minus the handling cost. A reserve of one energy cannot fund a positive withdrawal at the default cost. Existing metabolism, movement, food intake, helping and reproduction then proceed. After those actions, if an organism has more than 24 body energy plus deposit overhead, it can deposit up to four surplus energy while retaining at least 24 body energy. This ordering gives existing sharing and successful reproduction priority over private savings. An organism can deposit regardless of the current environmental phase, and does not have access to the schedule. There is no increase in ordinary harvesting throughput or body capacity. The reserve travels with the organism at no separately modelled transport cost. Dedicated storage does not automatically distribute, transfer or inherit energy: private reserves lost at death are accounted for explicitly; offspring have empty reserves. Existing sharing uses ordinary body energy only. No mutation, memory of future shock, communal store, spoiling, additional storage infrastructure, or artificial survival bonus.

Energy conservation separately accounts for body energy, reserves, deposited and withdrawn energy, both handling costs, and energy irrecoverably lost at death. Resource conservation across the world and prior strategy ledgers remain checked each tick.

## Comparison protocol

The same five scenarios, five strategy configurations and twenty seeds as Version 004, each 500 ticks. 500 new storage-enabled runs, paired against the 500 archived Version 004 zero-storage runs (not rerunning all 500). Baseline manifest compatibility and full run counts are checked; baseline file SHA-256 hashes are recorded. Additionally rerun the first seed under each scenario/strategy with storage disabled (25 controls), verify full per-tick population trajectories and every common archived sampled state field. This is a regression subset, not a claim that all 500 baseline runs were independently rerun.

Measure the same survival, nadir, recovery first crossing and cumulative population-tick differences as Version 004. Here paired differences are against the **same hardship scenario without storage**, not against a no-shock world. Record pre-shock/end-of-shock reserve quantities, withdrawals, deposits and handling costs, reserve lost on death, and reserve holders; retain full per-tick population trajectories and sampled details. A virtual 100-tick window is used for no-shock control measurements. Pre-shock populations need not be equal in storage/no-storage comparisons because the behavioural capability is present from birth. Recovery measures each world's own pre-shock population, so different baselines also affect interpretation.

## Execution

Python 3 standard library. From Version_005:

```sh
python -m unittest -v
python compare.py --baseline ../Version_004/comparison_001 --out comparison_002
python run.py replay --strategy mixed_reciprocal --config example_config.json --seed 1 --steps 300 --sample-every 5 --verify --out replay_002
node test_replay.cjs
```

Output directories must be new. All 33 unit tests passed, including deposit/withdraw conservation and costs, bounded capacity, immediate starvation prevention, reserve loss on death, no inheritance, phase neutrality and matching exogenous draws. A Node mock DOM/canvas smoke test passed; visual rendering in an actual browser is unverified. Replay uses exact frames recorded by Python, not a separate implementation.

## Results — Comparison 001

500 storage-enabled simulations plus 25 disabled-storage regression controls completed. All 33 unit tests and the replay mock test passed. Every regression control matched the archived per-tick population and common sampled fields. The complete paired baseline was the archived Version 004 comparison, not a newly generated 500-run set.

Surviving populations at tick 500 (without storage → with private storage, out of 20 per treatment):

| Scenario | Independent | Sharing | Mixed | Reciprocal | Mixed reciprocal | Total /100 |
|---|---:|---:|---:|---:|---:|---:|
| control | 20→20 | 20→20 | 20→20 | 20→20 | 20→20 | 100→100 |
| reduced_50 | 20→20 | 20→19 | 20→20 | 20→20 | 20→20 | 100→99 |
| reduced_100 | 15→13 | 14→12 | 17→13 | 15→12 | 17→14 | 78→64 |
| zero_50 | 16→18 | 20→17 | 18→14 | 19→19 | 17→16 | 90→84 |
| zero_100 | 1→5 | 2→6 | 6→2 | 6→4 | 2→5 | 17→22 |

These totals are descriptive equal-weight aggregates across five different strategies; the repeated seed across strategies means they should not be treated as 100 statistically independent replicates.

For the longest complete cessation, private storage improved horizon survival of independence, sharing and mixed reciprocal, but reduced that of mixed sharing and reciprocal. Across the 100 matched configurations, 19 additional survivals were offset by 14 lost survivals. Under the 100-tick partial reduction, all five strategies showed lower observed horizon survival with private storage. Under zero_50, independence improved while other strategies declined or were unchanged.

| Strategy | Mean pre-shock population with store | Mean pre-shock total reserves | Mean normal-condition end population without→with store | Mean normal-condition handling costs | Mean normal-condition reserves lost on death |
|---|---:|---:|---:|---:|---:|
| Independent | 33.05 | 129.10 | 53.40→37.40 | 1635.10 | 875.70 |
| Sharing | 33.80 | 117.45 | 52.45→35.70 | 1577.15 | 878.05 |
| Mixed | 36.30 | 130.90 | 50.20→33.25 | 1623.20 | 881.80 |
| Reciprocal | 36.45 | 123.70 | 52.20→35.95 | 1572.65 | 841.05 |
| Mixed reciprocal | 35.85 | 136.80 | 50.60→34.10 | 1627.40 | 890.70 |

Across all storage-enabled starts at tick 150 (one observation per seed and strategy, as disturbance has not started), 53.8% of living organisms hold a nonempty reserve, and aggregate reserve divided by aggregate living population is 3.64 energy per individual against the capacity of 40. This is less than two ordinary metabolic ticks per individual on an aggregate basis, ignoring withdrawal costs and uneven distribution. It is not survival duration or the amount any particular organism could access. Storage capacity alone is not accumulated surplus. Surplus arises under the constraints of the model.

Private storage diverts resource flows from body energy, incurs handling overhead and loses stock on death. In normal conditions, the average end population across strategies falls by 16.49 organisms from its no-storage baseline, despite complete survival. Mean cumulative population-tick effect after the start is negative for every scenario/strategy except unconditional sharing in zero_100 (see aggregate and seed-level contrasts). Under zero_100, total survival can improve while mean population and cumulative population-ticks remain lower. These results do not isolate which of the three mechanisms explains the observed differences; they are combined in this treatment. Reproduction is helped by retaining body energy; retained reserves can protect individuals against hardship, while the same deposits may diminish future reproductive opportunities. Additional ablations are needed to quantify the individual effects.

## Implications

The outcome is informative for civilisational research: raw storage capacity is different from available surplus, and preserving property through constituent turnover is a distinct mechanism. A store that persists beyond the lifetime of any one organism might conserve energy otherwise lost. A shared reserve could distribute available surplus to organisms in need, but might also suffer overuse, handling overhead, spatial constraints, access disputes or depletion. This remains a hypothesis rather than a demonstrated advantage.

Version 006 should compare equivalent private versus shared reserve capacity and deposit/withdrawal costs, isolate persistence and access/pooling where possible, and avoid unearned resources, unlimited extraction, automatic membership advantages, or uncharged infrastructure effects. Cost and inheritance/persistence ablations can distinguish policy effects from ownership effects. The current parameters were not tuned after observing these results. The small exploratory sample, fixed costs and thresholds, inherited strategy, simplified local aid and lack of realistic group identity preclude treating these outcome frequencies as general survival laws or validating the ethical kernel as such.
