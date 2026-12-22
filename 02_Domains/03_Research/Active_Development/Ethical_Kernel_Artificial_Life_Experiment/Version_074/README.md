# Ethical Kernel Artificial Life Experiment — V074
**Prevention versus resource-intensive protective responses**  
22 December 2026. Protocol preregistration: 7d054338bbe2efb888224611409aea8d851fc84f. Parent V073: a7528ff545780924f9242d81c2095ff1f03b6f69.

## Research question
The author identified that nonconsensual transfers trigger not merely redistribution but additional protective, investigative, adjudication, nonproductive-participation and upkeep costs. Early aid may prevent need-conditioned violations while sustaining the ability to contribute. The model measures that hypothesis, not actual societal crime rates, criminal justice spending, sentencing or policy. No raw transcripts are included.

## Results
13,824 fresh matched trajectories, 216 contexts, 64 paired seeds per context, 663,552 rounds, 19,906,560 potential pair encounters. Three distances (2,8,16), two report drift levels (0,.4), four motive conditions (truth, fixed20, need20, need100), nine policy arms. 768 exact V073 full trajectory bridges across 16 older seeds, 10 unit tests, 216 exact fresh full replays. All group, fund, escrow, individual and transfer balances validated independently. Positive reports accepted on stale information inherit the parent audit rule, so audits include stale journeys; only actual completed theft is sanctionable. The model explicitly counts security requests even when unaffordable. Aid administration is paid only when real aid is delivered. All costs and motive rules are illustrative assumptions; no deterrence, learning, real-world calibration, legal validation, coercion procedures or rights evaluation.

### Primary stressed context (D8, drift=.4, need20; 60 founders, 48 rounds; means of 64 seeds)
| Policy | Survival (%) | Wealth per founder | Theft episodes | Theft per 100 productive exchanges | Consumed overhead | Aid transferred | Gross public spend |
|---|---:|---:|---:|---:|---:|---:|---:|
| No response |40.52|46.84|4.80|3.55|0|0|0|
| Preventive aid |62.58|73.79|0.09|0.04|36.16|313.98|350.14|
| Higher-cost aid |62.79|71.65|0.33|0.15|144.06|308.98|453.05|
| Peer response |39.19|42.42|4.52|3.49|161.94|0|161.94|
| Aid + peer |60.13|65.69|1.30|0.60|301.20|258.33|559.53|
| Low-cost institution |39.48|40.73|3.95|3.03|276.88|0|288.50|
| Aid + low-cost institution |56.59|61.80|1.59|0.77|365.72|203.89|573.12|
| High-cost institution |39.66|38.14|4.67|3.54|453.06|0|457.00|
| Aid + high-cost institution |50.83|53.45|2.78|1.53|425.00|114.58|539.64|

Aid-only versus no response: theft events 4.796875 to .09375 (98.05% reduction); stolen units 24.296875 to .25 (98.97% reduction), despite harvest rising from 6483.75 to 10800 (+66.57%). Survival +22.06 percentage points (paired 95% bootstrap interval +20.62 to +23.52), operating wealth +26.95 per founder (+24.43 to +29.38); lowest initial quartile survival 15.00% to 49.27%. Compared with low-cost institution, aid-only survival +23.10pp (+21.64 to +24.53), wealth +33.05 (+30.63 to +35.44), consumed overhead -240.72 (-249.34 to -232.33), but gross treasury outlay +61.64 (+44.39 to +78.66). Thus lower net resource consumption does NOT necessarily mean lower treasury cash outflow. Low-cost institution incurred security96, audit163.38, adjudication5.88, facility11.62, separately funded usual care11.62. Aid's 313.98 transfer remains within the population initially, while its 36.16 administrative overhead is consumed. No substitution of transfer for consumption.

Adding aid while retaining low-cost institution still increases survival +17.11pp (15.47..18.75), wealth +21.07 and reduces theft events 3.95 to 1.59; care 11.62 to 3.52 participant-rounds, blocked positive opportunities 1.23 to .41, yet consumed overhead rises 276.88 to 365.72 as surviving people transact more and audits increase. Fixed security and per-transaction investigation must be accounted for separately from case-dependent demand. High-cost institution only funded 19.47% of security requests and 57.16% of audits; costly apparatus is not inherently more effective and underfunded capacity reduces benefit. No claim that aid universally lowers treasury spending or that response systems are unnecessary. 

### Boundary and control contexts
- D2 drift .4 need20: no response 82.01% survival, wealth204.12; aid-only 100%,276.52, zero theft events; gross aid outlay341.42 vs institutional low504.28 and high761.66; in this context the budget and societal advantage align.
- D8 drift 0 need20: aid-only survival 100% vs 86.54%, theft reduced to zero, treasury outlay104.78 vs low institution543.61. These are model results, not universal ratios.
- D8 drift .4 fixed20: aid raises survival 41.38% to 63.31% but theft episodes rise 30.34 to 49.61 because there are more exchanges; per 100 productive exchanges 21.98 to 21.57. Low institution reduces this rate to 13.75, at cost to survival/wealth. Aid+low institution survival53.91%, rate14.66. Thus aid repairs deprivation, not every motive. Mixed systems may have distinct value.
- D8 drift .4 need100: no response 48.93% survival and 26.95 theft acts; aid-only 62.58% and .56 acts; overhead36.20 vs low institution363.33 and high477.72.
- D16 drift .4 need20: aid-only 6.33% survival vs 7.68% no response, wealth2.44 vs7.07; theft drops 3.00 to1.56, but severe resource shortfall makes spending reserves ineffective at ensuring survival. Provision of aid does not create new resources. Regime with viability failure must be distinguished from prevention success.
- Truth-only D8 drift .4: zero theft in all arms, institutional expense remains, without improving survival absent aid. This captures assumed fixed protective infrastructure cost, not evidence that all real protective measures are useless.

## Concord relevance
Separate resource transfers, administration, loss of productive participation, baseline care obligations, excess upkeep, protection and casework. An ethical kernel may reduce downstream defensive costs in addition to directly enabling cooperative gains. Preventive mutual support can preserve contributor capacity, resource capture and future tax base, resulting in a positive feedback loop. Conversely depletion of common reserves may reduce aid and security effectiveness, creating mutual competition for shared capacity. Need-conditioned and unconditional misconduct cannot be assumed equivalent. Cost-benefit is a secondary analytic measure, not a rule that rights or access to relief depend on productive contribution. No universal causal claim about empirical human societies; the model encodes a conditional behavioral rule and invented unit costs. Next experiment: adapt protective/verification capacity to verified risk and environmental conditions, reserve and aid thresholds, fixed versus variable expenses, without perfect foresight. Measure allocation, robustness and reciprocal feedback; test against fixed-capacity control.

## Reproduction and provenance
Requirements: Python 3 and NumPy; pandas not required by archived scripts. Run `python -m unittest discover -v`, `python bridge074.py`, `python model074.py`, `python analyse074.py` in this directory. The preregistered protocol remains unchanged. Output metadata defines all columns and contexts. `outcomes074.csv` has all 216 aggregate contexts; `curves074.csv` all round means, `bootstrap074.csv` paired bootstrap contrasts, `bridge_checks.csv` exact parent matches. Reconstruct archived raw data: for d in 2 8 16; do cat results_D${d}.npz.part-* > results_D${d}.npz; done. Verify SHA256 and size in reconstructed_archives.csv. Raw arrays include initial conditions, match order, stock, drift, audit and security random uniforms, every round and all individual aggregated ledgers for all seeds and contexts. Archive manifest includes all files except itself and reconstructed (not separately uploaded) originals. 
