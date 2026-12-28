# Recursion 001 / V011 — Independent production pathways and common-mode failure: results

28 December 2026. Preregistered at db4f8cf724050be6333c8fc93a9b120048654c41 following V010. 48 seeds (32 discovery, 16 holdout), 2 geographic placements, 3 amplitudes, 5 failure cases, 8 arms, 120 periods: 11,520 trajectories and 1,382,400 system-periods. No change to total gross B production potential or store, transport, other complements, or demand; active production is reassigned between P and Q, with explicit B-equivalent overhead debit on surviving production. This tests stylized supply architecture, not actual autonomous regenerative technology, clinical service or participant survival. 

## Validation
All C++ checks passed. Exact matched V010 traces for single route reserve/no-reserve across matching quiet, primary, alternate (same as quiet), common-mode, and transport scenarios: 60,825,600 uint8 field comparisons (repeated cases deliberately counted as comparisons, not independent data). Every scenario prefix before event matched; zero-overhead split quiet and common-mode service traces equal reserve-only. Independent Python checks verified exact gross P/Q partition, outage loss, maintenance, net B inputs, expiry-age sum, reserve movement/receipt accounting, movement caps and aggregate upper bounds. No changes to the allocation kernel or world inputs. All runs and adverse results preserved.

## Principal holdout cell
Scrambled geography, amplitude 1.10, 16 paired holdout worlds. 48 requests per period and 1,920 during t40..79. Crisis delivered (mean units, including quiet equivalent 40 periods):

| Architecture | Quiet | Primary lost | Alternate lost | Common mode | Primary + transport loss |
|---|---:|---:|---:|---:|---:|
| single, no reserve |1864.25|67.06|1864.25|67.06|67.06|
| single, reserve |1864.75|92.88|1864.75|92.88|92.88|
| 25%, cost 0 |1864.75|699.94|1852.00|92.88|699.94|
| 25%, cost 1 |1859.88|531.00|1838.19|83.94|531.00|
| 25%, cost 3 |1840.63|248.81|1629.38|67.81|248.81|
| 50%, cost 0 |1864.75|1376.13|1457.06|92.88|1341.38|
| 50%, cost 1 |1859.88|1210.63|1292.25|83.94|1207.13|
| 50%, cost 3 |1840.63|877.19|959.69|67.81|876.56|

The cost-1 equal split provides 1,210.625/1,920 = 63.05% crisis coverage versus 92.875/1,920 = 4.84% for reserve-only. Ratio 13.03, absolute difference 1,117.75 service units; not a 13-fold survival-rate claim. Paired whole-horizon unmet 835.25 vs 1943.1875, difference -1107.9375 (95% paired bootstrap interval -1121.19 to -1094.44), all 16 improved; discovery -1092.8125 (-1100.50 to -1085.78), all 32 improved. The zero-cost equal split supplies 71.67% of demand, a comparison isolating topology, not a realistic guarantee. With primary loss and cost 1, mean net B replenishment 1129.75, onset usable 83.9375; reserve-only has zero replenishment, onset 92.875. Actual delivery is close to the available B constraint, with 3.06 units of B available but not delivered during the interruption (expiry/final stock). Relaxed aggregate bound 1273.75 for split50_c1 vs 144 for single reserve. All 96 holdout seed/geography/amplitude primary-loss cases across each arm are physically infeasible for strict full crisis coverage according to pooled ideal bound; none attained full coverage. No-win physical constraints persist.

## Cost and failure mode interaction
Same principal cell, whole-horizon unmet (smaller is better):

| Architecture | Quiet | Primary lost | Alternate lost | Common mode | Primary + transport loss |
|---|---:|---:|---:|---:|---:|
| single reserve |172.875|1943.188|172.875|1943.188|1943.188|
| 25%, cost 1 |187.313|1514.188|209.188|1961.250|1514.188|
| 50%, cost 1 |187.313|835.250|753.750|1961.250|838.875|
| 50%, cost 3 |242.938|1203.250|1120.750|2012.250|1203.875|

Cost1 consumes 480 units in quiet/primary failure, only 320 in common-mode (debit capped by live output). Cost3 1440 quiet, 960 common-mode. Costs are explicit B-equivalent debits, not financial prices, not maintenance labor estimates. 50% cost1 quiet unmet +14.4375 (holdout CI +6.94 to +23.63, 12 worse/4 tied); discovery +23.4375. Common-mode +18.0625 (+10.69 to +25.56; 14 worse/2 tied), discovery +25.25. In common-mode actual B production is zero regardless of redundancy; ideal ceiling remains 144; maintenance reduces usable onset stock from 92.875 to 83.9375 (cost1) or 67.8125 (cost3). Zero-cost split exactly equals reserve-only for these cases. Alternate-only failure exposes the capacity reallocated from primary: 25% cost1 +36.3125 unmet (CI +21.06 to +53.69), 50% cost1 +580.875 (+548.75 to +611.06). Larger diversification can improve primary-loss outcomes yet worsen alternate-loss outcomes. No assumptions about actual relative probabilities or causal correlation beyond supplied scenarios.

## Amplitude: resilience can become a burden
Holdout primary-loss, total unmet difference against the single reserve arm; negative is better. Both pre- and post-event counts included.

| Geography | Amplitude | 25% c1 | 25% c3 | 50% c1 | 50% c3 |
|---|---:|---:|---:|---:|---:|
| aligned |0.70|-80.44|+720.25|-513.69|+407.81|
| aligned |1.10|-444.50|-176.00|-1126.69|-804.75|
| aligned |1.30|-567.62|-279.69|-1376.50|-1055.19|
| scrambled |0.70|-176.38|+217.50|-607.44|-94.94|
| scrambled |1.10|-429.00|-111.94|-1107.94|-739.94|
| scrambled |1.30|-567.19|-277.81|-1366.75|-1049.88|

At aligned 0.70, single reserve delivered 105.3125 during failure; cost3 25% split delivered only 26.125 (75% fewer), starting with zero usable reserve versus 105.375. The expensive 50% split delivered 338.5625 during the crisis but worse whole-horizon outcomes (+407.81; all 16 worse) because overhead reduces normal production. 25% c3 aligned .70 all 16 worse; scrambled .70 15 worse/0 tied/1 improved. 50% c3 scrambled .70 mean improvement but five worlds worsen. The tested points bracket a context-dependent affordability transition between .70 and 1.10; they do not locate an exact threshold or establish monotonicity at untested amplitudes. No retroactive tuning.

Across 480 correlated holdout combinations (16 x 2 x 3 x 5, not independent), whole horizon against single reserve:
| Arm | Better | Tie | Worse |
|---|---:|---:|---:|
|single_no_reserve|3|162|315|
|split25_c0|192|250|38|
|split25_c1|193|136|151|
|split25_c3|130|79|271|
|split50_c0|192|192|96|
|split50_c1|193|89|198|
|split50_c3|150|56|274|

## Complementary capacity and shifting bottlenecks
During principal primary loss, cutting movement capacity from 24 to 6 has little extra effect for cost1 equal split (3.5 fewer deliveries; 1207.125 versus 1210.625). At scrambled amplitude 1.30, c0 equal split drops 85.6875 deliveries from 1620.75 to 1535.0625 with the transport cut; c1 split50 drops 35.25. As sustained output raises material availability, transport bottlenecks may re-emerge. This is architecture-specific and not a general independence assumption across supply and transport.

## Two-case planning diagnostic
Preregistered hypothetical mixture of quiet and primary-loss cases only. Let d0 be quiet mean change in total unmet (alternate minus single reserve); d1 the change when primary fails. Equal mean unmet at p = d0/(d0-d1) if within [0,1]. This is a break-even frequency of 40-period primary outages in the hypothetical 120-period case mixture, not an observed outage rate, not moral calculus, not a recommendation to compromise any individual's care. Ignores all other case types and horizon dependence. Principal holdout:
- 25%, cost1: d0 +14.4375; d1 -429.0; crossing 3.256%.
- 50%, cost1: d0 +14.4375; d1 -1107.9375; crossing 1.286%.
- 25%, cost3: d0 +70.0625; d1 -111.9375; crossing 38.496%.
- 50%, cost3: d0 +70.0625; d1 -739.9375; crossing 8.650%.
No-cost arms have a zero boundary crossing. For alternate-only/common-mode the same costed strategies in this cell worsen both cases: no positive-primary benefit can be assumed for these other failure types. Full crossings incl no-crossing/equal cases archived. Uncertainty and correlated world pairing apply; bootstrap intervals shown for differences, not for derived frequencies.

## Concord and Legacy Ladder implications
Distinguish path diversity (multiple nominal routes), fault-domain independence (routes remain operable under the same adverse event), gross productive capacity (potential before loss), sustainable net output (actual after recurring overhead), and affordability under scarcity (maintenance must not undermine reserve and essential provision). Multiple implementations with a shared upstream dependency are not independent safeguards. Viable legacy methods need more than documentation: preserve knowledge, capability and independent prerequisites, including transmission/communication, power, tooling, skills and inputs. They need not all operate at full scale; the next experiment should distinguish active parallel capacity, genuinely dormant maintainable capacity, activation latency and restart losses under fixed budget (not yet validated). Physical impossibility is not erased by more pathways. The simulated results show context-dependent service provision rather than actual survival probabilities or empirical medical efficacy. Avoid conflating modeled resource loss with values of people, any requirement of sacrifice, or actual allocation guidance.

## Limitations and research provenance
Separate production paths are scenario-level exogenous capacities, not modeled factories; same physical locality, output equivalence and immediate activation assumed. Integer rounding makes nominal shares approximate. Fixed output-equivalent overhead not calibrated; debit is capped by surviving output, so unpaid maintenance, degradation, repair, dependence on specialists, capital, startup delays, knowledge retention, substitution validation, supply-chain recursion, real-world risk distribution and endogenous regeneration are not modeled. Deterministic allocation and same-period moves inherited. No claim of universal optimum or full coverage. Paired bootstrap by seed within each cell, unadjusted descriptive intervals. No new experimental parameters were selected after outcomes; source, full seed metrics, pairing, input, bounds, exact lossless ledger, logs and restore code archived.
