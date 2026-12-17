# Version 021 — Communication cost sensitivity and persistent agreements
Concord 1.4a · Ethical Kernel Artificial-Life Experiment · 17 December 2026 · 0.21.0

Continues [Version 020](../Version_020/README.md) and responds directly to the author's concern that message expense may dominate the benefits of communication. See [PROTOCOL.md](PROTOCOL.md) for fixed pre-execution design. Prior one-unit communication cost was 50% of metabolism and 25% of maximum intake. Test paid, near-free (one unit each tenth attempt by individual, including dropped packets) and free (zero) against matched prior and new groups. No floating energy or altered resource physics. Actual price measured; newborn counters begin at zero and the final incomplete billing interval at death is waived. Dedicated counters verify message billing and energy conservation. Other communication mechanisms unchanged.

Persistent sector groups review the original agreement every four ticks, renew with the same identity, roles and footprint only if both independently satisfy original local consent criteria, otherwise dissolve; original exit/death conditions still apply. No re-formation cost on renewal, abstract local status exchange assumed free. No persistent relationship maintained after dissolution, no compulsory adherence, no new rewards or harvest capacity. Formation cost independently tested as zero with free reports and persistent groups. All other group rules unchanged. No calibration or false reporting in this price experiment; faithful regional reporting only. Deterministic selection of willing partners remains an abstract consent policy.

560 new runs, four fixed scarce fine/broad independent/sharing strata, reach12, 20 seeds, 500 ticks; full 3x3 price/group design including 240 archived V017/V020 factorial cells, plus V017 personal 80 reference runs, plus one new zero-negotiation arm. Sixteen exact first-seed legacy regressions with unchanged settings, matched founder signatures, per-tick conservation and new billing invariant. Stratum means and all matched seed differences retained. Primary population-ticks, secondary actual harvest, survival, costs, group duration and renewals, overlap, remote plans. No new productive assets or division of labour other than prior sector preferences. No extrapolation to actual human or machine communication costs.

## Reproduction

Python standard library: `python -m unittest test_model -q` (134 tests).
Run `python compare.py --v17 ../Version_017 --v20 ../Version_020 --scale broad --strategy sharing --out rerun`. Each stratum retains summary, aggregate, matched differences, founder outcomes, exact population trajectories, sampled histories and baseline SHA-256 hashes in its manifest. `python analyse.py` regenerates combined stratum, paired and mean contrasts. Example offline replay: broad sharing, persistent sectors, near-free messages, seed1, 300 ticks; extract `example_replay/replay.html.gz` and open locally. Regenerate with `python run.py replay --config example_config.json --seed 1 --steps 300 --sample-every 5 --out rerun_replay --verify`. Node mock DOM/canvas controls passed, no actual browser test; no visualization of individual agreements.

## Results

All 560 new runs survived 500 ticks; all archived factorial and personal reference runs also survived. 134 tests, 16 exact archive regressions, founder signatures and per-tick invariants passed. 108 stratum contrasts, 2,160 matched differences and 27 across-stratum mean contrasts retained. Changes reported as arithmetic mean of four equal-size stratum percentages, not a ratio of pooled means.

### Factorial comparison

| Agreement policy | Paid population-ticks | Near-free population-ticks | Free population-ticks | Near-free vs paid | Free vs paid |
|---|---:|---:|---:|---:|---:|
| No agreement | 19,631.89 | 21,829.08 | 21,919.88 | +11.239% | +11.692% |
| Temporary sectors | 19,340.15 | 21,426.63 | 21,490.96 | +10.853% | +11.195% |
| Persistent sectors | 19,252.01 | 21,453.66 | 21,583.78 | +11.495% | +12.182% |

Personal control: 21,974.21 population-ticks. Paid no agreement and free no agreement are V017 archives, temporary paid is V020. Other factorial modes new. Across each group policy all 80 near-free vs paid seed pairs and all 80 free vs paid pairs positive. Free vs near-free mean changes +0.409%, +0.307%, +0.614%, respectively, with mixed seed outcomes. This supports the author's concern: recurrent input expense dominates much smaller policy effects in this instantiated ecology.

| Agreement policy | Mean paid message energy | Mean near-free message energy | Realised near-free price/attempt |
|---|---:|---:|---:|
| No agreement | 3,663.25 | 167.4 | 0.0405 |
| Temporary sectors | 3,617.03 | 168.8 | 0.0416 |
| Persistent sectors | 3,596.8 | 168.8 | 0.0415 |

Near-free realised prices are materially below 0.1 because individuals die or the horizon ends before completing the next ten-attempt block; see model billing invariant, not an exact fractional charge. Cost also changes send eligibility and emergent population, so expenditure aggregates are endogenous. No free communication assumption implies zero attention, channel, processing or information verification cost in reality.

### Persistence and negotiation price

| Contrast | Population-ticks change | Positive / negative pairs |
|---|---:|---:|
| Persistent vs temporary, paid | −0.450% | 27 / 53 |
| Persistent vs temporary, near-free | +0.129% | 40 / 40 |
| Persistent vs temporary, free | +0.435% | 53 / 27 |
| Free-negotiation persistence vs paid-negotiation persistence (both free reports) | +0.809% | 56 / 23 (1 tie) |
| Free-negotiation persistence vs no agreement (both free reports) | −0.727% | 27 / 53 |
| Free-negotiation persistence vs personal | −0.986% | 21 / 59 |

Free negotiation + free reports + persistence yields 21,762.3 mean population-ticks. At free reporting price, temporary formation cost averaged 664.4 energy/run, persistent formation cost 627.1; removing negotiations eliminates this expense but leaves the behavioural opportunity costs intact. Mean ended-group duration increases 2.52 to 2.83 ticks in free reporting modes, approximately 34.9 renewals per run. Persistence remains bounded by frequent exits and local resource availability. Not a large long-lived group or a demonstration of civilisation. At free reporting, persistent paid-negotiation policy still averaged −1.523% vs free no-group, temporary −1.950%; with free negotiations the deficit shrank but remained. This does not establish a net group advantage, or a case against eventual cooperation benefits. The current group policy has small potential for productivity improvement when every individual harvests the same readily accessible energy, and a sector preference may sacrifice immediate individual opportunity even without monetary cost. All effects descriptive; no formal significance test. Population-ticks is cumulative population, not greater extinction survival in these uniformly surviving cohorts.

### Disposition and next stage

Retain paid as historical and stress-test setting, prefer free and near-free reporting for subsequent experiments unless explicitly testing expensive communication. Preserve the distinction between the energy price of encoding/transmitting a report, opportunity costs of acting on it, and the cost of forming/reviewing agreements. Low-cost information removes a strong structural penalty but does not create a productivity advantage for cooperation by itself. No post-result tuning. Introduce simple cultivated productive assets next, with soil/resource consumption, planting/tending/harvesting opportunity costs, delayed yield and equal solo/group production rules. Compare solo versus complementary activity with matched free communication, including non-coordinated controls. This tests whether productive projects with temporally separated actions can create advantages unavailable from simple sharing of foraging territory. Keep price as a configurable variable rather than assuming savings are universal.
