# Version 030 — Ordinary-food preservation and seasonal resilience
17 December 2026 | Concord Ethical Kernel Artificial Life Experiment

## Research question
Does permitting preservation of ordinary harvest, rather than only high-value opportunities, improve resilience? V029 showed that capacity enlargement alone was not enough because opportunities were infrequent. See the pre-trial PROTOCOL.md. This is an individual portable-processing capability available to all arms of the sharing regime, not a newly tested ethical difference or a communal store.

## Method
320 verified 400-tick runs across matched patch scales, climates, mobilisation modes, breeding rules, preservation-access treatments and seeds. All 160 opportunity-only controls exactly reproduced the V029 base population trajectory and common sampled statistics. Fixed founder and pulse signatures, annual pulse budgets, and per-tick energy and stock accounting passed. The 184 Python tests (178 inherited, six new) passed; illustrative replay passed the Node mocked DOM/canvas controls smoke test (not a browser test).

Ordinary harvest >=2 can divert at most two units of that harvest after a one-unit process cost, with energy floor 12 and private total store capacity 12. Natural date harvest+6 and effective expiry harvest+70, a modelling choice. High-value processing unchanged. Food withdrawn by expiry order; no extra input or forecast. Costs, expired/lost stock and ordinary vs opportunity-origin quantities tracked. All comparisons use same nominal resource generation, although realised harvest can differ due to behaviour and survival.

## Results
Final survival (each row 40 trials per arm, two scales and two mobilisation modes pooled):

| Climate | Breeding | Opportunity only | Both food types |
|---|---|---:|---:|
| Moderate | Unrestricted | 35/40 | 36/40 |
| Moderate | Seasonal | 40/40 | 40/40 |
| Severe | Unrestricted | 0/40 | 8/40 |
| Severe | Seasonal | 22/40 | 37/40 |

Severe seasonal: 17 matched extinctions rescued, two prior survivors lost, 20 survive both, one fails both. Joint: 12→19/20; no joint mobilisation: 10→18/20. Both use shared truthful information and high-value facilities; no individualistic ethics control is present. This is a model-specific association under fixed assumptions, not proof of the kernel or group advantage.

In severe seasonal breeding, mean first winter entrance population falls 94.53→61.27; first winter stock rises 64.05→698.27, of which 685.20 ordinary; average per-agent stock 0.678→11.40. End first winter population rises 6.72→29.65. All 40 populations survive first winter in both treatments, but population retention is much greater. Mean 400-tick population-ticks 8386.65→8411.58 (roughly flat), ending population 9.20→12.32, births 101.53→50.20. Severe unrestricted: mean population-ticks 5802.35→6503.98. Thus persistence improved without broad population expansion.

## Costs and limits
Severe seasonal treatment mean total deposits 1805.28 (1779.25 ordinary); total consumption 562.92 (554.20 ordinary), expired 664.90, lost on death 440.00, terminal stock 137.45. Processing cost 30.40→1310.05 units per run. Opportunity-derived deposits 102.03→26.02; competition over stock capacity/body space and altered movement/intake may contribute. Ordinary storage fills shared inventory often: 6186.4/8351.58 living agent-ticks (74.1%) vs 95.45/8326.65 (1.15%) previously. No capacity tweak or fee tuning.

Moderate seasonal survival stays 40/40 but population-ticks drop 13707.65→10304.40 (-24.8%); mean births 180.10→73.75. Mean costs rise 68.50→1653.60, expired 39.70→868.15. Moderate unrestricted survival increases only one net (five rescued, four harmed), population-ticks drop 14647.35→12522.10 (-14.5%). Excess unselective storing is expensive and can waste food rather than improve survival. Environment is not made more productive by processing.

## Interpretation and next experiment
Ordinary resource access changes the bottleneck. Preservation plus seasonal breeding provides a large severe survival benefit in this model; because birth and body-resource allocation are coupled, reduced reproductive expenditure and reserves may both mediate it. The results do not isolate these mechanisms or demonstrate ethics as the unique cause. Moderate climates show a substantial efficiency tradeoff. The capacity question can now be revisited under the new high-deposit ecology, but first isolate season-adaptive ordinary preservation (late-summer allocation with reduced processing during ample periods) against this unconditional policy while keeping costs, resources and breeding fixed. Explicitly track expiry, processing and population-ticks; record benefit and harm without tuning. Later test shared processing / communal reserves against equal-access individual preservation to isolate economies of scale, and eventual agrarian specialisation. Earlier versions remain unchanged.

## Reproduction
Pure Python standard library. Run python -m unittest discover -q; then python compare.py --scale fine --climate severe --out NEW_DIRECTORY --v29 PATH_TO_VERSION_029 (repeat for each scale/climate). V029 exact control data is on research-v029-results. To regenerate combined tables use the prescribed comparison folder names then python analyse.py. Example replay: python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out example_replay --verify; node test_replay.cjs before compression. Decompress replay.html.gz and open locally. All four per-batch results, founder records, opportunities, facilities, alerts, group events, population trajectories, sampled series, seasonal windows, matched contrasts and replay are preserved with source.
