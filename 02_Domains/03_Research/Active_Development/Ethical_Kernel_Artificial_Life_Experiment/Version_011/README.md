# Version 011 — Individual perception and local informational cooperation

**Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 16 December 2026**  
Model 0.11.0. Follows [Developmental Review 001](../Developmental%20Review%20001%20%E2%80%94%20Ethics%20Kernel%20Coverage%20and%20Information%20Sharing.md). Previous versions preserved. This is a new epistemic branch, retaining existing material rules but disabling storage for comparison. See [PROTOCOL.md](PROTOCOL.md) for the fixed pre-execution design and parameters.

## Question and design

Does exchanging local resource observations improve accessible information, decisions and survival over equally perceptive individuals, independently of material transfer? Version 011 adds personal perception (five local cells, bounded memory of 24 cells and six-tick expiry, remembered-target movement), then local first-hand food reports. Four perceptive treatments use exactly the same perception/memory and movement algorithm: personal-only, truthful free, truthful costly (one energy per attempted packet), costly sham (no actionable payload). The original random behaviour reproduces prior controls. No extra food, fitness bonus, inherited knowledge, communication-derived private-state access, global broadcast, strategic deception, learning, forecast or planning. All perceptive organisms also observe after their turn, whether or not they send. Truthful reports represent observed state at the time of observation; accuracy at receipt can differ. The delivery/decision parameters and limitations are described in the protocol.

Two existing constant resource regimes, scarce .08 and reference .16, two material strategies independent and unconditional direct sharing, five information treatments and 20 seeds, 500 ticks. 400 runs including 80 random controls. The random controls are compared against all archived shared sampled state fields from Version 003 and additionally every population tick from Version 004 for the reference regime. Shared initial founder signatures are checked. All runs enforce per-tick accounting, occupancy and basic communication invariants. Founder IDs and baseline local-resource quartile definition are preserved.

## Results

All 400 runs and 67 unit tests completed. 80 random controls matched archived Version 003 common sampled metrics; 40 reference random controls additionally matched every population tick in Version 004. The two initial failures in newly written message tests came from manually constructed populations missing their test-only birth counters, and passed after fixture correction. No model or batch parameters were changed. Mock DOM/canvas replay control test passed; actual browser rendering not checked.

### Population survival and final population

Mean population at tick 500, all 20 seeds in each cell, including extinct worlds.

| Regime | Material strategy | Random | Personal | Truthful free | Truthful costly | Sham costly |
|---|---|---:|---:|---:|---:|---:|
| Scarce | Independent | 11.00 | 45.90 | 44.55 | 43.30 | 42.05 |
| Scarce | Sharing | 14.85 | 47.05 | 48.75 | 41.15 | 43.85 |
| Reference | Independent | 53.40 | 90.35 | 93.25 | 76.50 | 79.40 |
| Reference | Sharing | 52.45 | 87.50 | 89.20 | 79.85 | 79.65 |

All 320 perceptive runs survived to tick 500. Random controls survived in 17/20 scarce independent, 19/20 scarce sharing, 20/20 each reference treatment (76/80 total). This produces a ceiling for horizon survival in the perceptive treatments. Personal perception/memory plus guided movement substantially increases final and cumulative population against the original random policy. The three components were introduced together, not independently ablated. This is an individual capability benefit, not an ethical or information-sharing effect. Final population is only one measure; individual founder lifetimes, reproduction, crowding and cumulative population must be considered separately.

### Matched population-tick changes

Mean over 20 seeds, summed population from tick 0 through tick 500. Positive means more cumulative organism presence, not a direct measure of welfare or individual longevity.

| Regime | Strategy | Free truth minus personal | Costly truth minus personal | Costly truth minus costly sham |
|---|---|---:|---:|---:|
| Scarce | Independent | +145.10 | -1,540.80 | -15.60 |
| Scarce | Sharing | +171.50 | -1,542.50 | +210.00 |
| Reference | Independent | -48.95 | -3,710.65 | -78.50 |
| Reference | Sharing | -50.15 | -3,575.45 | +44.75 |

Free truthful exchange has small positive cumulative population effects in scarce regimes and small negative effects in reference regimes. Costly truth underperforms personal-only in all four conditions on population-ticks. It has a mixed outcome versus the paid sham comparator; the cost per packet is identical, not necessarily actual total costs (contacts and populations diverge). Truthful costly minus sham harvest is +28.95 and +431.10 in scarce independent and sharing, -156.55 and +97.85 in reference independent and sharing. Higher harvest does not necessarily yield larger final population. No claim of significant effects or robust information/material synergy is warranted on this small matched-seed exploratory design.

### Epistemic effect and actionability

| Regime | Material | Free truth remembered cells per movement | Personal remembered cells per movement | Costly truth remote cells per movement | Costly receipt accuracy | Costly movement changed by remote record |
|---|---|---:|---:|---:|---:|---:|
| Scarce | Independent | 13.30 | 12.60 | 0.63 | 63.46% | 0.81% |
| Scarce | Sharing | 13.30 | 12.61 | 0.63 | 63.56% | 0.79% |
| Reference | Independent | 13.74 | 12.97 | 0.75 | 57.58% | approximately 0.7% |
| Reference | Sharing | 13.75 | 12.97 | 0.76 | 57.52% | approximately 0.7% |

The knowledge mechanism operates: free reporting increases mean retained observations in all four comparisons, and paid truthful exchange also introduces remote observations (sham has none). In scarce regimes, free reporting provides about 2,574 first-seen reports and 832–841 reports about already known cells per world. First-seen means absent from that organism's bounded memory at receipt, not objectively unique new knowledge for the whole world. At time of selecting a remote target, paid reported food averages 6.64–6.86 units but ground truth is only 3.46–3.61. Receipt accuracy measures exact equality at receipt, not deception. Even with truthful senders, food can be consumed or regrown; the original observation remains honestly copied. Remote-source-selected targets account for about 0.8–1.0% of movement decisions, and removal of remote-sourced records from that decision's current memory changes the selected movement in fewer than 1%. This diagnostic uses the same random tie break but is not a full counterfactual without reporting; foreign reports can overwrite own observations or cause eviction. The world ground-truth data used for telemetry is not input to decisions.

### Individual outcomes and limits

Personal perception produces considerable population growth without necessarily improving founder survival: in scarce independent, mean first-winter-equivalent tick-75 survival of the original 15 lower-opportunity founders falls from 1.50 random to 1.00 personal; of the other 45, 3.40 to 2.50. There are no winters in these constant regimes: tick 75 simply retains the previous cohort comparison time. Higher population viability may reflect successful reproduction and subsequent generations rather than better survival of each founder. Full founder histories include deaths, harvest and messages, and do not exclude extinct worlds. Initial opportunity remains a weak proxy for persistent inequality.

This experiment establishes that communication can extend available observations in the model, not that it reliably improves population longevity. Communication has a real energetic cost, network range, limited recipient queue, report age, spatial opportunity costs, and finite storage. Zero-cost processing is an assumption, as is faithful reporting; receipt accuracy neither measures honesty nor allows the receiver to verify source truth. The policy uses homogeneous environmental renewal and dense local resources; the usefulness of remote reports may be limited in this environment, with the fixed short-range observation and travel/age score. That is a plausible mechanism, not a proven cause. No conclusion follows that greater information is intrinsically good or bad or that collective intelligence is absent.

## Next development

The next step should preserve the above results and distinguish truthfulness from accuracy. Before introducing deliberate misinformation, a separately labelled information-value contrast with spatially persistent versus shifting resource patches could expose when distant report information is more actionable than uniform local renewal. Use pre-specified conditions and match nominal renewal and external draws, recording actual regrowth and competition. Then introduce truthful reporting, ordinary observation errors, stale reports and defined strategic misreporting separately, with recipient verification/correction developed as distinct capabilities. The prior developmental sequence remains a research dependency map, not fixed numbering. Retain the existing material branch for later recombination and do not optimise only for favourable results.

## Reproduction

Python 3 standard library. From Version_011:
```sh
python -m unittest -v
python compare.py --regime scarce --strategy independent --baseline-root ../Version_003 --reference-root ../Version_004 --out scarce_independent_002
python compare.py --regime scarce --strategy sharing --baseline-root ../Version_003 --reference-root ../Version_004 --out scarce_sharing_002
python compare.py --regime reference --strategy independent --baseline-root ../Version_003 --reference-root ../Version_004 --out reference_independent_002
python compare.py --regime reference --strategy sharing --baseline-root ../Version_003 --reference-root ../Version_004 --out reference_sharing_002
python run.py replay --strategy sharing --config example_config.json --seed 1 --steps 300 --sample-every 5 --verify --out replay_002
node test_replay.cjs
```
Each comparison directory contains manifest, aggregate, per-run results, paired differences against personal controls and compressed founder, sampled metrics and full population trajectories. Raw comparison output is uncompressed; compress large tables with gzip -n -k. Example replay shows one preselected seed at reference renewal with costly truthful communication and material sharing; it depicts aggregate information metrics, not transmission paths or proof of benefit.
