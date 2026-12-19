# Ethical Kernel Artificial Life Experiment — Version 042
## Preservation lifetime, reserve upkeep and deferred development
19 December 2026. Protocol recorded before execution in commit c38dd052352f93e7dd351188bfe2f53d6b81f6cd.

### Design and verification
V041 bounded deferred structural demand is retained. Only the comparative preservation extension changes from 64 to 24 additional usable ticks (not total lifetime). No other simulation rule, resource, threshold, seed, capacity or planning parameter changes. The model source differs from V041 only by its version identifier. Four geographic/mobilisation strata, two breeding calendars, three reserve policies, suppression-only/deferred pairs, 10 seeds, 400 ticks: 480 new runs and 240 same-lifetime matched pairs. Each run verifies energy/resource and lifecycle invariants and shares founder signatures, opportunity inputs, pulses and winter sequence with the archived V041 run. All 480 archived lifetime matches have matching remaining configuration fields. 120 unrestricted early-history checks (ticks 0–20) and 120 seasonal full-history checks pass. 247 unit tests pass. An independently generated 300-tick replay survives and passes verification and mocked DOM/canvas control tests (not visually inspected in a browser).

### Unrestricted breeding, per 40 runs
| Policy | Survival 64 → 24 | Mean population-ticks 64 → 24 | Final population 64 → 24 | Preservation cost 64 → 24 | Expired units 64 → 24 | Rotation-only cost 64 → 24 |
|---|---|---|---|---|---|---|
| Fixed | 40 → 40 | 10734.925 → 9505.225 | 14.775 → 15.025 | 1393.85 → 2488.625 | 39.15 → 144.825 | 411.175 → 1584.1 |
| Forecast | 35 → 35 | 13045.075 → 12409.075 | 16.025 → 14.95 | 1483.95 → 2589.275 | 40 → 162.35 | 317.6 → 1445.425 |
| Risk | 37 → 38 | 12677.225 → 12014.925 | 17.275 → 23.1 | 1505.525 → 2649.2 | 40.7 → 160.075 | 367.6 → 1531.075 |

Forecast has two improved and two lost survivals; risk has three improved and two lost. Fixed has neither. These counts prevent confusing net survival with per-seed stability.

### Seasonal breeding
All 40 populations per policy survived at both lifetimes. Mean population-ticks fixed 10734.925 → 9505.225; forecast 9737.375 → 8429.175; risk 10458.025 → 9167.525. Mean final populations 14.775 → 15.025, 10.05 → 8.25, 12.125 → 11.475. Rotation-only expenditure increases by 1172.925, 819.2 and 960.2 units respectively.

### Deferred requirement lifecycle
| Unrestricted policy | Created | Coalesced | Ready | Activated | Pending | Extinct |
|---|---:|---:|---:|---:|---:|---:|
| Fixed | 200 | 16083 | 160 | 0 | 40 | 0 |
| Forecast | 95 | 7682 | 82 | 0 | 12 | 1 |
| Risk | 124 | 9910 | 121 | 0 | 2 | 1 |
| Total | 419 | 33675 | 363 | 0 | 54 | 2 |

24,531 reviews; 0 merges, expiries, birth closures, converted requests, fulfilments or lapses. Every stock-ready closure occurs at the first early-summer tick (regime position 0). Seasonal breeding creates no deferred record. All 240 same-lifetime paired population trajectories match at every one of 401 sampled ticks, and every non-deferred statistic in complete tick histories matches; only six deferred telemetry fields differ. This is stronger than the original sampled field check. V041 similarly had no conversion.

### Structural interpretation
A capacity ceiling and a usable-stock target are not interchangeable with the rate and cost needed to sustain them. The shorter lifetime raises rotation work and its measured direct cost markedly while reserve availability at the relevant feasible review remains sufficient. The existing control system absorbs the perturbation in its upkeep workload; it does not expose the deferred conversion branch. There is no measured material advantage or disadvantage from deferred memory in this regime. Observed rotation and readiness are compatible with compensation, but the causal contribution of rotation to readiness has not been isolated; individual access and true future availability are not established by aggregate stock. Shorter retention is not universally harmful on every outcome (risk-policy endpoint population and net survival rise); population-ticks fall across all policies/calendars.

Cross-domain analogy: a production facility can have unchanged storage capacity and stock target while requiring much more inspection, replenishment, maintenance, replacement or processing to preserve the same readiness. The structural information needed extends beyond quantities to resource validity, turnover rate and the cost of sustaining a usable reserve. This is an experiment-derived analogy, not proof of general industrial behaviour.

### ESCP and possible next experiment
The activation branch is covered by unit tests but has still not been exercised by the ecological comparative trials. A plausible explanation is the existing expiry-triggered rotation mechanism. A separate preregistered ablation at the 24-tick extension (expiry rotation versus no rotation, holding other mechanisms fixed) would distinguish the effect of that mechanism from mere stock lifetime. It may still not produce conversions; no change should be made solely to force a preferred result. This would be a new dimension, not a reinterpretation of this trial.

### Reproduction and provenance
Run each of `python compare.py --scale fine --climate moderate --mode none --out comparison_fine_none` and the other fine/broad × none/joint combinations, with archived V041 tables available via `--v41` (default sibling V041). Run `python analyse.py`, `python compare_lifetime.py`, `python derive_events.py` and `python audit_histories.py`. Use `python -m unittest discover -q`; example replay command: `python run.py replay --seed 1 --steps 300 --sample-every 5 --config example_config.json --verify --out example_replay`; then `node test_replay.cjs`. Full population trajectories, sampled stats, resource episodes, windows and tick-level deferred transitions, full-history field audit, and both paired comparisons are retained. Transient per-run JSON checkpoints are not published: they are reproducible by the identical deterministic runner. Full-history audit is derived from those checkpoints rather than only the sampled tables. Source and prior versions retained separately.
