# Version 023 — Voluntary mobilisation and joint collection
Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 17 December 2026 · 0.23.0

Continues [Version 022](../Version_022/README.md). See the fixed [protocol](PROTOCOL.md), committed with implementation and regression tests before observing full batch outcomes. Opportunity stock, intake cap, ordinary resource ecology, movement and demographic rules are unchanged in the primary comparison. 40 units every eight ticks (63 pulses, 2,520 units per 500-tick run). Concentrated resources only here. Ordinary periodic regional messages and opportunity piggyback continue unchanged in all arms; "none" means no dedicated alert channel, not no information sharing.

- **Periodic sharing (none):** exact V022 concentrated shared reference.
- **Targeted alert:** a first-hand observer at an eligible tick invites up to four peers within communication range, prioritising proximity to cache; one alert per cache, one-tick delivery; independently evaluates benefit and energy affordability. No imposed group.
- **Joint plan:** same invitations and independent assessment, plus observer and willing recipients may form a temporary group of at least two. Distinct feasible collection slots within the existing access radius are assigned from announced positions; estimated latest arrival is recorded. Members do not have to wait for others; they re-evaluate at every activation and may leave when blocked, unable to reach by expiry, depleted, or dead. Groups dissolve below two members or at expiry. Slots are intentions only, not reservations or rights against non-members. No extra resource yield, labour multiplier, power, storage or obligation is added.

Equal communication protocol in both active arms, but endogenous altered populations and positions naturally produce different alert counts. Dedicated alert transmissions and the modelled consent/response round are free; the consent round uses a synchronous pre-activation check based on participant-announced position and locally observed food. It is not a fully simulated multi-message handshake and does not enforce synchronised arrival. These are architectural simplifications, not demonstrated properties of real groups.

144 software tests (140 inherited + 4 mobilisation). Four exact predecessor seed-one regressions compare every common tick field, founder outcome and opportunity episode against V022. Predecessor source restored from GitHub, verified Git blob e3195f3d5fdc07ddcb8aab0543a1ff1a6c7038ad. Founder signatures and pulse input/location schedules checked pairwise in every run; per-tick stock and energy conservation verified. 420 runs: 240 primary (four strata, 20 paired seeds per arm), plus 180 sensitivity (three additional settings × two sharing-strategy strata × ten paired seeds × three arms). Sensitivity comparison for primary setting uses the same sharing-strategy ten-seed subset. Lifetime 12 overlaps opportunities without changing gross input; cadence changes invitation eligibility, not ordinary message cadence. At most one alert per site; this is not repeated broadcast. Seed pairing is environmental matching, not identical endogenous trajectories.

## Reproduction and retained data

Run from this directory: `python -m unittest test_model test_mobilisation -q`; `python compare.py --scale broad --strategy sharing --v22 ../Version_022 --out comparison_broad_12_sharing` (use distinct output directory where existing). Repeat scale fine/broad and strategy independent/sharing. `python analyse.py` regenerates paired deltas and aggregate contrasts. Each directory retains summaries, exact population trajectories, 25-tick sampled histories, founder and resource episode outcomes, invitation outcomes (including absent recipient), group events and manifests. Groups are recorded at end of horizon including active groups. Compressed CSVs use gzip. Example replay: extract `example_replay/replay.html.gz`; recreate with `python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out rerun --verify`. Replay controls tested using Node mocked canvas/DOM, not a real browser. Dashed white lines show active group slot intentions; red cache outlines show observer telemetry. Frame-only addition after simulations launched is independent of simulation logic. 

## Primary results — 240 runs (80 per arm)

Pooled equal-sized strata. Population-ticks are cumulative occupancy, not survival duration. Recovery percentages are fraction of 2,520 gross opportunity energy units. All 420 populations survived 500 ticks, including sensitivity runs: no extinction-rate or longevity advantage demonstrated.

| Mode | Recovered units | Recovery % | Population-ticks | Population change vs periodic | Mean starvation deaths |
|---|---:|---:|---:|---:|---:|
| Periodic | 768.66 | 30.50% | 22,268.91 | reference | 564.28 |
| Targeted alert | 847.31 | 33.62% | 22,398.11 | +0.58% | 570.43 |
| Joint plan | 874.79 | 34.71% | 22,338.95 | +0.31% | 565.35 |

Alert versus periodic recovered +78.65 units (+10.23% relative), with positive recovery in 53/80 pairs and higher cumulative population in 51/80 pairs. Joint versus periodic recovered +106.13 (+13.81% relative), positive in 62/80 pairs, higher cumulative population in 42/80. Joint versus alert recovered +27.48 (+3.24% relative; 46/80 positive pairs), but population-ticks fell 59.16 (-0.26%, only 37/80 positive pairs); total energy harvested fell 87.13 even as opportunity recovery improved, suggesting ordinary-food displacement. Starvation deaths rose relative to periodic by 6.15 (alert) and 1.08 (joint); joint had 5.08 fewer than alert. These counts reflect turnover as well as individual risk; no causal certainty.

Remote opportunity actions increased from 3.43 per periodic run (V022 exactly) to 47.14 (alert) and 50.80 (joint). Joint groups averaged 16.81 formed/run, 36.83 member slot arrivals and 427.41 energy harvested while participating. 1,345 groups formed, 1,168 had at least two harvesters, 3,617 initial member enrollments, 2,946 slot arrivals, 2,957 first harvests. Mean discovery-to-arrival delay for arrivals 1.60 ticks; discovery-to-first-harvest for harvesting members 1.59 ticks. Member energy represents a subset of gross recovery, not an incremental effect attributable to group formation. A member may harvest before reaching its intended slot.

## Sensitivity — matched two sharing-strategy strata, ten seeds each

Primary cadence/lifetime shown again on exactly the same 20-pair subset used for sensitivity, not the full 80. Differences in recovered units and cumulative population relative to periodic.

| Lifetime | Alert cadence | Alert recovery delta | Joint recovery delta | Alert population delta % | Joint population delta % | Joint vs alert recovery delta |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 1 | +103.80 | +131.05 | +1.14% | +0.82% | +27.25 |
| 6 | 5 | +49.95 | +69.45 | +0.62% | +1.06% | +19.50 |
| 12 | 1 | +46.95 | +62.40 | +0.28% | +0.21% | +15.45 |
| 12 | 5 | -4.50 | -9.00 | +0.31% | +0.63% | -4.50 |

Lifetime 12 substantially raises baseline recoverable stock (about 54% recovery versus about 29–30% in six-tick subset), reducing urgency and potential marginal advantage of recruitment. Fast targeted information consistently beats slower cadence on recovery within these comparisons, conditional on tested ecology. That advantage is smaller when opportunities remain available longer; slow alerts may fail to beat the periodic reference. Population effects do not track recovery monotonically. No inference of statistical significance and no retrospective filtering.

## Interpretation and next question

V022 demonstrated an information-to-action bottleneck. V023 relaxes that bottleneck through recipient selection and prompt invitation, without increasing food or individual extraction capacity. This produces a material recovery improvement, but does not establish general superiority of group formation itself: the incremental recovery gain is modest, cumulative population is slightly worse than alerts alone in the primary experiment, and the sensitivity results are mixed. Current shared objectives make organisms converge on the same cache; they do not yet create a resource that is intrinsically hard for a lone organism to process, lower the costs of complementary tasks, or permit pooled surplus. Hence this is only a transition from informed individual foraging to rudimentary group organisation.

Proposed next: resource acquisition with complementary tasks and real opportunity cost (e.g. handling effort, transport and collection), measured with matched total input and equal labour/energy budgets, not an arbitrary multiplier or a hard-coded ethical victory. First distinguish whether coordination avoids duplicate effort, improves harvest-to-consumption conversion, or enables a productive asset. Then test accumulation, shared stores, resilience and recurring lean periods. Longitudinal tests with genuinely differentiated survival are required for the original civilisational longevity hypothesis.
