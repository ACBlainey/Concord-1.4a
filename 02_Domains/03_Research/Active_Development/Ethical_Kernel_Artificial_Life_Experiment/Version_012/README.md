# Version 012 — Geographic distribution and the value of collective observation

**Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026**  
Model 0.12.0. Follows [Version 011](../Version_011/README.md) and [Developmental Review 001](../Developmental%20Review%20001%20%E2%80%94%20Ethics%20Kernel%20Coverage%20and%20Information%20Sharing.md). The author identified geographically uneven resource availability as a likely reason why information on abundance and deficit regions could have greater value. See [PROTOCOL.md](PROTOCOL.md) for fixed pre-execution parameters. Prior material and information branches remain preserved.

## Geography

The same 40×28 grid is divided into 32 equal 5×7 tiles, alternating high and low renewal in a checkerboard. In the fixed map fertility is persistent; in shifting maps the two classes swap every 50 ticks, beginning at tick 51. Initial food, initial placement, carrying capacity, all agent and information mechanisms and uniform exogenous draws remain matched. No food is moved or destroyed by a swap. The fertile and poor halves have probabilities 1.75 and 0.25 times the prior base (scarce .14/.02, reference .28/.04), preserving nominal mean per tick. Actual realized regeneration is not constrained equal because full cells do not renew. Fertility classes are used for exogenous renewal and telemetry, never supplied to agents. They receive only the same local observations and first-hand reports as V011. No learning of renewal rates, strategic prediction, deliberate misinformation or changes to communication.

Two patch arrangements × two scarcity regimes × two direct-sharing strategies × five information treatments × 20 seeds = 800 new runs, 500 ticks each. 20 uniform regression runs (first seed per mode/strategy/regime, performed in fixed batches) match V011's full population histories and shared sampled fields; archived 400 uniform runs used for matched comparisons. All founder signatures match the archived conditions. Regional flow totals and information/energy invariants checked per tick. All 72 unit tests pass, five added for equal geometry, switching with no deletion, matched draws, mask isolation and invalid configs. Node replay controls passed with mocked canvas/DOM; actual browser rendering not checked. The offline example is a preselected shifting reference seed with costly truthful communication and sharing. Solid/dashed tile borders distinguish high/low renewal; they are indicators for the observer, not agent-accessible knowledge.

## Results

### Population survival (out of 20)

| Regime | Strategy | Uniform random | Fixed random | Shifting random | All perceptive treatments in all landscapes |
|---|---|---:|---:|---:|---:|
| Scarce | Independent | 17 | 3 | 16 | 20 each |
| Scarce | Sharing | 19 | 4 | 14 | 20 each |
| Reference | Independent | 20 | 20 | 20 | 20 each |
| Reference | Sharing | 20 | 20 | 20 | 20 each |

All 640 new perceptive runs survived; 117 of 160 new random runs survived (757 of 800 total). Under scarce fixed geography, random populations mostly disappear while every perceptive population survives. This establishes a strong descriptive advantage for the existing bundle of individual perception, memory and guided movement in the chosen geography, not an advantage of communication by itself. Equal nominal renewal does not guarantee equal realized resources. For example, personal-only scarce independent generates mean 40,184.6 in fixed and 42,964.7 in shifting, versus 43,513.8 for V011's uniform comparison. The fixed geography's greater loss of renewal in unharvested/full cells may mediate outcomes. Further controls would be required to isolate geography from the realized resource consequences of agent interaction.

### Mean final population (including extinctions)

| Geography | Regime | Material | Random | Personal | Free truth | Costly truth | Costly sham |
|---|---|---|---:|---:|---:|---:|---:|
| fixed | reference | independent | 29.90 | 85.50 | 87.05 | 79.55 | 79.05 |
| fixed | reference | sharing | 27.90 | 86.85 | 85.80 | 75.60 | 77.25 |
| fixed | scarce | independent | 1.10 | 41.90 | 43.05 | 39.60 | 36.10 |
| fixed | scarce | sharing | 0.85 | 35.00 | 39.30 | 35.80 | 34.90 |
| shifting | reference | independent | 47.05 | 95.95 | 92.90 | 84.10 | 83.65 |
| shifting | reference | sharing | 44.55 | 93.05 | 91.30 | 82.50 | 84.85 |
| shifting | scarce | independent | 11.55 | 44.65 | 47.90 | 45.00 | 36.25 |
| shifting | scarce | sharing | 10.35 | 43.60 | 49.65 | 43.15 | 42.20 |

### Net information benefit on cumulative population-ticks

Differences averaged across matched seeds, positive meaning larger cumulative population presence. No adjustment for multiple comparisons; these are descriptive, not proofs of a population-level causal generalisation beyond the specified model.

| Environment | Regime | Material | Free truth − personal | Costly truth − personal | Costly truth − costly sham |
|---|---|---|---:|---:|---:|
| uniform | scarce | independent | +145.10 | -1540.80 | -15.60 |
| uniform | scarce | sharing | +171.50 | -1542.50 | +210.00 |
| uniform | reference | independent | -48.95 | -3710.65 | -78.50 |
| uniform | reference | sharing | -50.15 | -3575.45 | +44.75 |
| fixed | scarce | independent | -211.55 | -1854.50 | +107.40 |
| fixed | scarce | sharing | -31.55 | -1921.75 | -155.00 |
| fixed | reference | independent | -16.30 | -3783.95 | +7.35 |
| fixed | reference | sharing | -126.65 | -3836.30 | +39.40 |
| shifting | scarce | independent | +70.20 | -1607.90 | +109.95 |
| shifting | scarce | sharing | +206.85 | -1584.20 | -12.20 |
| shifting | reference | independent | +163.70 | -3617.30 | +170.30 |
| shifting | reference | sharing | +57.00 | -3683.45 | +124.00 |

Free truthful communication has small negative population-tick effects versus personal-only in every fixed-geography comparison, and positive effects in every shifting-geography comparison. Relative to *uniform* free-truth contrasts, three of four shifting effects improve (scarce independent declines from +145.10 to +70.20). Fixed effects improve relative to uniform in just reference independent. Costly truthful communication underperforms personal-only on cumulative population in all eight new conditions. Against equally priced sham communication it exceeds sham in six of eight; actual total energy cost is not forced equal in matched runs as later contacts differ. These results are compatible with, but do not confirm generally, the author's hypothesis: changing geography seems more favourable to exchange under the chosen policy than fixed geography, but a net benefit of paid transmission over personal sensing remains absent. Neither a high endpoint population nor a small matched difference establishes reliability or universal merit.

### Geography and informational targeting

Percent values below are pooled within treatments across all 20 seeds and all movement events or population-ticks, not an unweighted average of worlds. Half the map is always high renewal. Population-presence is measured after each completed tick, excluding tick zero. High-region remote targets are chosen from an organism's stored reports; labels are telemetry-only. They may have been high or low at the moment of reporting.

| Geography | Regime | Material | Personal high-region population presence | Costly truth high-region population presence | Costly truth high-region remote targets | Costly truth movements changed by remote records |
|---|---|---|---:|---:|---:|---:|
| fixed | reference | independent | 77.54% | 78.17% | 92.30% | 0.79% |
| fixed | reference | sharing | 77.51% | 78.05% | 91.64% | 0.78% |
| fixed | scarce | independent | 74.48% | 75.04% | 87.13% | 0.94% |
| fixed | scarce | sharing | 74.45% | 75.00% | 86.36% | 0.93% |
| shifting | reference | independent | 72.16% | 72.49% | 82.24% | 0.77% |
| shifting | reference | sharing | 72.23% | 72.64% | 83.77% | 0.78% |
| shifting | scarce | independent | 61.48% | 61.12% | 63.80% | 0.88% |
| shifting | scarce | sharing | 61.11% | 61.61% | 66.77% | 0.89% |

Fixed-world perceptive populations converge behaviourally on the richer half (roughly 74–78% of observed population-presence). Under shifting geography the concentration drops to roughly 61–73%. In the fixed world, 86–92% of paid remote-guided targets are in higher-renewal regions; a strong directional association but not proof of causal improvement from communication since organisms are already concentrated there. Paid remote-guided movements from the poor half to rich half amount to a small subset of all crossings. The remote record changes fewer than 1% of movement decisions in all conditions (approximately 0.77–0.94% vs 0.69–0.81% in uniform), and the per-action mean retained observation count grows modestly, not dramatically. The movement counterfactual is only a local diagnostic, as in V011. Honest reports remain subject to time and consumption: paid exact receipt accuracy in geography is about 55–63%, slightly lower than V011's 58–64% baseline. Higher renewal is not necessarily immediate abundance. The existing messages give single-cell food quantities rather than a regional summary or inferred renewal rate. They also have range four, delay one tick, memory six ticks and strong distance/age penalties. Those limitations may explain low reach/actionability but have not been separately manipulated.

## Interpretation and next stage

The geographic contrast exposes three separable ingredients: individual response to spatial variation, access to other organisms' observations, and utility after processing and travel. The tested mechanism did preferentially convey/use observations of rich regions; it did not produce a clear net paid communication benefit. In a stable world individual local foraging may be sufficient to locate productive patches; in a changing world information could help detect new opportunities, but its usefulness depends on reliable and timely observation and capacity to interpret patterns. We should not revise the current experiment to force the expected outcome.

Proposed next controlled contrast: separate observations of **current stock** from an inferred persistent or changing **regional renewal tendency**. Allow a bounded record of repeated observations and a simple inference of renewable opportunities (not omniscient fertility labels); compare equivalent individual knowledge and shared estimates, with time, sample size and uncertainty explicitly represented. This will also lay the basis for distinguishing stale but truthful reports from genuine inference error or intentional distortion, verification and correction. Keep current fixed and shifting geographies and all previous results intact. The developmental sequence remains open to research-driven refinement.

## Reproduction and files

Python standard library. From Version_012:
```sh
python -m unittest -v
python compare.py --regime scarce --strategy independent --landscape fixed --baseline-root ../Version_011 --out fixed_scarce_independent_002
# Repeat for both landscapes, regimes and strategies using new output directories.
python analyse.py --baseline-root ../Version_011 --out treatment_contrasts_002.csv
python run.py replay --strategy sharing --config example_config.json --seed 1 --steps 300 --sample-every 5 --verify --out replay_002
node test_replay.cjs
```
Each comparison includes manifest, aggregate, per-run summary, geography and personal-control paired deltas, compressed period metrics, full population history and 6,000 founder records. Uniform comparison records are preserved in Version_011. The analysis script produces 36 matched information-versus-control contrasts including geography interactions against their respective archived homogeneous results. The manifest's full-trajectory verification flag refers to uniform regression when performed (only fixed batches, verified_uniform count gives actual count), not to new patchy histories matching uniform trajectories.
