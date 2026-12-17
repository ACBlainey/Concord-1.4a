# Version 035 — Expansion reserves and second-order planning information
17 December 2026 | Concord Ethical Kernel Artificial Life Experiment

## Research question and method
V034 exposed a conflict between the target for current operational stock (6N early summer) and birth requirement for the next organism (6(N+1)). Alex identified the need for second-order information: planning functions need knowledge of each other's intended actions, not only the current environment. See preregistered PROTOCOL.md. Four arms: V034 target-only and both-rule controls, fixed one prospective slot added to the early-summer target, and requested one prospective slot added only after an otherwise feasible birth is blocked by the reserve rule. Pending requests coalesce; any subsequent feasible successful birth fulfills the aggregate request, or the request lapses at end of early summer. Not guaranteed to original requester; no queue or individual rights allocation. Outside that window the six-tick target is unchanged. Actual resources, fees, storage, rotation, birth gate, calendar and harvesting unchanged. No emergency allowance or current weather oracle. Perfect census and zero-cost shared request flag are modelling assumptions; this is a rudimentary functional information exchange, not evidence of distributed planning or new cognitive/phenomenal capacity.

## Validation
640 400-tick runs across 2 geographies, 2 climates, 2 mobilisation modes, 2 breeding calendars, 4 arms and 10 paired seeds. All 320 V034 target/both controls reproduced exact per-tick populations and common 20-tick samples. Per-tick source, energy, stock, birth and request counter conservation verified, matched founder and pulse budgets. 211 tests passed (206 inherited and five new), including requested signal coalescence, fixed allowance boundary, expiry of request and conservation. Replay controls passed mocked DOM/canvas smoke test (not actual browser). No parameter changes after comparative runs.

## Survival after 400 ticks
| Climate | Calendar | Target only | Both (no headroom) | Fixed | Requested |
|---|---|---:|---:|---:|---:|
| Moderate | Unrestricted | 36/40 | 38/40 | 38/40 | 40/40 |
| Moderate | Seasonal | 40/40 | 40/40 | 40/40 | 40/40 |
| Severe | Unrestricted | 7/40 | 21/40 | 11/40 | 12/40 |
| Severe | Seasonal | 40/40 | 40/40 | 36/40 | 38/40 |

Each cell pools 40 matched runs. Severe unrestricted fixed vs both: six rescued, 16 lost, five survive both, 13 fail both; requested five rescued, 14 lost, seven survive both, 14 fail both. Severe seasonal fixed four formerly surviving runs lost; requested two lost. Moderate unrestricted fixed two rescued/two lost, requested two rescued and none lost. No general optimum or significance claim. Both-rule friction can restrain growth when unrestricted, and may remain beneficial in this particular environment.

## Means per run
| Climate / calendar | Metric | Target only | Both | Fixed | Requested |
|---|---|---:|---:|---:|---:|
| Severe unrestricted | Population-ticks | 6583.93 | 9080.35 | 7256.60 | 7522.43 |
| | Births | 116.47 | 174.97 | 130.53 | 134.90 |
| | End population | 3.58 | 10.47 | 4.05 | 4.42 |
| | Preservation cost | 1013.02 | 1430.85 | 1137.03 | 1167.12 |
| | Blocked births | 0 | 58.20 | 5.30 | 25.32 |
| Severe seasonal | Population-ticks | 10517.02 | 8528.38 | 9393.62 | 9112.92 |
| | Births | 96.75 | 43.30 | 77.60 | 63.65 |
| | End population | 19.27 | 8.50 | 15.65 | 14.55 |
| | Preservation cost | 1357.65 | 1030.45 | 1202.22 | 1124.67 |
| | Expiry | 45.77 | 68.42 | 48.30 | 61.58 |
| | Blocked births | 0 | 89.00 | 7.78 | 40.38 |
| Moderate unrestricted | Population-ticks | 12814.98 | 13302.25 | 13628.12 | 13673.98 |
| | Births | 247.15 | 249.28 | 258.10 | 258.77 |
| | End population | 22.65 | 23.55 | 21.90 | 25.43 |
| | Preservation cost | 1973.00 | 2031.97 | 2094.75 | 2107.38 |
| | Blocked births | 0 | 71.80 | 10.95 | 37.70 |
| Moderate seasonal | Population-ticks | 12075.55 | 9359.95 | 11847.70 | 11281.33 |
| | Births | 119.70 | 57.88 | 112.08 | 92.78 |
| | End population | 19.95 | 9.82 | 20.95 | 18.85 |
| | Preservation cost | 1613.25 | 1180.08 | 1581.60 | 1457.25 |
| | Expiry | 33.35 | 36.27 | 33.92 | 37.80 |
| | Blocked births | 0 | 94.80 | 10.60 | 48.45 |

## Signal and allowance diagnostics
| Climate / calendar | Requests | Fulfilled | Lapsed | Extra allocation fixed | Extra allocation requested |
|---|---:|---:|---:|---:|---:|
| Severe unrestricted | 19.90 | 18.77 | 1.12 | 184.93 | 111.42 |
| Severe seasonal | 34.00 | 31.15 | 2.85 | 313.93 | 194.07 |
| Moderate unrestricted | 28.15 | 25.48 | 2.67 | 288.43 | 165.32 |
| Moderate seasonal | 40.02 | 37.27 | 2.75 | 384.00 | 230.12 |

All the requested arms ended with no pending requests. Fulfillment fraction (aggregate fulfilled / opened using unrounded counts) ~91–94%. Fulfillment means a birth occurred after the aggregate pending request, not necessarily as a direct result of the request nor by the requester. Extra allocation is the sum of extra permitted net units versus original limit at each actual state, not a measured causal net savings relative to another trajectory. Requested used 38.2% fewer such units than fixed under severe seasonal conditions (194.07 vs 313.93) and had 95% rather than 90% survival, with lower total processing cost (1124.67 vs 1202.22). It raised final population 71.2% over both without headroom; fixed raised 84.1%. Both expansion treatments outperform the growth-constrained both baseline on population-ticks, but seasonal target-only already survives 100% with larger population-ticks. Allowance compatibility did not establish necessity of birth gating. Severe seasonal first winter stock per individual 11.54 both, 10.76 fixed, 11.06 requested; first winter end population 35.02, 19.20, 25.25, all 40 populations alive. Severe unrestricted first winter surviving 33 both, 32 fixed, 36 requested, but long-run survival less for both expansion policies than no headroom. Moderate seasonal population-ticks fixed +26.6% and requested +20.5% vs both, no extinctions. Moderate unrestricted requested 40/40 vs both 38/40, but severe unrestricted worse; evaluate context. The extra allowance does not increase physical capacity, only target deficit.

## Interpretation and next
An expression of prospective demand can coordinate two previously conflicting rules, and a reactive request can reduce unnecessary permitted allocation relative to a standing assumption. However, providing expansion capacity does not determine if expansion itself is desirable. In severe unrestricted cases the original friction was protective, and seasonal allowances slightly decrease observed survival. Need distinguish operational, expansion and emergency reserves; expansion quantities and timings should depend on forecast shortfall and uncertainty rather than mere feasibility. Test observed harvest-based seasonal deficit forecasting or risk-aware expansion decision separately, retaining controls and eventually introducing larger/pooled reserves to address unequal access and death losses. This is an idealized shared-information simulation, not evidence isolating collective or ethical advantage, not an ethical policy about real reproduction. Consider cross-domain second-order demand signals for resource planning, but independently validate with relevant resource types, time-indexed capacity, access and costs.

## Reproduction
Standard-library Python. python -m unittest discover -q; python compare.py --scale fine --climate severe --out NEW_DIRECTORY --v34 PATH_TO_VERSION_034 (repeat geography/climate batches with prescribed directory names); python analyse.py. Replay: python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out example_replay --verify; node test_replay.cjs before compression. Decompress replay.html.gz to open locally. Sources, matched raw records and pairwise contrasts included.
