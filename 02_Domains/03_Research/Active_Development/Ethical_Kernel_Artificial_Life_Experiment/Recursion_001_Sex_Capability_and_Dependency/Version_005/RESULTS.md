# Recursion 001 / Experiment 005 — Results
27 December 2026 | A.C. Blainey / Concord developmental simulation
Protocol committed before execution: 7071115b04edcd2fe4741447193d860ad524986d.
Historical predecessor: 452a4847d9bb55c2d8800e213307ed8239e78e3f.

## Execution and integrity
28 designs x 2 regrowth ecologies x 48 matched seeds (8201–8248) x 500 ticks = 2,688 trajectories. H = homogeneous adult harvest capability 4; A = overlapping reproductive-class harvest capability distributions (means 3/5, higher variance also). These are synthetic assumptions, not a validated model of humans or gender. The protocol defines all parameters; original code, every seed's outcomes, complete aggregate time series and life records are retained. 576 historical controls reproduced exactly. All 2,688 trajectories passed genealogy, ledger, material/labour and compensation checks; 112 new exact independent replay checks passed. Split 32 discovery/16 holdout; paired percentile bootstrap exploratory intervals, not multiplicity-corrected confirmatory tests. Endpoint survival means at least one living organism at tick 500; it does not guarantee reproductive viability. Matured offspring counted only if born early enough to reach maturity (<=476). Means and ratios use analysis script definitions.

## Adaptive readiness
At H/.16, fixed25 versus adaptive buffer1 respectively: 37/48 vs 42/48 extant; both mature reproductive classes 28/48 vs 34/48; mean endpoint population 7.10 vs 8.08; eligible matured 76.94 vs 81.42; care fulfillment 99.13% vs 99.08%; standby time 18,730.62 vs 7,484.79 (60% reduction); proportion of activated worker ticks with work 32.41% vs 66.41%. Adaptive1 activated 42.34% of eligible willing role ticks. Standby difference discovery -11,817.50 [-13,313.75,-10,332.74], holdout -10,102.50 [-12,134.78,-8,209.28]. Survival difference +3.125 percentage points [-12.5,18.75] discovery, +25 [0,50] holdout; apparent survival benefit not established as robust. H/.24 all survive, care 99.72/99.71%, standby 41,931.46/13,174.17 (69% cut). A/.24 fixed25/adapt1 survival 75/81.25%, fulfillment both 99.32%, standby 23,447.92/8,856.25. A/.16 10.42/6.25% survival; efficiency gain does not imply universal survival gain. Buffer 0/1/2 survival H/.16 77.08/87.50/79.17%; A/.24 77.08/81.25/68.75%; A/.16 8.33/6.25/2.08%. The extra escalation mechanism never triggered in any run, with trajectories identical to adaptive1. This is a finding about the tested conditions only.
Readiness and useful service are different capacity variables; reserve potential labour with low standby cost where appropriate. The historical aggregate demand signal is assumed free, and forecast divisor six and buffer dial are modelling choices. Dormant skills do not decay.

## Information precision versus value
A/.24 previous-demand only, 10% current poll, full current poll respectively: forecast absolute error/actual request ratio 35.65%, 89.48%, 18.85%; care fulfillment 99.32%,99.25%,99.23%; poll time 0,622.04,5685.58; total overhead 8856.25,10508.92,13956.62; extant 39/48,37/48,34/48. Full polling survival difference vs prior-demand only is 0 pp [-18.75,18.75] discovery and -31.25 [-62.5,0] holdout, not a robust survival effect. Sparse current polling under this particular conservative max forecast rule is noisy and can overactivate. H/.24 forecast errors 26.35/73.43/13.37%, all survive, matured 246.69/242.52/239.44; overhead 13174.17/17489.54/26502.67. Better precision need not improve the actual decision enough to justify its cost. The result does not show sparse polling generally fails; sampling, estimator, timeliness and costs matter.

## Reciprocal provision
A/.24 fixed25 unpaid vs direct2 vs pool2: endpoint survival 36/48,39/48,46/48; population 9.21,12.42,14.46; eligible matured 113.33,115.21,142.17; care fulfillment 99.32%,99.37%,99.19%. Direct vs pooled claims paid 67.62%,78.88% (mean claims 735.38,965.46; mean paid 502.90,762.46). Fixed pool vs no pay: paired survival +12.5 pp [3.125,25] discovery,+37.5 [12.5,62.5] holdout; mature +23.28 [8.15,38.47] discovery,+39.94 [20.87,58.13] holdout. Mature role-member starvation per 1000 scheduled mature actions 7.80→6.51; nonmember 6.92→7.75. Role starvation difference discovery -1.53 [-2.19,-.89], holdout -.81 [-1.50,-.16]. Membership is a descriptive grouping, not randomized donor/recipient status. This is a conditional transfer benefit accompanied by a burden elsewhere. Direct/pool differ in eligibility and reserve floors (16 parental, 24 pooled) so pooling per se is not isolated. No energy is created by transfer; parents' own or peers' existing excess resources fund payments under stipulated willingness. Care is never withheld if payment cannot be made.

## Compensation dial
A/.24 adaptive pool with requested 0.25,0.5,1 unit per completed nonparent service unit: matured 120.85,145.90,155.71; population 12.00,15.27,17.46; survival 83.33%,89.58%,89.58%; both mature classes 79.17%,85.42%,87.50%; claims 415.94,996.31,2096.42; paid 370.25,775.29,1198.71; claim fulfillment 89.45%,78.08%,57.34%. These are contingent claims, not enforceable guaranteed wages. Increasing requested amplitude increases realized material but reduces fulfillment. Adaptive pool2 vs unpaid adaptive1: matured +28.88 [16.56,41.41] discovery,+26.25 [10.43,42.19] holdout; survival +6.25[-12.5,25],+12.5[-12.5,37.5]. Fixed pool2 highest observed survival in this ecology; differences uncertain. A/.16 adaptive pool4/2/1 survival 18.75/8.33/10.42%, vs unpaid 6.25%; H/.16 75/79.17/66.67 vs unpaid 87.50%. No universal optimum established. Nonlinear feasibility and scarcity sensitivity argue for context-responsive payment amplitudes subject to sustainable contribution and need.

## Capability and burden
A/.24 fixed pool2: 75.88% of paid material received by adults with harvesting cap<=3, 3.72% contributed by that group; adaptive pool2 77.11% vs 3.51%; low-cap group performs 73.57% of role work vs 50.11% in adaptive1 unpaid. This is a consequence of opportunity-cost assignment and synthetic capability variation; not a claim of natural sex-based occupational aptitude. Role and compensation rules do not use reproductive class. Reciprocal provision supports the work of low-harvest individuals while the algorithm may concentrate their workload. Workload, consent, autonomy, rights, actual transfer benefit and stability of providers/donors must remain distinct metrics. Unpaid workers were not denied child support. No changing profession preference, skill acquisition, transport, independently metered historical communication, or learning model yet. Donor willingness is stipulated, not inferred from lived behaviour. No real-world social policy conclusion can be derived from these simulated results alone.

## Next experiment
Investigate adaptive reciprocity: donor reserve/contribution amplitude, worker need and burden, payment reliability, and concentration versus rotation of opportunity-cost-based dispatch. Include independent controls, matched seeds and multiple scarcity/resource conditions. Distinguish aid warranted by dependency from reciprocal payment for work undertaken; no care denial, imposed occupational assignment, or reproductive permission rule. Test both groups' viability, not merely aggregate survival.

## Full aggregate matrix
All 48 seeds; all measures in summary.csv.

| Regrowth | Design | Extant % | Matured | Care % | Standby time | Total overhead | Paid units | Claims paid % |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 0.16 | H_fixed10 | 77.08 | 77.98 | 97.80 | 6894.58 | 6894.58 | 0.00 | — |
| 0.16 | H_fixed25 | 77.08 | 76.94 | 99.13 | 18730.62 | 18730.62 | 0.00 | — |
| 0.16 | H_fixed25free | 72.92 | 85.88 | 99.18 | 0.00 | 0.00 | 0.00 | — |
| 0.16 | H_adapt0 | 77.08 | 80.00 | 98.89 | 3746.04 | 3746.04 | 0.00 | — |
| 0.16 | H_adapt1 | 87.50 | 81.42 | 99.08 | 7484.79 | 7484.79 | 0.00 | — |
| 0.16 | H_adapt2 | 79.17 | 78.69 | 99.37 | 10350.42 | 10350.42 | 0.00 | — |
| 0.16 | H_adapt_poll10 | 75.00 | 81.56 | 98.98 | 8532.50 | 8965.38 | 0.00 | — |
| 0.16 | H_adapt_poll100 | 70.83 | 75.69 | 99.04 | 7230.00 | 11090.79 | 0.00 | — |
| 0.16 | H_adapt_escalate | 87.50 | 81.42 | 99.08 | 7484.79 | 7484.79 | 0.00 | — |
| 0.16 | H_fixed_direct2 | 75.00 | 75.17 | 98.88 | 19123.33 | 19733.25 | 304.96 | 61.60 |
| 0.16 | H_fixed_pool2 | 72.92 | 73.21 | 99.15 | 18227.29 | 18805.08 | 288.90 | 58.19 |
| 0.16 | H_adapt_pool4 | 75.00 | 77.77 | 98.96 | 7460.42 | 7820.62 | 180.10 | 70.45 |
| 0.16 | H_adapt_pool2 | 79.17 | 82.83 | 99.24 | 7837.29 | 8527.58 | 345.15 | 60.88 |
| 0.16 | H_adapt_pool1 | 66.67 | 75.85 | 99.20 | 7440.83 | 8350.04 | 454.60 | 43.45 |
| 0.16 | A_fixed10 | 8.33 | 31.23 | 95.96 | 4401.67 | 4401.67 | 0.00 | — |
| 0.16 | A_fixed25 | 10.42 | 29.58 | 98.32 | 11092.71 | 11092.71 | 0.00 | — |
| 0.16 | A_fixed25free | 14.58 | 34.52 | 98.31 | 0.00 | 0.00 | 0.00 | — |
| 0.16 | A_adapt0 | 8.33 | 31.31 | 97.74 | 1726.25 | 1726.25 | 0.00 | — |
| 0.16 | A_adapt1 | 6.25 | 28.06 | 97.81 | 3630.83 | 3630.83 | 0.00 | — |
| 0.16 | A_adapt2 | 2.08 | 26.58 | 98.00 | 5213.96 | 5213.96 | 0.00 | — |
| 0.16 | A_adapt_poll10 | 8.33 | 28.52 | 98.37 | 4270.00 | 4430.25 | 0.00 | — |
| 0.16 | A_adapt_poll100 | 8.33 | 28.12 | 97.49 | 3776.04 | 5321.04 | 0.00 | — |
| 0.16 | A_adapt_escalate | 6.25 | 28.06 | 97.81 | 3630.83 | 3630.83 | 0.00 | — |
| 0.16 | A_fixed_direct2 | 10.42 | 30.06 | 98.03 | 12131.67 | 12365.21 | 116.77 | 59.84 |
| 0.16 | A_fixed_pool2 | 12.50 | 32.67 | 98.44 | 12194.38 | 12513.88 | 159.75 | 77.40 |
| 0.16 | A_adapt_pool4 | 18.75 | 37.54 | 98.06 | 4630.62 | 4835.38 | 102.38 | 83.51 |
| 0.16 | A_adapt_pool2 | 8.33 | 36.23 | 97.87 | 4513.12 | 4883.79 | 185.33 | 74.67 |
| 0.16 | A_adapt_pool1 | 10.42 | 36.88 | 98.36 | 4646.88 | 5150.04 | 251.58 | 52.58 |
| 0.24 | H_fixed10 | 100.00 | 248.12 | 98.98 | 14837.50 | 14837.50 | 0.00 | — |
| 0.24 | H_fixed25 | 100.00 | 241.90 | 99.72 | 41931.46 | 41931.46 | 0.00 | — |
| 0.24 | H_fixed25free | 100.00 | 259.90 | 99.71 | 0.00 | 0.00 | 0.00 | — |
| 0.24 | H_adapt0 | 100.00 | 254.17 | 99.70 | 8425.62 | 8425.62 | 0.00 | — |
| 0.24 | H_adapt1 | 100.00 | 246.69 | 99.71 | 13174.17 | 13174.17 | 0.00 | — |
| 0.24 | H_adapt2 | 100.00 | 248.98 | 99.66 | 17954.79 | 17954.79 | 0.00 | — |
| 0.24 | H_adapt_poll10 | 100.00 | 242.52 | 99.71 | 16182.29 | 17489.54 | 0.00 | — |
| 0.24 | H_adapt_poll100 | 100.00 | 239.44 | 99.67 | 13656.25 | 26502.67 | 0.00 | — |
| 0.24 | H_adapt_escalate | 100.00 | 246.69 | 99.71 | 13174.17 | 13174.17 | 0.00 | — |
| 0.24 | H_fixed_direct2 | 100.00 | 236.75 | 99.74 | 43595.42 | 45816.08 | 1110.33 | 66.90 |
| 0.24 | H_fixed_pool2 | 100.00 | 246.25 | 99.62 | 45323.33 | 47799.71 | 1238.19 | 68.20 |
| 0.24 | H_adapt_pool4 | 100.00 | 250.29 | 99.67 | 13581.88 | 15128.88 | 773.50 | 83.97 |
| 0.24 | H_adapt_pool2 | 100.00 | 251.71 | 99.70 | 13682.92 | 16241.12 | 1279.10 | 68.48 |
| 0.24 | H_adapt_pool1 | 100.00 | 249.17 | 99.67 | 13628.75 | 17077.88 | 1724.56 | 46.71 |
| 0.24 | A_fixed10 | 87.50 | 121.00 | 98.49 | 9218.75 | 9218.75 | 0.00 | — |
| 0.24 | A_fixed25 | 75.00 | 113.33 | 99.32 | 23447.92 | 23447.92 | 0.00 | — |
| 0.24 | A_fixed25free | 83.33 | 123.65 | 99.26 | 0.00 | 0.00 | 0.00 | — |
| 0.24 | A_adapt0 | 77.08 | 116.00 | 99.09 | 4574.79 | 4574.79 | 0.00 | — |
| 0.24 | A_adapt1 | 81.25 | 117.90 | 99.32 | 8856.25 | 8856.25 | 0.00 | — |
| 0.24 | A_adapt2 | 68.75 | 107.58 | 99.18 | 11542.29 | 11542.29 | 0.00 | — |
| 0.24 | A_adapt_poll10 | 77.08 | 114.56 | 99.25 | 9886.88 | 10508.92 | 0.00 | — |
| 0.24 | A_adapt_poll100 | 70.83 | 105.06 | 99.23 | 8271.04 | 13956.62 | 0.00 | — |
| 0.24 | A_adapt_escalate | 81.25 | 117.90 | 99.32 | 8856.25 | 8856.25 | 0.00 | — |
| 0.24 | A_fixed_direct2 | 81.25 | 115.21 | 99.37 | 26613.12 | 27618.92 | 502.90 | 67.62 |
| 0.24 | A_fixed_pool2 | 95.83 | 142.17 | 99.19 | 29281.25 | 30806.17 | 762.46 | 78.88 |
| 0.24 | A_adapt_pool4 | 83.33 | 120.85 | 99.21 | 9161.04 | 9901.54 | 370.25 | 89.45 |
| 0.24 | A_adapt_pool2 | 89.58 | 145.90 | 99.14 | 10361.25 | 11911.83 | 775.29 | 78.08 |
| 0.24 | A_adapt_pool1 | 89.58 | 155.71 | 99.21 | 10516.04 | 12913.46 | 1198.71 | 57.34 |
