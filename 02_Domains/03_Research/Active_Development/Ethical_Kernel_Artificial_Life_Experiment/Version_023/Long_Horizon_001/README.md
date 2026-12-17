# Long-horizon replication 001 — Version 023
17 December 2026 · Concord Ethical Kernel Artificial-Life Experiment.

Author question: does increasing runtime reveal progressive decline of individual actors relative to group actors? This extension changes only horizon (500 to 2,000 ticks). Original primary concentrated shared ecology, six-tick resource lifetime, cadence one, four fine/broad × independent/sharing direct-transfer strata, ten matched original seeds per arm/stratum (120 runs). 10,000 gross opportunity input units per run; all 120 survived. Conservation checked each tick; each run's first 500 population observations and all common 25-tick sampled fields exactly matched archived Version 023. No retroactive changes. Individual collection here means periodic information sharing without active recruitment or group planning; it is not a no-information treatment or a mixed population. See [protocol](PROTOCOL.md).

## Population trajectory
Mean population over each 500-tick period; excludes initial tick 0 from occupancy. Equal stratum weighting.

| Period | Periodic sharing | Targeted alert | Joint plan | Joint vs periodic |
|---|---:|---:|---:|---:|
| 0–500 | 44.422 | 44.760 | 44.672 | +0.563% |
| 500–1,000 | 41.999 | 42.172 | 42.266 | +0.634% |
| 1,000–1,500 | 42.075 | 42.190 | 42.270 | +0.463% |
| 1,500–2,000 | 41.846 | 42.261 | 42.167 | +0.769% |
| 0–2,000 | 42.585 | 42.846 | 42.844 | +0.606% |

Over complete horizon, joint had higher average occupancy than periodic in 28/40 pairs and alerts in 21/40; alerts beat periodic in 27/40. Final tick means 43.325 periodic, 41.200 alert, 43.475 joint; single endpoint fluctuations illustrate why window averages are important. No progressive separation after initial population adjustment. All 40 runs per treatment survived. Starvation deaths per 1000 population-ticks: 24.74 periodic, 24.68 alert, 24.70 joint. Recovery of concentrated opportunity input: 30.58%, 32.72%, 33.79%, respectively. Joint recovery +3.21 percentage points, roughly +10.5% relative to periodic; joint formed mean 64.625 groups/run (2,585 total). The resource recovery advantage persists but does not translate into accelerating population separation. Exact results available in window_contrasts.csv; no inferential significance claimed.

## Interpretation
Current resource and demographic constraints appear consistent with populations settling into a dynamic carrying capacity. Maximum age 100 and resource/metabolic constraints remain unchanged. Resource access improvements can support slightly higher occupancy but no surplus accumulation, investment into productive capital, or technical progress is modelled in this experiment. Group membership is temporary, not an inherited behavioural trait; runs have identical global access to their assigned mobilisation option. Separate societies are compared, not evolutionary displacement within one society. Longer runtime alone is thus insufficient to test whether group-capable organisms grow in prevalence relative to non-group organisms. Propose an explicitly mixed, heritable behavioural comparison with common environment, equal founding proportions, matched biology, allowance for cross-type information and free-riding, and record lineage survival, trait frequencies and per-capita payoffs. It must distinguish individual vs collective benefit, avoid forced or guaranteed success, and eventually evaluate accumulated communal surplus and recurring adverse conditions.

## Reproduction
Run `python extend.py --scale broad --strategy sharing --out comparison_broad_12_sharing` from this folder for each of four strata with a new output location. Original V023 archive files in parent directories required for exact-prefix validation. `python analyse.py` regenerates all window and paired data from completed batches. Raw 25-tick sampled history, exact every-tick population trajectories, opportunity episodes, invitation records and group events are retained, gzip-compressed where appropriate. 
