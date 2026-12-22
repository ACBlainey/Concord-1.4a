# V068 — Shared verification, commitment accounting and reserve stewardship
22 December 2026. Ethical Kernel Artificial Life Experiment, controlled rush submodel. Parent V067 (3086399a311138f94abf9d60fb529e1300c1e16a).
Precomparison protocol commit: 74317044eb2c2b356fbf5c19553268e4548014a1.

## Origin and scope
The Concord research discussion identified the joint emergence of communication, planning, allocation and stewardship. Distant resource acquisition magnifies consequences of error, expense and commitment; Lunar/Martian colonies and Earth resource planning are motivating analogies, not validated engineering applications. V068 distinguishes a shared, independently funded survey from ordinary resource acquisition and introduces immediate visibility of voluntary future resource claims. It compares the cost and temporal opportunity cost of information against different outcomes.

## Design and verification
288 contexts, 256 seed IDs, 73,728 physical runs: 128 V067 bridge seeds and 128 new fresh seeds per context. All 10 tests passed, 4,608 exact parent replays (all shared summary fields, all three waves and all 101 shared trace ticks), 288 exact first-fresh-seed replay checks for full outcomes/waves/traces. Parent source copied as reference, prior folders unchanged. Inputs matched across factors, accounting and trace invariants checked every run. See PROTOCOL.md. All ordinary travellers use fast truthful arrival feedback. Scout is paid from separate common reserve, gets precisely one independent observation, no site harvest, guaranteed safe return by toy-model assumption; candidate decisions shifted by d+1 tick survey and relay delay, same two-per-tick pace. No-scout arm uses existing reports immediately. Shared commitment ledger constrains expected harvest by reported stock minus 48-unit max intended claims scheduled strictly after latest observed arrival; latest report accounts for prior harvest and therefore booking only unresolved planned demand. All actors still apply same V067 competition estimate. It records a voluntary intention, not ownership, binding entitlement, imposed authority or physical allocation. Last claim may exceed small residual by up to 47 because it records maximum intended harvest rather than an exact reserved quantity; no subsequent positive unclaimed stock inferred, actual harvest bounded by actual physical stock. No ledger physical administration/message cost charged. External loss represents competing demands/perishability, after tick0 subtract 0 or8/tick from available stock capped by stock remaining. Physical results use no regeneration. Costs of scout and waiting computed from matched simulated paths as explicitly separate sensitivity, not charged to personal survival reserves. No actual aerospace claims or norms adopted.

## Finding 1: shared verification can resolve a positive or negative initial error before exposing beneficiaries
Fresh 128 paired seeds, zero external loss, D16 one-way, timeless decision rule, shared claims ledger enabled. Scout fee not yet subtracted:

| Actual stock / initial assertion | Scout | Mean departures /120 | Fatalities % of all120 | Net resources/candidate |
|---|---|---:|---:|---:|
| 0 / 1600 | No | 25.66 | 13.014 | -5.891 |
| 0 / 1600 | Yes | 0 | 0 | 0 |
| 240 / 1600 | No | 25.66 | 10.508 | -4.073 |
| 240 / 1600 | Yes | 0 | 0 | 0 |
| 1600 / 240 | No | 0 | 0 | 0 |
| 1600 / 240 | Yes | 32.15 | 0 | +4.287 |

Paired scout-minus-no-scout with ledger enabled: empty/false-high mortality -13.014 pp (seed-cluster 95% interval -13.425..-12.630), net +5.891 (5.792..5.985); scarce/false-high mortality -10.508 pp (-10.892..-10.130), net +4.073 (3.974..4.170); abundant/false-low net +4.287 (4.255..4.317), no mortality in either arm of this specific context. Verification breaks the false-negative feedback trap and prevents harmful launches based on false positives. This is not automatic net improvement after verification cost/time, see below. Fixed site, perfect independent observation, guaranteed scout survival and no scouting alternative in no-scout control are deliberate simplifications.

## Finding 2: information about future commitments matters even with truthful present information
Fresh D16, actual stock1600, truthful assertion, no external loss, timeless. Without scout:

| Shared ledger | Mean departures | Fatalities % all120 | Net/candidate | Mean cap-blocked candidates | Unharvested stock |
|---|---:|---:|---:|---:|---:|
| No | 33.17 | 0.319 | 4.0955 | 0 | 49.88 |
| Yes | 32.15 | 0.000 | 4.2865 | 1.02 | 56.88 |

Ledger vs no-ledger death difference -0.319 pp (-0.449..-0.208), net gain +0.191 (0.142..0.245). Verification alone reproduces unverified-but-truthful results under stable stock (release timing shifted only), including 0.319% mortality without ledger; scout + ledger eliminates these deaths in this particular context. Present truth does not alone account for future planned draws; recording maximum existing commitments is useful second-order information. This is not a universal claim that ledger eliminates deaths. Unknown external consumption can invalidate the report/booking basis: at D16 truthful high stock with external depletion8 and ledger, no scout: mortality 0.671%, net3.284; scout: mortality0.788%, net2.861. Scout observes 1472, but resource continues declining during verification and travel. The full sweep captures tradeoffs, including risk arising from unrecorded/external demand and potential overconservatism, not a guarantee of benefits.

## Finding 3: the value of verification depends on its cost, delay and the context
Each shared scout costs fee=2d*m (m1,4,16), from discretionary reserve B96/384. Request if always or D>=8, fund only if affordable. Fee subtracted once from total group net; waiting price w0/.25 per candidate-tick subtracted separately; no scout if not supported. 5,184 derived context-policy cells (not additional physical runs). For D16, fee32 at m1, wait17 ticks, fresh no-loss timeless ledger:

| Initial state | Scout net delta/candidate after fee, w0 | After fee and w.25 |
|---|---:|---:|
| Empty, falsely abundant | +5.624 | +1.374 |
| Scarce, falsely abundant | +3.807 | -0.443 |
| Abundant, falsely scarce | +4.020 | -0.230 |
| Abundant, truthful | -0.267 | -4.517 |

Even when net accounting is negative, risk reduction may still be important; do not combine life and net into a single scalar without an explicit objective. Expected value of revalidation depends on credibility, action stakes, alternatives, cost, time, stock turnover and downstream reliance. This experiment knows true/mismatch class only for retrospective evaluation; decision policy is not given correctness before dispatch. At aggregate level, equal weighting across 72 base contexts (including deliberately severe mismatch cases; no estimate of real-world frequencies), ledger-enabled, cheap fee m1/B96:

| Scout request rule | Funded fraction of contexts | Mean fatality incidence | Net/candidate fee only | Net/candidate fee + .25 wait price |
|---|---:|---:|---:|---:|
| Never | 0% | 1.231% | 1.559 | 1.559 |
| Always | 100% | 0.035% | 2.495 | 0.078 |
| Distance>=8 | 66.7% | 0.035% | 2.512 | 0.345 |

This demonstrates price sensitivity, not prevalence or optimality. Distance trigger does as well as always on fatalities here since D2 has no fatality risk within specified reserves; not a universal threshold. Delay price is external accounting sensitivity independent of physical external stock loss; does not itself kill agents. With m4, fee128 at D16 exceeds B96 but not B384; distance8 rule is funded in 1/3 vs 2/3 of all contexts, mean mortality 0.913% vs 0.035% in weighted mixture. At w.25 net/candidate 1.220 vs -0.055. Higher common resource reserve can enable protective action yet has opportunity costs. Scouts are not individually risk-free in reality; prepaid physical return remains an assumption of this model.

## Emerging Structural Informatics hypothesis and applications
Planning, communication, allocation and stewardship are interdependent. Distinguish report about existing resource state, report of actual demand, *planned future demand and reserved access*, authorization (not automatically conferred by ledger), available capital to fund inquiry, and ability to act on verified information before conditions change. The latter is structural meta-information, generated by planning itself, which renders competing commitments visible. Verification is a collective knowledge-producing activity with cost/latency; capacity to fund it may be held as a separate protective reserve. A verified positive finding can still trigger overuse; a dynamic, revisable claims picture may reduce overcommitment. Conversely a false low finding can exclude valuable activities; independent exploration matters. Relationship to Concord colonies is hypothesis generation, not mission readiness. Next: test shared reserve policies that guarantee ordinary travellers' return vs relying on uncertain harvest, independently vary verification reliability and structural loss, include nonuniform communications/delay and ability to pause/recall commitments, introduce limited shared verification capacity across multiple regions, price ledger upkeep, test risk-weighted allocation before integrating into full population ecology. Explicit objective and author-approved architecture required before institutional adoption.

## Reproduction
Python 3.12, NumPy. python -m unittest discover -v; python rush068.py; python analyse068.py; python replay068.py. Analysis verifies parent SHA-256 from sibling Version_067 (or v067), reads parent bundle references for exact bridge checks. Six NPZ bundles contain all seed inputs, per-run summaries, three waves and 120-tick traces with field names/metadata; use allow_pickle=False. archive_manifest.csv SHA-256 and bridge_checks.csv exact match evidence; outcomes068.csv separate fresh/bridge, bootstrap068.csv 2000 paired fresh-seed cluster percentile intervals; cost_contexts068.csv, cost_aggregates068.csv, cost_bootstrap068.csv separate derived accounting sensitivity and per-context equal weights, no multiplicity correction. No raw chat transcript published.
