# V065 — Negative information: conditional truth and use
22 December 2026. Ethical Kernel Artificial Life Experiment. Parent V064.
Protocol committed before comparison: e81cc7e619731ff8bd1147f0189261404fa0fa52.

## Origin and question
An observation can contain multiple distinguishable attributes: resource amount, location, age, effective travel cost, present exploitation value, structural/location knowledge, future planning value, and negative or exclusionary evidence. A known depleted area may help a searcher redirect resources to other options. A stale positive observation is not itself a verified negative observation; ignorance is not observed scarcity. A remote large resource may justify preparations even when smaller distant resources do not. V065 isolates the low-resource transmission and use dimension, not long-horizon structural maps or geographically extensive resource projects.

## Design and verification
480 matched 400-tick runs; four treatments × 3 founder sizes × 2 scales × 20 seeds. Fresh 2101–2110 and V064 bridge 2001–2010. All 323 tests passed. All 60 baseline bridge runs reproduced every shared summary field and every shared trace field exactly (except seed-set label), parent result SHA-256 verified. Matched founder/exogenous signatures and per-tick invariants verified. See PROTOCOL.md. Low-send reserves 25% of scheduled slots for a sufficiently recent local estimate <=2 mean resource, falls back to the original richest report if no eligible observation; unchanged admission gates. Low-use applies negative evidence only to tie-breaking between equally good highest immediately sensed options when no active plan; opportunity movements are untouched. Existing positive selection and local sensing retain priority. Low-both combines the two. No global truth or route oracle used in policy. Passive calibration compares reported and actual whole-bin food at receipt; actual food only used in observer. Time of newest sample is only a proxy for age of aggregate observation, which can include older samples.

## Finding 1: low-stock reports are frequently reliable, especially at high starting density
Fresh seeds, 400 ticks, mixed-send + warning-use arm:

| Founders | Low reports received | Actual low on receipt | High reports received | Actual high on receipt |
|---:|---:|---:|---:|---:|
| 8 | 3,110 | 78.59% | 9,787 | 75.69% |
| 24 | 5,643 | 79.92% | 11,149 | 62.91% |
| 60 | 6,383 | 86.20% | 6,144 | 54.51% |

At high founder count the receiver may have more confidence in a report of low resource stock than in one of high stock. Bridge mixed+use confirmations: 76.5/74.2%, 77.6/64.7%, 86.3/54.7% (low/high). Conditional confirmation is not marginal information value: prevalence, sample-selection bias, depletion, regrowth, sample quantity and location can explain differences. No unconditional base-rate observer recorded; not an estimate of predictive lift over a prior or sensitivity/specificity. Realized populations change over the horizon. The low threshold is <=2 and high >=4; middle is distinct. Do not interpret low as zero or rich as guaranteed future abundance.

60-founder fresh age and distance breakdowns (same arm, classification upon receipt):

| Newest sample age | Low n | Low confirmation | High n | High confirmation |
|---|---:|---:|---:|---:|
| 0–5 ticks | 4,707 | 88.3% | 4,324 | 57.1% |
| 6–12 | 1,199 | 80.0% | 1,161 | 51.3% |
| 13–20 | 477 | 81.6% | 659 | 43.4% |

| Distance to region boundary | Low n | Low confirmation | High n | High confirmation |
|---|---:|---:|---:|---:|
| 0–3 | 1,968 | 88.7% | 1,857 | 52.5% |
| 4–7 | 2,330 | 87.0% | 2,156 | 54.9% |
| 8+ | 2,085 | 82.9% | 2,131 | 55.8% |

The age pattern is conditional, not a universal degradation curve, and distance relates to potential action cost rather than directly implying report inaccuracy. Both classes and all bins, including middle, retained in receipt_calibration065.csv. Warnings themselves only use age <=8 and bin distance <=6. Diagnostic 13–20 age reports not actionable warnings in this controller.

## Finding 2: negative information can alter search without sacrificing immediate observed harvest
Fresh full horizon:

| Founders | Baseline actionable warning coverage | Mixed+use warning coverage | Low-use only overrides | Mixed+use overrides | Mixed+use implicated warning confirmations |
|---:|---:|---:|---:|---:|---:|
| 8 | 2.88% | 5.85% | 156 | 345 | 252/349 |
| 24 | 4.51% | 8.18% | 283 | 538 | 393/541 |
| 60 | 7.28% | 11.24% | 170 | 344 | 284/349 |

Actionable warning coverage = end-tick live actor-ticks with one or more policy-eligible reports; warning evaluation/override additionally requires no plan, non-opportunity decision and tie for highest immediate food. Low-use alone can act on negative information that emerges from the existing rich-selection channel, when even the richest observed mean is low. Mixed sender substantially increases low-report fraction and warning coverage; adding sender to warning-use raises override rate at all founder counts (fresh 95% paired intervals +1.62..2.42, +1.32..2.51, +1.15..2.10 overrides/1,000 actor-ticks). 1,227 fresh overrides in mixed+use vs 609 low-use-only, 1,239 implicated warning instances, of which 929 confirmed low at the decision time. Every override tied the originally selected move on immediate capped food as verified per decision. No guarantee future food improves; reports can mislead. The alternative was chosen from equally good immediate moves, not a monetary opportunity cost estimate. Reverse-direction/in-zone escape changes do not prove a search would otherwise enter a depleted region. Sender slots and packet budget unchanged, but admitted attempts may vary from novelty gates. Full-horizon mixed+use rate of actual attempts per 1,000 actor-ticks 160.11,168.58,166.91 vs baseline 158.18,165.04,166.33.

## Finding 3: behavioural value is measurable, downstream net benefit not yet established
60-founder fresh full horizon:

| Treatment | Warning override count | Total harvest / 1,000 live actor-ticks | Starvations / 1,000 | Final survival |
|---|---:|---:|---:|---:|
| Baseline | 0 | 2301.42 | 12.73 | 17/20 |
| Low-send | 0 | 2277.09 | 13.38 | 15/20 |
| Low-use | 170 | 2313.67 | 12.69 | 17/20 |
| Low-both | 344 | 2307.86 | 12.90 | 17/20 |

At this size the paired 95% seed-cluster percentile interval for low-both minus low-send total harvest is -9.89..+81.75 per 1,000, final survival -10..+30 pp. Baseline vs mixed+use total harvest intervals cross zero for all founder sizes; same for starvation. The fresh 24-founder factorial interaction for total harvest is positive (+8.83..+35.67 per 1,000), but bridge point interaction is slightly negative (approximately -4.4), small seed clusters and multiple comparisons make this exploratory. At 60 founders bridge survival is 18/20 baseline, 16/20 low-send, 15/20 low-use, 17/20 combined; do not infer a stable survival ordering. Sending negative information without an explicit use rule may displace other valuable information (possible mechanism, not established). Negative-use rule does not affect resource decisions backed by forward plans or direct observation, so intervention occurs on a small proportion of all actor-ticks. These data indicate distinct information type and a functioning use mechanism, not equivalence of negative and positive utility.

## Implications for Structural Informatics and continuation
Distinguish persistent resource identity/location (tree exists) from observation of transient state (fruit amount, time observed), state-confidence at action time (uncertainty plus arrival delay), exploitation feasibility (travel, energy, quantity), option elimination (search guidance), future strategic value (scale and logistics), and contingency value. These are potential separate attributes or derived contextual valuations, not a single global score. Do not discard negative reports as inherently worthless; no universal positive/negative budget allocation established. The receiver's own task and alternative choices are essential. A future controlled negative-information experiment should establish predictive lift over local priors and cost-sensitive counterfactual benefit (rather than confirmations alone); vary negative quota and decision weight, compare times/distances, do not let a warning become permanent exclusion. Separate persistent location/potential from expiring quantity; test long-distance large renewable stands under planning horizons sufficient to reach them, with travel costs, replenishment, stock and discovery age independently varied. Later evaluate independent long-range information exploration floors (V064 proposed). No normative Concord rule adopted from this experiment alone.

## Reproducibility
Python 3.12, NumPy. Run python -m unittest discover; python run065.py; python analyse065.py from this directory. 24 compressed bundles ×20 runs, 401-tick selected traces (run065.py TRACE), 20-tick sampled complete statistics, summaries, founder/lifetime/opportunity/facility outcomes, not full world states. Bridge reference summary/trace compressed with manifest checks against parent archived sibling Version_064 (or local v064). Analysis script records diagnostic cell counts and paired outcomes/bootstraps; no multiplicity adjustment. Ten fresh seed clusters pooled across both maps. All previous versions preserved, no raw chat transcript published.
