# V066 — Persistent resource identity and the travel–quantity boundary
22 December 2026. Ethical Kernel Artificial Life Experiment, controlled expedition submodel. Parent V065 (1f872ea7b80c69f09b3c7aad2fd25c1714c83e3c).
Protocol committed before comparative runs: 2a16306c9cc7eb63a2d842cef976abd11b35ebb4.

## Origin and design
An orchard's location and potential standing capacity can remain useful after the observation of its stock ceases to predict harvest. Quantity and distance interact with the planning horizon and replenishment rate. An old low-stock report is negative evidence, not a permanent prohibition, and an old high-stock report is not guaranteed present abundance. V066 isolates these distinctions in a stochastic single-expedition decision model, not an additional population/survival version of the main ABM. See PROTOCOL.md.

800 factor contexts, 256 seed IDs, four policies, 819,200 policy-context-seed decisions using 102,400 physical scenario-seed harvest prefixes (400 physical contexts, each shared by the two horizons and four policies). All nine unit tests passed; matching, forecast re-computation, horizon, conservation, carry-cap and baseline equivalence checks passed. Replicates share random draws within seed across all factors; not 819,200 independently sampled environments. Paired cluster intervals quantify Monte Carlo variability only, not uncertainty of model assumptions. V065 and earlier ABM unchanged; no bridge reproductions claimed for the separate submodel.

Agents have a time-zero observation of a persistent resource location, capacity and stock. Resource units transition stochastically between full and empty; fixed slow and fast turnover with same stationary expected fill (.6). Local fallback, distance cost, fixed carry and extraction limits, and finite turn budgets apply equally. Policies: expire complete record at age20; split retains structural map/capacity but uses stationary stock prior after expiry; aged retains old report and incorporates age and transit into transition-model forecast; stale treats old stock as arrival stock. All choose the positive predicted net excursion duration (or local fallback), not realized future outcomes. No regeneration oracle: agents know turnover probabilities, not random realizations. Stochastic forecasts use mean-stock approximation. Beyond TTL the expire policy cannot target an unknown site in this single decision window (no fresh scouting); this is an explicit information-access constraint.

## Finding 1: magnitude, turnover and planning horizon shape conditional actionability
Primary contexts: report age30/60, 48-tick horizon; mean realized net relative to home fallback, split. Pooled across low/high initial stock, ages, slow/fast turnover and 256 seeds per context. Distances are one-way ticks, capacities resource units.

| Capacity / distance | 3 | 6 | 9 | 12 | 15 |
|---:|---:|---:|---:|---:|---:|
| 8 | 0 | 0 | 0 | 0 | 0 |
| 16 | 17.79 | 10.90 | 3.62 | 0 | 0 |
| 32 | 33.73 | 26.18 | 21.70 | 17.15 | 7.57 |
| 64 | 46.35 | 37.48 | 28.59 | 21.98 | 17.47 |
| 96 | 59.99 | 51.13 | 42.39 | 32.90 | 22.73 |

Zero means no expedition selected (not proof resource value zero; hindsight may yield gain). Some cells include trips only in one turnover condition; never interpret pooled positive mean as a universal threshold. Example C96,d15,age60,fast: 16 ticks harvesting, 30 ticks travel, 96 collected, 35 net in every sampled seed; both low/high reports. Slow C96,d15,age60,low: 18 harvest ticks, mean +7.84, 7.4% negative net; high +14.22, 0% negative. At C32,d15 and age60 fast, +14.34/+14.26 (low/high). Longer horizon allows long trips (H12 cannot complete d>=6 excursion by construction); H12 split mean gain 2.174 vs H48 19.985 across same old contexts. This is a conditional planning feasibility/cost surface, not a causal discovery that long plans always improve outcomes. It demonstrates that pruning solely by age or distance can exclude valuable structural knowledge under explicit constraints.

## Finding 2: structure and transient state have different effective lifetimes
Actual stock fraction on hypothetical arrival, averaged across capacity and distance contexts in each turnover/age/fill, 256 shared seeds:

| Turnover / report age | Initially low | Initially high | Gap (percentage points) |
|---|---:|---:|---:|
| Slow 2 | 29.9% | 74.9% | 45.0 |
| Slow 12 | 36.9% | 71.6% | 34.7 |
| Slow 30 | 45.8% | 67.8% | 22.1 |
| Slow 60 | 53.4% | 63.8% | 10.4 |
| Fast 2 | 55.3% | 62.0% | 6.7 |
| Fast 12 | 59.4% | 59.7% | 0.3 |
| Fast 30 | 59.9% | 60.0% | 0.1 |
| Fast 60 | 59.9% | 59.8% | -0.1 |

The last gap effectively zero within Monte Carlo variation. Same location/capacity with fast state turnover retains virtually no old state signal at ages30/60 but useful structural information. Slow turnover retains state signal beyond arbitrary age20 TTL. Decay is specified by transition mechanism and arrival delay (1-p-q)^(age+distance), not inferred universal law. Mean absolute error as fraction capacity in slow age30: split 13.04%, aged 7.59%, stale 19.27%; fast age30 split/aged 7.87%, stale 29.78%. Aged has known correctly specified probabilistic transition law, not inferred from experience. Stale uses original report at arrival and ignores time in transit. Forecast error is not action value.

## Finding 3: old negative evidence can still support a decision not to travel
A concrete boundary case: slow turnover, capacity64, distance9 one-way, age30, horizon48. The split policy discards both low/high original amounts and predicts +7.42 on a 7-tick harvest excursion for both; realized results:

| Original report | Split mean net | Split negative net incidence | Aged selected duration | Aged mean net |
|---|---:|---:|---:|---:|
| Low | -1.11 | 55.86% | No expedition | 0.00 |
| High | +7.66 | 0% | 8 harvest ticks | +10.63 |

The age-adjusted policy preserves the old negative indication as partial evidence, avoids an average loss in low condition, and exploits the old positive indication when high. The true post hoc best net in the low context averages +2.99, so not all low cases are worthless; avoiding all trips may forgo opportunities. Example is an explicitly selected illustration from pre-specified full grid, not independent hypothesis test. Negative signal does not need to remain literally true to have decision value; its remaining predictive power relative to prior can alter the action. Aged is not risk-optimal (overall slightly higher fraction of negative decisions than split). At C64,d9 pooled primary cells aged vs split mean net improves +.757 (paired 95% percentile interval .676.. .840); negative net probability difference -7.04 pp (-7.7..-6.2). Across all primary contexts behavior differs in direction; do not generalize this particular example.

## Finding 4: retain the structure; contextualise the state
All old report contexts (age30/60), H48:

| Policy | Mean net | Trip fraction | Negative net fraction (all decisions) | Mean hindsight regret |
|---|---:|---:|---:|---:|
| Expire | 0.000 | 0% | 0% | 20.821 |
| Split | 19.985 | 54.0% | 1.02% | 0.835 |
| Aged | 20.107 | 55.5% | 1.36% | 0.713 |
| Stale | 19.570 | 52.0% | 1.68% | 1.251 |

Split-expire net +19.985 (19.897..20.072); aged-split +.122 (.109...135); aged-stale +.537 (.515...559). Aged-split negative-net difference +.34 pp (.3.. .4); lower regret can coexist with more losses. Slow turnover aged-split +.244 (.219...269), fast same action and net exactly. The distinction matters most when the old report still changes a decision, e.g. near a planning boundary. Fast delivers more resource renewal during extraction and greater pooled net than slow, even at same stationary expected occupancy; risk and reward also depend on turnover, not just stock or age. No universal recommendation to retain everything or to discard state after a fixed time; storage/verification costs not priced. Prior model no scouting makes expiry baseline zero for old records, not a universal estimate of costs of expiry.

## Structural Informatics implication (candidate design principle)
An information item can contain independently expiring layers: identity/location and potential; observed state with its timestamp and evidence; estimated current/arrival state with uncertainty; renewal dynamics; deployment feasibility; options eliminated or prioritised. Information evaluation is action- and scenario-dependent. Distance is not sufficient for strategic relevance: larger capacity, renewal, storage/transport and planning resources can offset travel costs. Negative evidence can retain a conditional planning effect even when old. Expired state is not verified absence; structural change invalidates assumptions only with appropriate evidence/uncertainty. Preserve provenance and uncertainty instead of relabeling old stock as current. Subsequent experiments should vary site persistence and revalidation, estimated/not oracle turnover, information/memory search costs, blind rediscovery, travel risk and reserve thresholds, and then integrate into the ecological ABM (multi-organism decisions, competition and logistics/infrastructure). No civilizational or normative mechanism established by this isolated result.

## Reproduction and archive
Python 3.12 and NumPy. From this directory: python -m unittest discover -v; python expedition066.py; python analyse066.py. results_slow.json.gz and results_fast.json.gz retain all seed IDs, uniform-array signature, physical factor contexts, per-seed arrival stock and complete feasible harvest prefixes, all four forecasts and both horizons' chosen durations. Every counterfactual policy return can be reconstructed from shared prefix without extra random effects. contexts066.csv contains all 3,200 policy-context summaries; forecasts066.csv contains all receipt stock/forecast diagnostics; aggregates066.csv and bootstrap066.csv paired seed-cluster results; archive_manifest.csv SHA-256 for physical evidence files. Hindsight reference is computed after simulation and never used in policy. Stochastic assumption that stocks are independent items with known turnover, static structure and no competition; extraction is rate-limited, no spoilage/transport failure or financial cost beyond specified toy costs. No external data or raw conversation transcript published.
