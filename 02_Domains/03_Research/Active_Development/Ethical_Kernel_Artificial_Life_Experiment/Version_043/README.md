# Version 043 — Rotation ablation, deferred development and programme pause
Concord Ethical Kernel Artificial-Life Experiment, 19 December 2026. [Protocol](PROTOCOL.md) registered before execution (commit 83f972b9554f9ec46547c881372e3dd938aea0c3). Prior versions unchanged.

## Design
Only the expiry-aware rotation setting is switched off relative to V042; preservation extension remains 24 further usable ticks, capacity 12 per existing organism. Three planning policies (fixed, latest-winter forecast, risk-sensitive forecast); suppression-only and bounded deferred memory; two scales, two mobilisation modes, two breeding calendars, ten matched seeds, 400 ticks. 480 new runs, 240 within-regime matched pairs, 480 seed/scale/mode/calendar/arm matched V042 rotation contrasts. No retuning. Model code differs from V042 only by version identifier. Local archived V042 model, comparison runner and summary/founder/pulse/trajectory inputs verified against published Git blobs.

## Results
Each row pools four strata, 40 pairs per policy. Population-ticks include tick zero; per-run means. Within V043:

| Calendar | Policy | Surviving without → with deferred memory | Population-ticks without → with | Final population without → with | Preservation cost without → with |
|---|---|---|---|---|---|
| Unrestricted | Fixed | 20 → 30 | 5352.275 → 5581.025 | 1.525 → 2.575 | 1064.375 → 1114.85 |
| Unrestricted | Forecast | 29 → 32 | 8774.85 → 9092.55 | 14.7 → 17.225 | 1584.075 → 1640.4 |
| Unrestricted | Risk | 24 → 31 | 6935.6 → 7278.7 | 21.75 → 23.65 | 1313.85 → 1376.825 |
| Seasonal | Fixed | 20 → 20 | 5352.275 → 5352.275 | 1.525 → 1.525 | 1064.375 → 1064.375 |
| Seasonal | Forecast | 20 → 20 | 5389.85 → 5389.85 | 1.725 → 1.725 | 1029.875 → 1029.875 |
| Seasonal | Risk | 20 → 20 | 5358.325 → 5358.325 | 1.525 → 1.525 | 1041.775 → 1041.775 |

Unrestricted matched survival transitions: fixed 10 gains, zero losses; forecast four gains, one loss; risk seven gains, zero losses. Total 73/120 versus 93/120, 21 gained and one lost (net +20, +16.7 percentage points). Population-ticks rise 4.27%, 3.62%, 4.95% in the three policies; positive/negative/equal pairs 21/7/12, 16/9/15, 17/12/11. More births as well as slightly more starvation deaths; not a demonstration of individual longevity or welfare.

## Rotation comparison
V042 expiry rotation had survival 40/35/38 unrestricted, 40/40/40 seasonal for either deferred architecture. V043 no rotation has 20/29/24 and 30/32/31 unrestricted for suppression/deferred, 20/20/20 seasonal for both. Deferred memory partially compensates for the loss of rotation, but does not restore V042 survival. All V042 unrestricted policy means have more population-ticks than their V043 equivalent; V043 upkeep is cheaper but expiry much greater. Unrestricted suppression-only mean expiry fixed 144.825→1076.65, forecast 162.35→1565.725, risk 160.075→1286.05. Seasonal mean expiry also rises sharply. No rotation events or cost in any V043 run. These are conditioned contrasts, not independent subjects; no claim of inferential significance.

## Deferred lifecycle
| Policy | Created | Coalesced | Stock-ready | Activated | Pending | Extinct | Converted fulfilled | Converted lapsed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Fixed | 178 | 7196 | 28 | 114 | 30 | 6 | 106 | 8 |
| Forecast | 83 | 5396 | 25 | 53 | 2 | 3 | 48 | 5 |
| Risk | 116 | 5930 | 25 | 86 | 0 | 5 | 79 | 7 |
| Total | 377 | 18522 | 78 | 253 | 32 | 14 | 233 | 20 |

20,730 review events; no merges, deferred expirations or birth closures, and no pending converted requests. All 253 activations and all 78 ready closures occurred at early-summer regime position zero. Converted requests directly prompted 2,344 extra stock units in allocation telemetry. Fulfilment means a subsequent successful birth closed an aggregate pending request; not proof of an additional birth uniquely attributable to the original request, an individual's intent or allocation of rights. 233/253 converted requests fulfilled; no activation in seasonal breeding (no record created). 157/240 pairs have identical full population trajectories (120 seasonal, 37 unrestricted). Full-history comparison records 17,826 population-tick differences and 3,096,042 non-deferred field differences across 240 pairs; field counts are repeated correlated tick observations, not independent evidence.

## Interpretation and pause
Previously, even shorter preservation lifetime left rotation-protected stock ready when a physically infeasible requirement regained feasibility. Under the same short lifetime, removing rotation exposes the formerly unreachable activation branch. Retaining a demand while it is infeasible, then re-evaluating live conditions, now improves aggregate survival and cumulative population in all three unrestricted policy means. Removing rotation nevertheless reduces survival compared with V042; deferred memory is a conditional fallback, not a replacement for physical reserve maintenance. The outcome supports an interaction of explicitly modelled mechanisms, not emergent ethical agency, general moral effects or rights-based authority to restrict birth. The activation has been exercised without altering the deferred algorithm or adding resources. This closes V039–043 naturally. Pause model iteration to compare the full programme with the constitutional Ethical Kernel and plan modern matched ethical-mechanism ablations.

## Validation and reproduction
All 480 simulations verify invariants, founder/pulse/weather signatures and zero rotation. All 120 early unrestricted pair checks and 120 seasonal full-history checks pass. All 247 inherited unit tests pass after restoring the local inherited legacy_compare.py dependency, omitted unintentionally from the V042 published archive (initial discovery failed to import test_model; no model or trial changes). Include that dependency in V043; do not silently alter past versions. A separate 300-tick replay survives with verification and mocked DOM/canvas tests; not visually inspected. Run each of fine/broad × none/joint via `python compare.py --scale fine --climate moderate --mode none --out comparison_fine_none --v42 ../V042` (adjust directory accordingly); then `python analyse.py`, `python compare_rotation.py`, `python derive_events.py`, `python audit_histories.py`. Run `python -m unittest discover -q`; replay command as in V042 with new example config. Transient deterministic checkpoints are not published; reconstruct them using comparison runner. Published outputs contain per-tick population histories, sampled statistics, window outcomes, founders, resource episodes, events, matched contrasts and tick-level deferred lifecycle and field audit.
