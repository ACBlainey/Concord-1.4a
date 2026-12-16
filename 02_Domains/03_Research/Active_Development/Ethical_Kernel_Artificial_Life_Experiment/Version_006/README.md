# Version 006 — Persistence and collective resource reserves

**Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026**  
Model 0.6.0. Extends [Version 005](../Version_005/README.md); earlier experiments remain preserved.

## Research question

Can preserving held surplus across constituent lifetimes, and making accumulated resources accessible to other constituents, improve population survival, resistance, and recovery? Version 005 showed a cost to individually held reserves, including consumption of energy in handling and loss at death. Version 006 introduces two new storage architectures while holding the biological model, environment, standard storage rules and costs constant. Do not assume a collective advantage or tune results toward it.

## Three architectures

1. **Private** (Version 005 control): individual reserve, no withdrawal by other organisms, loss on death.
2. **Inherited private:** same private reserve and access rules while alive. On death, transfer the remaining reserve to living direct offspring, in ascending individual-ID order, up to each offspring's existing capacity. Remaining stock without an eligible heir or capacity is lost. Newborns initially have no reserve. Transfer at death represents immediate transfer of title, with no additional handling cost, movement or inheritance of reciprocal credit. This isolates one possible intergenerational persistence mechanism, not all forms of private preservation.
3. **Collective pool:** a single shared store accessible to every living organism in the world, including newborns and organisms whose direct bilateral sharing rule is independent. Deposit surplus into the common pool after ordinary resource consumption, helping and reproduction; withdraw from the pool before metabolism when below the identical body-energy threshold. Requests are served in the normal randomized sequential activation order; no prioritization other than need threshold, no knowledge of future adversity. A withdrawing organism need not previously have contributed. No private balances. The pooled store persists when a contributor dies, subject to the aggregate capacity limit and complete loss if the population becomes extinct. No automatic regeneration of stored energy.

Capacity in all modes is 40 per living organism; aggregate pooled capacity is exactly 40 times current living population. Birth expands available capacity without creating resource; a death shrinks capacity, and any overflow is discarded and accounted for separately. This is deliberately conservative with respect to total available capacity and does not guarantee equal local accessibility. Deposits and withdrawals each incur one energy overhead and are limited to 4 per action. Body-energy thresholds 24/8 retained. All storage begins empty. Total resource, body and stored energy accounting includes real costs and losses. Storage layers do not alter environmental development or existing direct sharing rules.

The collective pool is a deliberately idealized population-wide interoperability mechanism with immediate equal access and no separate infrastructure, transport, guard or administrative costs. All organisms are members regardless of their direct sharing rule. Thus "independent" still means no direct voluntary bilateral transfers, NOT an organism outside the collective reserve. The treatment combines persistence, pooled access and unrestricted spatial accessibility—there is no full factorial decomposition of these mechanisms. The inheritance treatment helps distinguish limited bequest from pooling but cannot establish that differences are caused by access alone. A persistent individually owned store available to heirs whether or not they are alive at the moment of death, regional spatially bounded stores, partial membership, infrastructure costs, incentives and governance remain future variants.

## Matched protocol

Same 20 seeds, five initial world configurations, five environmental schedules, and 500-tick horizon as Versions 004 and 005. Each inherited and pooled treatment is run 500 times (1,000 new simulations), compared to the same 500 archived Version 005 private-storage runs. The comparison script checks baseline manifest and hashes and reruns a first-seed private regression for each strategy and scenario for each mode (25 per batch, 50 executions of 25 distinct configurations). Existing no-storage results from Version 004 remain available as a separate benchmark. No seasonal patterns or anticipatory mechanisms are introduced.

Track population survival at the end of hardship and at tick 500, population nadir relative to own pre-shock size, first-crossing recovery, actual stock before and after hardship, handling costs, stored energy lost at death/overflow, bequeathed resource, and seed-level differences against private storage within the same shock scenario. Store exact per-tick population trajectories, sampled metrics, summaries, paired differences and manifests. In pooled runs the private store-holder metric is zero; pool-access population tracks people with eligibility, not number of depositors. Averages across five configurations are descriptive equal-weight summaries, not independent replications or proof of an ethical kernel.

## Execution

Python 3 standard library. From Version_006:

```sh
python -m unittest -v
python compare.py --mode inherited --baseline ../Version_005/comparison_001 --out comparison_inherited_002
python compare.py --mode pooled --baseline ../Version_005/comparison_001 --out comparison_pooled_002
python run.py replay --strategy mixed_reciprocal --config example_config.json --seed 1 --steps 300 --sample-every 5 --verify --out replay_002
node test_replay.cjs
```

All 40 unit tests passed, including pool cross-individual withdrawal, reserve preservation after donor death, aggregate capacity, loss on total extinction, successful and unsuccessful inheritance and overflow. The provided replay has a pool metric and passed the mocked DOM/canvas control test; actual browser rendering is unverified.

## Results

Both 500-run comparison batches completed and each passed 25 matched private-storage regression checks (50 executions of the same 25 control configurations). All 40 tests passed. Aggregates below use Version 004 without storage, Version 005 private and the two Version 006 treatments.

| Scenario | No storage | Private | Inherited | Pooled |
|---|---:|---:|---:|---:|
| control | 100 | 100 | 100 | 100 |
| reduced_50 | 100 | 99 | 100 | 100 |
| reduced_100 | 78 | 64 | 69 | 70 |
| zero_50 | 90 | 84 | 93 | 86 |
| zero_100 | 17 | 22 | 28 | 21 |

Entries are surviving populations at tick 500 out of 100 configuration/seed combinations per cell (five strategies × 20 seeds). Equal weights and repeated seeds across strategies mean these are not 100 independent replicates. Full per-treatment counts are in both comparison folders.

### Severe adversity (zero_100)

| Direct sharing strategy | No storage /20 | Private /20 | Inherited /20 | Pooled /20 |
|---|---:|---:|---:|---:|
| independent | 1 | 5 | 6 | 3 |
| sharing | 2 | 6 | 5 | 6 |
| mixed | 6 | 2 | 6 | 4 |
| reciprocal | 6 | 4 | 6 | 3 |
| mixed reciprocal | 2 | 5 | 5 | 5 |

At shock end, 44/100 without storage, 48/100 private, 65/100 inherited and 48/100 pooled populations survived. By tick 500 these fell to 17,22,28,21 respectively. Inheritance had 17 newly surviving configurations and 11 lost survivals relative to private; pooled had 16 newly surviving and 17 lost. A single aggregate masks both gains and losses. The pooled treatment did not improve observed horizon survival over private in zero_100, though its final mean population was higher (5.35 vs 4.20) across all runs including extinct ones. Inherited reached 5.98. Zero-storage mean was 6.08. The private baseline had different pre-shock population size from the other modes; recovery is measured against each run's own pre-shock population.

### Normal conditions and stock before hardship

| Equal-weight mean across five configurations | No storage | Private | Inherited | Pooled |
|---|---:|---:|---:|---:|
| Population at tick 150 | 47.99 | 35.09 | 36.06 | 37.00 |
| Total stored energy at tick 150 | 0 | 127.59 | 185.08 | 3.68 |
| Final population (normal environment) | 51.77 | 35.28 | 38.66 | 39.76 |
| Handling energy cost (normal, accumulated through tick 500) | 0 | 1607.10 | 1707.45 | 1983.48 |
| Stored resources lost on death/overflow (normal) | 0 | 873.46 | 367.92 | 0 |
| Energy bequeathed over run (normal) | 0 | 0 | 1029.37 | 0 |

The bequest figure is cumulative transfers and can count the same energy more than once as it passes through multiple holders; it is not newly created energy. Pooled storage removed the ordinary destruction of individual reserves on death in the normal scenario and improved mean normal population relative to ordinary private storage, despite higher accumulated handling costs. No storage had higher normal population than any store. Inheritance retained more surplus at shock start, whereas the shared pool held only 3.68 energy on average, despite identical per-living-agent nominal capacity. The pool's immediate claims on surplus are consistent with the interpretation that it operated as resource redistribution more than as preservation of reserves for future adversity. This interpretation is supported by the low measured stock, not proof that access alone explains outcomes; deposit and withdrawal flows, prioritization, body-energy thresholds and member dynamics may contribute.

## Research implications and constraints

These results distinguish **flow management, persistence, and accumulation**. Merely providing pooled capacity and cooperative access does not guarantee a useful emergency stock. Even the higher normal population of pooling relative to private storage is not proof of a general collective advantage: the pool idealizes free spatial access and does not model institutions, ownership conflicts or opt-outs. The experiment does not separate death persistence from pooling with a full factorial; private bequests are constrained by living direct heirs, whereas the pool can support any living member. All results are exploratory and no parameters were tuned against results.

The author also identified that actual civilisations experience both predictable periodic scarcity and unexpected adverse shocks. Versions 004–006 deliberately model a one-off unannounced regrowth reduction/cessation; calling this black-swan-like describes the organisms' lack of notice, not a statistical characterization of the events. Keep these as controls. Next, Version 007 can introduce recurring seasonal regrowth variation with identical existing strategies, equal or explicitly recorded average environmental supply, varied phase and period, and repeated cycles. Later isolate seasonal anticipation, protected reserve targets, time-sensitive release policies, unexpectedly severe seasons and collective memory. In particular, distinguish a shared working reserve for current need from a separate emergency stock whose release depends on an explicit, testable policy and whose withholding also incurs opportunity costs. This should not be inserted post hoc into Version 006 to make pooling succeed. Future research should compare the allocation and foresight rules with matched resources and costs, including policy failures and no-storage controls.
