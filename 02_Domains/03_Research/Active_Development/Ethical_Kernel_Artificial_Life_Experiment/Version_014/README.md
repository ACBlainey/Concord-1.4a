# Version 014 — Geographic scale, communication reach and actionable information
Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026 · 0.14.0

Continues [Version 013](../Version_013/README.md). In V013 communicating regional stock estimates did not consistently outperform sharing individual food observations. This version compares two separate factors: the spatial scale of renewal patches and the distance over which the same one-packet communication rule operates.

See [PROTOCOL.md](PROTOCOL.md) for pre-execution parameters. Same 40×28 hard-boundary landscape, fixed scarce renewal (.08 mean, .14 high and .02 low). Fine geography has 32 checkerboard tiles of 5×7; broad geography has four tiles of 20×14. Both have exactly 560 cells of each renewal class. Same initial positions and food, exogenous environmental draws, and all individual and material-sharing rules. All treatments use the same four-by-four regional learner, not the hidden fertility grid. Communication range is Manhattan 4 or 12; the receiver remains randomly chosen from the eligible local recipients. The price per send is unchanged; the number of feasible sends can change. No reports reveal hidden renewal, phase or global state. The optimized long-range recipient enumeration preserves the x/y ordering of the previous loop and therefore the random choice rule.

2 scales × 2 ranges × 2 material strategies × 6 information treatments × 20 seeds × 500 ticks = 960 runs (240 exact-repeat V013 configurations and 720 modified configurations). All outcomes preserved. Primary endpoint cumulative population-ticks (includes tick zero); survival, harvest, final size, founder survival, costs and communication use secondary. No claim that population counts alone measure welfare, resilience or ethics.

New telemetry measures attempted-send distance, raw and regional target distances upon valid receipt, fractions outside the local radius, novelty and distance of selected remote targets. Regional targets are bin centres, not directly observed cells; the regional novelty metric counts a bin not in the nonexpired own observations or remote bin cache at receipt, not necessarily novel truth. Raw novelty uses prior exact cell cache; these two rates are not equivalent and should not be compared as absolute measures of information quantity. Distance and novelty telemetry do not alter decisions. The local counterfactual for changed movement holds the current retained observations fixed, rather than replaying an alternate history.

## Reproduction

Python standard library. Run `python -m unittest test_model -q` (83 tests). To reproduce a subgroup (with V013 baseline archives), e.g. `python compare.py --baseline-root ../Version_013 --regime scarce --landscape fixed --strategy sharing --scale broad --reach 12 --out rerun`. All histories run with per-tick verification. `python analyse.py` checks personal range invariance and creates the matched within-group contrasts and factorial interactions from the eight result folders. Gzip CSV archives preserve sampled histories, per-tick population traces and founder outcomes; each batch has an aggregate, full per-run summary, paired differences versus personal and matched V013, and manifest with archived baseline hashes. Extract with gzip for use. Model replay example: broad, range 12, scarce, sharing, regional costly, seed 1, 300 ticks; decompress `example_replay/replay.html.gz` and open offline. Or regenerate with `python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out rerun_replay --verify`. Node control smoke test passed with mocked DOM/canvas; no live browser verification.

## Results

All 960 populations survived the 500-tick horizon. All 240 fine-range-4 simulations reproduced V013 full per-tick population and common sampled metrics exactly, plus 40 fine-range-12 personal runs matched the same archive. All 80 personal range-invariance checks across both scales and both material strata matched full per-tick population and sampled metrics. All founder signatures matched. No extinction separation, so population-ticks are an intermediate ecological outcome, not measured differential longevity.

### Population-ticks: treatment effects vs personal learning (%)

| Scale | Range | Material | Raw free | Regional free | Raw costly | Regional costly |
|---|---:|---|---:|---:|---:|---:|
| fine | 4 | independent | +1.42% | +0.96% | -7.65% | -8.57% |
| fine | 4 | sharing | +0.07% | -0.78% | -8.79% | -9.30% |
| fine | 12 | independent | +1.63% | +1.09% | -10.76% | -9.69% |
| fine | 12 | sharing | -0.44% | +0.87% | -11.27% | -11.70% |
| broad | 4 | independent | -0.13% | -0.13% | -7.78% | -8.17% |
| broad | 4 | sharing | -0.22% | -0.34% | -7.94% | -7.63% |
| broad | 12 | independent | -0.40% | +0.04% | -9.49% | -9.30% |
| broad | 12 | sharing | -0.13% | +0.11% | -9.64% | -9.34% |

Unweighted mean of the four group percentage contrasts at range 4 vs 12: free raw +0.285% vs +0.166%; free regional −0.072% vs +0.528%; paid raw −8.039% vs −10.292%; paid regional −8.415% vs −10.005%. All eight paid group means in each paid treatment were negative against personal; every matched individual seed pair was negative. Free regional at range 12 was positive in all four condition means, but only 47/80 seed pairs, with a small mean effect. Increasing range improved the free regional vs personal contrast in all four groups (mean population-tick improvements +27.20, +39.40, +346.45, +103.25 for fine independent, broad independent, fine sharing, broad sharing, positive pairs 12, 12, 13, 14 of 20 respectively). The standard deviations of paired differences are 725, 204, 747, 218, respectively; no claim of statistical significance. Paid regional vs sham averaged −0.585% at range 4, +0.018% at range 12; paid raw vs sham −0.177% and −0.293%. See [treatment_contrasts.csv](treatment_contrasts.csv) and [factor_interactions.csv](factor_interactions.csv) for all 64 contrasts and 80 interaction rows, including pair counts and standard deviations. The improvements do not establish a direct material preservation benefit or a universal optimal range.

### Geography beyond communication

Personal-only population-ticks fine vs broad: independent 20,724.0 vs 23,035.0 (+11.2%); sharing 21,017.8 vs 22,985.4 (+9.4%). Same nominal renewal, but realized independent renewal 39,490.5 vs 43,929.8, and sharing 40,134.2 vs 43,931.5. Broad geography concentrated population presence in high-renewal cells (about 81.7% for both material strategies vs 74.2–74.4% fine). Moreover broad geography increased the gap in founder survival to tick 75: initial high vs low renewal founders, independent 11.8% vs 2.9% (fine 5.1% vs 4.1%), sharing 10.2% vs 2.6% (fine 6.8% vs 5.2%). Group aggregate improvement therefore does not imply improved outcomes for disadvantaged starting positions. These cohorts are reclassified per scale, not matched individual treatments or evidence of intentional exclusion.

### Novelty versus influence

Unweighted averages of within-group ratios across both scales and material strata:

| Metric | Range 4 | Range 12 |
|---|---:|---:|
| Free regional mean sender-recipient distance (cells) | 2.90 | 7.74 |
| Free regional target-centre distance on receipt | 4.94 | 8.48 |
| Free regional received bins novel | 34.12% | 62.68% |
| Free regional movement changed | 0.64% | 0.28% |
| Free raw target distance on receipt | 3.18 | 7.83 |
| Free raw reports outside local sensing | 88.80% | 97.79% |
| Free raw movement changed | 0.80% | 0.24% |
| Paid raw mean attempts / energy cost | 3126.34 | 3651.95 |
| Paid regional mean attempts / energy cost | 3104.18 | 3663.85 |

Longer-range communication increases information novelty and reach, but fewer decisions change. The modest positive free regional effect is compatible with the possibility that some rarer decision changes are more useful, but this is not established causally by the observational movement counters. Costly treatments spend more energy because additional recipients are available, even though price per packet is unchanged. Fixed per-packet cost, uniform random recipient choice, short-lived raw reports, bounded memory and distance-penalized immediate movement limit the interpretation. Regional estimates are biased stock samples, not forecasts of renewal. An arbitrary centre can misrepresent a region. Broader patches do not guarantee accessible benefits to initially disadvantaged individuals. No conclusion about long-run civilisation resilience can be drawn from these 500-tick survival-saturated trials.

## Next step

Before introducing group planning, consider a minimal individual multi-step objective: commitment to a destination based on a valid report, with continuing local feeding and a stop/abandon rule using only personal observations and energy. Keep the original one-step heuristic as a control and separate personal planning from communication. Compare equal-cost truth and sham, measure actual arrivals, harvest, decision changes, abandonment and founder outcomes. Alternatively, targeting messages to requests for useful information would be a separable architecture and should not be bundled with destination commitment. A more complete evaluation space is not by itself sufficient for productive action; the evidence here motivates testing a mechanism that converts spatial knowledge into temporally extended behaviour. All negative and null outcomes retained without tuning.
