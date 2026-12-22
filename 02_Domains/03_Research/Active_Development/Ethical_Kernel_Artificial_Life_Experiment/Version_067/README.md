# V067 — Truth, timeliness and feedback in a distant-resource rush
22 December 2026. Ethical Kernel Artificial Life Experiment, controlled rush submodel. Parent V066 (de3608edd980c5cb35dfb1c898bb73ad1d711b2e).
Main protocol committed before comparisons: 63a826c534918e4b2ae12dff53d9fc3d3ce767a1. Separate no-success control protocol committed after primary result, before supplement: 0b69cc6d3288c580a568729bc9bf71bfbceb830c.

## Origin
An observation of very large resource abundance can warrant a costly journey. If the assertion is inaccurate, a traveller who has committed scarce survival reserves may be unable to return. Moreover, truthful initial information can change its own referent: first movers deplete the resource, so later arrivals face different conditions. Timely positive and negative outcomes form a dynamic feedback system. Historical motivation (not model calibration): Library of Congress, Searching for the Gold Mountain (https://www.loc.gov/classroom-materials/immigration/chinese/searching-for-the-gold-mountain/) describes disappointed prospectors and stranded migrants; its historical newspaper description (https://www.loc.gov/item/sn84026973/) notes depletion of workable deposits. No reality or death-rate reconstruction, attribution of intentional deceit, or inference of a particular real-world casualty count.

## Design and verification
61,440 primary matched runs over 240 contexts, 30,720 separate S1 runs over 120 contexts, 256 seed IDs each (total 92,160 evaluations, not independently sampled populations). All 11 unit tests passed; exact first-seed replay of all 360 contexts (summary, waves, full trace). Same paired exogenous input signature across main and supplement, per-run and independent analysis checks: resource conservation, survivor/death and reserve accounting, all 120 candidate decisions, complete wave and tick trace checks, reporting gates and time ordering. Earlier ABM unchanged (independent controlled collective-excursion submodel). 120 potential travellers released in pairs over ticks0–59; distance costs reserve energy, fixed harvest cap48, no dynamic re-routing/recall, protected home fallback. Initial stock 240/1600, low/high initial assertions reversed or true, renewal0/4, travel distance2/8/16, five report feedback regimes and two timestamp rules. Source misstatement is supplied as condition, not model of deliberate moral intent. Reports from actual arrivals carry observed post-harvest stock and whether harvest exceeded planned round-trip expenditure; return-only excludes those who fail to reach home. All feedback content included is truthful at observation. Timeless rule discounts anticipated competitors during travel but not report age; aged includes elapsed age via common competition allowance. This is a rough policy not oracle/optimal depletion forecast.

## 1. Travel commitment modulates consequences of false information
Primary: low capacity 240, zero renewal, age-blind/timeless initial-only information. False assertion 1600 compared with truthful 240.

| One-way travel ticks | Initial report truth: mean deaths % of all 120 | Initial report inflated: mean deaths % of all 120 | Inflated net resources per candidate |
|---:|---:|---:|---:|
| 2 | 0 | 0 | -2.00 |
| 8 | 0 | 21.84 | -12.76 |
| 16 | 0 | 43.41 | -18.48 |

At D2 both assertions cause all 120 to depart (same individual forecast cap); wasted journeys but home reached in this stylization. At D8/16 truthful low report inhibits departure entirely under the modeled competition allowance; false high triggers 116.41 and 89.14 average departures. D16 false-minus-true fatality incidence +43.41 pp, 95% paired seed-cluster interval +42.86..+43.98. D16 truthfulness effect minus D2 truthfulness effect has same interval. With all_fast D16 false high still has 10.51% fatalities due to prior commitments; delay8 15.88%, return-only 22.04%; paired all_fast minus initial_only -32.90 pp (-33.39..-32.42); versus all_slow -5.38 pp (-5.56..-5.19); versus return_only -11.54 pp (-11.82..-11.25). Fatality incidence is simulation-only, not real migration rate. Death is a direct modeled consequence of insufficient reserve for the return, not inevitable real-world consequence. At D16, time-aware planning also reduces false-high departure and fatalities before first feedback can arrive (2.38% vs 43.41% on initial-only). These are policy-dependent, not universal numerical ethical weights.

## 2. Truthful information can trigger changes that invalidate it
Primary truly abundant 1600 stock, zero renewal, D16, truthful, timeless. Initial-only wave outcomes (40 eligible per wave; percentages among candidates in each wave, not conditional on travel):

| Release wave | Fatality incidence | Empty arrival incidence | Net resources / candidate |
|---|---:|---:|---:|
| 0–19 | 0.088% | 0.127% | +11.804 |
| 20–39 | 39.922% | 64.102% | -16.525 |
| 40–59 | 45.830% | 73.613% | -20.062 |

Acting on reports depletes the stock, changing the truth at time of arrival. Conditional waves illustrate late-mover disadvantage without an initial lie. Same truthful initial resource:

| Feedback | Departures /120 | Fatality incidence (all candidates) | Net / candidate | Feedback-driven departures /120 |
|---|---:|---:|---:|---:|
| Initial only | 89.14 | 28.61% | -8.26 | 0 |
| Return only | 55.57 | 11.20% | -0.63 | 7.77 |
| All slow (8 ticks) | 43.82 | 5.20% | +2.04 | 7.84 |
| All fast (1 tick) | 33.14 | 0.32% | +4.09 | 7.75 |
| Positive relay (1 tick) | 33.14 | 0.32% | +4.09 | 7.75 |

Paired all_fast vs initial_only mortality difference -28.30 pp (-28.77..-27.84); vs all_slow -4.88 pp (-5.11..-4.64); vs return_only -10.88 pp (-11.18..-10.60). Fast feedback creates both launch and stop signals; later trips may use updated information. Already departed agents cannot be recalled. The difference between return and relay combines delay and selective loss (survivor-only); equal-lag comparison at D8 helps isolate delay. Renewable cases also show substantial effects, but renewal4 can restore stock and modulate losses. With D16 high-stock truthful all_fast aged, death 0%, net +2.16 vs timeless 0.32%/+4.09; conservative age accounting preserved stock and traded some utilization for risk reduction. No unique optimum without explicit objectives. All uncertainty from paired seed inputs, not external history.

## 3. Negative feedback may be indispensable when successful scouts cannot exist
Main tested 240/1600 stock cells: all_fast vs positive_relay net and death contrasts exactly zero across contexts. Positive reports include post-harvest remaining stock, so can carry an effective negative stock message even while describing a successful journey. Do not infer all negative feedback is dispensable; every main site starts with enough for at least one successful journey. To test correction when success cannot occur, separate S1 preregistered after main: actual stock0 or12, false initial1600 vs truth, renewal0, same other factors. Empty site, far distance16, false high, timeless:

| Feedback | Departure count /120 | Fatality incidence | Net / candidate | Negative reports delivered (mean) |
|---|---:|---:|---:|---:|
| Initial only | 89.14 | 45.96% | -20.29 | 0 |
| Positive relay | 89.14 | 45.96% | -20.29 | 0 |
| Return only | 49.19 | 25.32% | -11.21 | 18.80 |
| All slow | 35.98 | 18.43% | -8.21 | 35.98 |
| All fast | 25.39 | 13.06% | -5.79 | 25.39 |

All_fast minus positive_relay fatality -32.90 pp (-33.39..-32.39); net +14.50 (+14.38..+14.63) per candidate. All_fast vs return_only -12.26 pp (-12.58..-11.96). Negative reports enable stopping even where no positive outcomes can exist. Yet near one-quarter of candidates depart before correction reaches origin and residual mortality persists. Positive-only feedback is self-sealing when successes never occur; return-only reporting is selected by survival. The partial correction is not permission to knowingly expose travellers to risk; preventative independent verification, ability to abort, return reserve and safety constraints remain distinct safeguards.

## 4. False negative and absent-feedback loops
At true stock1600, D16, false initial report240, all policies abstain from targeted travel in this model because the anticipated share is insufficient. No reports are generated even though resource remains, so feedback alone cannot correct this false negative. Conversely a positive false report may generate activity which eventually reveals error at potentially great cost. Both are relevant ethical/informatic failures: opportunity exclusion and exposure to avoidable harm. The design has no independent scouts or other ways to discover; this is a boundary case emphasizing why new feedback must not rely entirely on successful action.

## Implications for Structural Informatics
Separate truth at timestamp, freshness on receipt and expected truth at action/arrival; trace report provenance, observed conditions, action commitments, residual resource and positive/negative outcomes. Communication can cause the system state to change. Value of verification rises with dependency, irreversibility, exposed reserves, decision stakes, cost of error and correlated number of recipients; distance is a proxy for commitment here, not universal measure. More complete, timely negative signals and independent channels can be essential. Accurate reporting is not sufficient without updating; silence after a failure is not evidence of success. A report of success carrying residual scarcity may already perform negative-information function. An evidence loop needs independent sampling/revalidation when reports condition participation itself, lest a false negative remain self-confirming. Next experiments: verify-before-commit and priced scouts, protected return reserve vs risk, report queues of already committed demand, ability to warn/abort en route, positive/negative selective channels, group reserve/planning and full ecology integration. No constitutional or normative rules adopted solely from model values.

## Reproducibility and artifacts
Python 3.12/NumPy. Run python -m unittest discover -v; python rush067.py; python analyse067.py; python rush067_supplement.py; python analyse_supplement067.py; python replay067.py. NPZ files use allow_pickle=False. Four main and two supplement bundles include parameters, input arrays with SHA-256 signature, all per-seed outcome vectors, three release-wave outcome vectors, 101-tick traces of stock, arrivals, departures, physical returns/deaths, harvest/travel accounting, sent/accepted feedback and last report. Field names in per-file metadata and source. Every seed input, full run summary and tick/wave result retained. Archive manifests identify digest and run count. Primary and supplement analysis tables separate; waves departures_per_120 normalizes to full 120-equivalent, wave candidate count is 40/run; death and empty rates denominated in wave potential candidates. Bootstrap 2,000 paired seed IDs, non-adjusted descriptive intervals, not population-level external validity. Some analysis-script bookkeeping issues corrected before final outputs; primary simulations unchanged, supplemental source adds only explicit false_high/source and batch options; all earlier parameter combinations unchanged. All source and data archived; no raw chat transcript published.
