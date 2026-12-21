# V063 — Communication scope and founding-density amplitude

21 December 2026. Research originator Alexander C. Blainey. AI-assisted implementation and analysis. Protocol registered before comparative execution (dfd67906854f02ed49cdfb37a974c124708bc126).

## Findings

960 new 400-tick simulations (3 founding sizes × 8 scope policies × 2 spatial scales × 20 seeds). 313 automated tests passed. Exact V062 reproduction of all inherited summary fields on 40 bridge observations (only policy and seed-set labels changed, new telemetry appended). 120 matched founding groups, 40 matched exogenous map/weather/opportunity and renewal groups, and 960 trace/invariant checks. Initial body energy and resource demand necessarily change with founding population, and realized density evolves rather than remaining externally fixed.

### Default-configuration reversal at common early experimental phase

Arithmetic mean of bridge and fresh within-context pooled ratios, each containing both spatial scales; primary phase ticks 1–40.

| Founding size | Board side 7 coverage | Peer range 12 coverage | Peer minus board (pp) | Fresh 95% percentile interval (pp) |
|---:|---:|---:|---:|---:|
| 8 | 47.12% | 72.10% | +24.98 | +17.35 to +27.62 |
| 24 | 73.56% | 78.97% | +5.41 | +3.52 to +6.50 |
| 60 | 84.55% | 77.44% | -7.11 | -7.71 to -5.89 |

Both seed sets agree on the sign at each founding size. This brackets a reversal between 24 and 60 founders for the inherited scope settings. The fresh seed-cluster difference-in-difference for the peer–board contrast of population 8 versus 60 is +24.19 to +34.70 pp; 24 versus 60 is +9.96 to +13.72 pp. Two scales jointly resampled per seed, 2,000 draws with no multiplicity correction. This supports a founding-population interaction at a fixed chronological/seasonal phase, but does not uniquely identify instantaneous density as the cause or identify the exact crossover threshold.

Default early geometric contact fraction:
| Founders | Board 7 | Peer 12 | Board 7 neighbours / actor-tick | Peer 12 neighbours / actor-tick |
|---:|---:|---:|---:|---:|
| 8 | 38.34% | 84.90% | 0.47 | 2.02 |
| 24 | 69.44% | 99.56% | 1.19 | 5.64 |
| 60 | 92.18% | 99.97% | 2.55 | 12.85 |

Geometric contact opportunity helps explain why near-empty boards may fail to supply fresh reports while peer reach remains available. It is not a causal mediation estimate; coverage can persist while temporarily isolated. Even when peer contact saturates, board coverage can continue improving.

### Scope amplitude and diminishing returns

Coverage (%), ticks 1–40:

| Scope | 8 founders | 24 founders | 60 founders |
|---|---:|---:|---:|
| Peer range 4 | 42.01 | 64.42 | 75.43 |
| Peer range 8 | 64.44 | 78.08 | 77.50 |
| Peer range 12 | 72.10 | 78.97 | 77.44 |
| Peer range 18 | 77.40 | 78.07 | 76.74 |
| Board side 4 | 23.45 | 42.73 | 61.20 |
| Board side 7 | 47.12 | 73.56 | 84.55 |
| Board side 12 | 62.97 | 83.92 | 88.98 |
| Board side 18 | 78.83 | 89.19 | 90.92 |

Peer scope produces strong gains with sparse founders and a plateau/slight reversal at denser founders. In the 60-founder context, increasing peer range from 12 to 18 has fresh coverage contrast interval -2.29 to -0.02 pp. At 24 founders the interval crosses zero. Board coverage increases over every tested side size in both seed sets; wider sectors can remove or reverse the apparent small-population disadvantage, e.g. board18 coverage 78.83% at eight founders, vs peer18 77.40%. This is another example of why one must specify architectural parameterization, not merely type. The radius and side geometries are not equal; increasing board side reduces number of boards and increases per-board admission contention (e.g. early 60-founder board18 evictions 45.12/1,000 actor-ticks vs board7 0.05).

### Information accessibility versus practical application

60-founder primary phase:

| Policy | Contact opportunities | Covered actor-ticks | Logical operations / 1,000 actor-ticks | Remote plans / 1,000 | Remote regional exploitation harvest / 1,000 |
|---|---:|---:|---:|---:|---:|
| Peer4 | 86.24% | 75.43% | 144.93 | 17.13 | 146.52 |
| Peer8 | 99.55% | 77.50% | 174.61 | 10.89 | 95.98 |
| Peer12 | 99.97% | 77.44% | 179.75 | 7.03 | 55.36 |
| Peer18 | 100.00% | 76.74% | 181.90 | 3.54 | 27.80 |
| Board4 | 56.32% | 61.20% | 369.57 | 9.80 | 73.78 |
| Board7 | 92.18% | 84.55% | 324.05 | 6.55 | 62.09 |
| Board12 | 97.59% | 88.98% | 296.53 | 4.87 | 51.00 |
| Board18 | 99.34% | 90.92% | 284.47 | 2.98 | 31.41 |

At 60 founders the peer4 rate of remote plans exceeds peer18 by 4.83x, and the remote regional exploitation harvest rate by 5.27x; the latter are specific types of recorded remote actions, not all food acquisition or decision quality. For every founding size, the fresh peer18 minus peer12 intervals for the primary-phase remote planning and remote exploitation harvest rates are negative. Board18 raises coverage, while the 60-founder remote planning and harvest intervals vs board7 are negative. These findings support disentangling reach, availability, locality/relevance of observation, uptake, and actual use. They do not prove more information is inherently bad: payload selection, local opportunities, competing travel choices and movement may contribute. An explicitly post hoc pooled check of total harvest found near-identical early total harvest at 60 founders between peer4 (2,506.94) and peer18 (2,504.90) per 1,000 live actor-ticks; board7 2,502.57 and board18 2,512.79. Thus less remote exploitation was not equivalent to a major loss of overall harvest. See exploratory script and table. No selection of architecture by only coverage or plans is warranted.

### Full horizon and resilience

Default peer12 exceeds board7 full-horizon coverage at all three founding sizes (85.00 vs 69.37%; 85.61 vs 74.16%; 82.26 vs 78.35%). The initial 60-founder board advantage reverses over life cycle, matching V062. In the initial 60-founder population the scope sweep yields wide and mixed final survival outcomes, while many 8/24-founder cells reach 95–100% horizon survival. Neither more communication coverage nor more remote exploitation establishes a consistent survival advantage. Ecological competition changes with initial size and realized populations often converge over the longer horizon. Costs are logical operation proxies, not priced resource/energy expenditure.

## Reuse implications and next investigation

The next design should evaluate scenario-dependent communication policies rather than enforce monotonic expansion of reach. A possible local rule is minimum sufficient scope as judged by measured contact scarcity, fresh information availability and decision relevance. Board and peer should be retained as independently configurable options, with actual costs, resource consequences and fallback readiness evaluated later. A suitable V064 would test locally available signals (contacts, freshness, report usefulness) and selection/switching policy against the fixed-scope controls, without privileged knowledge of global population or future environment. Alternatively first run a mechanism control to test size/distance relevance at fixed coverage. No normative Concord mechanism is adopted solely on these observations.

## Reproducibility and provenance

Python 3.12, NumPy. From this directory: `python -m unittest discover -q`, `python run063.py`, `python analyse063.py`; optional post hoc `python exploratory063.py`. 48 bundles of 20 simulations retain 401-tick selected traces, full end statistics, 20-tick sampled full telemetry, founder/lifetime/opportunity/facility histories and exogenous/founder signatures. They are not full world-state snapshots. `TRACE` in run063.py defines columns. `bridge063.json.gz` contains 40 exact V062 summaries and previous bundle SHA-256 values verified against the archived manifest. Existing V062 modules copied unchanged except the capacity assertion in publication057.py parameterized to actual sector size; default size 7 remains identical. Reach observer reads living coordinates at end of tick only, does not supply new inputs to agents or consume RNG, and checks cumulative contact/coverage partitions. Geometry is same-sector or within Manhattan radius, not actual payload access. Zero-denominator conditional coverage and bootstrap draws are undefined and excluded. All prior versions remain unchanged; protocol retained verbatim. No raw conversation transcripts archived.
