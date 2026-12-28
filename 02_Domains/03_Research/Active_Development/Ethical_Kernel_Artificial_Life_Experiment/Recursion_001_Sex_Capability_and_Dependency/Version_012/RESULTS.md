# R001 V012 — Dormancy, readiness and reactivation: results

28 December 2026. Protocol preregistered fd73f84553886a14ab9fa693f2c7e8698ad4052e, following V011. 48 seeds (32 discovery, 16 holdout), 2 geographies, 3 amplitudes, 6 events, 11 strategies, 120 periods: 19,008 trajectories, 2,280,960 system-periods. Abstract equal service requests, not human mortality, patient valuation, clinical decision support or a real disaster forecast.

## Validation and provenance
All final C++ conservation, FIFO, movement, caps and bounds assertions passed. Exact first 49 fields compare to V011 single reserve and active fixed controls over all first five scenarios (67,737,600 uint8 fields). All matched pre-event prefixes identical. Independent Python implementation reproduces every production-state ledger value and net input, checks expiry-age totals and resource/transport balances. First integration pass failed the required matched-control test because inherited p>0 reserve switch inadvertently disabled preparation for arm 0, which is now the single-reserve rather than no-reserve control. Changed guard to apply the preregistered target (POL[p].target>0), reran the entire matrix, and verified exact comparisons before analyzing outcomes. First run log, failed validation and initial raw hash retained. No failed-round results used as evidence; the erroneous raw was superseded by a full rerun and its hash retained, not silently presented as valid data. No post-result model tuning.

## Primary loss, principal holdout
Scrambled geography, amplitude 1.10, 16 matched holdout seeds. 1,920 equal requests during the 40-period event; 5,760 over the horizon. The actual gross material budget G remains identical; fixed architectures have installed P+Q potential G, flexible headroom architectures P installed G plus Q potential floor(G/2), but actual planned total never exceeds G; extra P headroom charged 1 or 3 B-equivalent units/site/period. This is a deliberate extra-installed-capacity architectural assumption, not equal capital comparison.

| Architecture | Before event unmet | Event served | Whole unmet | Usable onset reserve | All-sites full Q delay (periods) | Overhead units whole horizon |
|---|---:|---:|---:|---:|---:|---:|
|single reserve|59.69|92.88|1943.19|92.88|not applicable|0|
|fixed active|64.19|1210.63|835.25|83.94|0|480|
|fixed warm|87.81|1128.81|971.00|41.94|2|328|
|fixed cold10|532.69|1007.81|2029.31|0|4|216|
|flex active|72.63|1045.13|1014.75|76.56|0|960|
|flex warm|68.56|1007.94|1044.88|80.63|2|807.56|
|flex cold0|64.19|752.25|1292.94|83.94|12|551.81|
|flex cold10|65.75|946.88|1101.44|82.88|4|679.81|
|flex cold5|67.50|969.63|1081.75|81.94|3|751.50|
|flex cold10 early|67.63|1043.94|1006.25|75.25|0|744|
|flex cold10 high|86.13|652.81|1435.75|65.94|4|1596.94|

Fixed cold is a major adverse outcome: unassigned production before crisis averages 1288.625 units (warm 682.25); no usable onset reserve; even though crisis provision is much larger than single, whole-horizon +86.125 unmet (paired holdout CI +18.74 to +144.13, 13 worse/3 better; discovery +58.47, +14.94 to +101.88). Quiet +1523.94 and short +1560.5 whole unmet. No retrospective claim that dormancy always improves efficiency. At amplitude 1.30 fixed cold does improve long primary-loss whole horizon in both geographies (-502.94 aligned, -505.75 scrambled). All 96 holdout primary-loss seed/geography/amplitude combinations per arm remain physically infeasible under relaxed pooled ideal. The full 40-period bound is conditional on actual net supply and generous full initial store, not optimal alternate activation; not a total welfare or survival measure.

## Exercises, warning, and cost
Principal holdout paired whole-horizon unmet difference (negative better):
| Contrast | Quiet | 40-period primary loss | 4-period primary loss | Common mode |
|---|---:|---:|---:|---:|
| flex cold10 vs cold0 | +5.125 | -191.50 | +5.9375 | +4.0625 |
| flex cold5 vs cold10 | +4.75 | -19.6875 | -10.25 | +4.00 |
| flex cold10 early vs cold10 | +8.75 | -95.1875 | -76.00 | +9.50 |

Cold10 vs cold0 primary loss: holdout -191.50 (95% paired bootstrap -195.56 to -187.56; 16/16 improve), discovery -186.19 (-188.75 to -183.69; 32/32 improve). Cold5 vs cold10 primary loss: holdout -19.69 (-21.81 to -17.50, all improve), discovery -19.16 (-20.53 to -17.78, all improve). Early vs cold10 primary loss: holdout -95.19 (-98.75 to -91.50, all improve), discovery -93.72 (-96.47 to -90.75, all improve). Quiet early +8.75 (+4.44 to +13.50; ten worse/six tie); common-mode +9.5; alternate loss +10.375. Advance warning here is always t=30, including false alerts; early activation retained through t=79 even in short outage, hence real cost of prolonged readiness. No endogenous prediction or actual risk rate.

Delay values expected from the model rule (not discovered empirical device behaviors): cold with no exercise has 40-period age, delay 12; cold10 age 9 after t39 (last test t30), delay 4; cold5 age4, delay3; early started before event, uninterrupted supply way Q already operational as event begins. An exercise consumes 2 net B units per district when affordable and resets readiness age, not a true verification of real equipment. No exercise restores output if Q path actually down.

## Short event and common-mode
Principal holdout actual event delivery, short (192 requests), and common mode (1,920):
| Arm | 4-period primary loss | 40-period common mode | Whole unmet quiet |
|---|---:|---:|---:|
|single reserve|92.88|92.88|172.88|
|fixed active|179.94|83.94|187.31|
|fixed warm|113.00|41.94|262.13|
|fixed cold10|0|0|1696.81|
|flex active|168.38|76.56|210.56|
|flex warm|136.13|80.63|198.25|
|flex cold0|83.94|83.94|187.31|
|flex cold10|82.88|82.88|192.44|
|flex cold5|97.81|81.94|197.19|
|flex cold10 early|167.44|75.25|201.19|
|flex cold10 high|65.94|65.94|253.00|

Four-period outage ends before a 4-period cold activation can produce; cold0 and cold10 both censored (0/16 full Q observed during short event), cold5 returns in period offset3. Strategic reserves bridge latency; readiness delay must be measured against **duration** of event, not just its existence. In common mode no alternate production, no restart countdown progress while Q unavailable, and formerly usable buffer is binding; fixed cold provides no crisis service at all. Flexible active alternate-only loss equals quiet service trace in this cell under instant feedstock redirection, unlike fixed active's loss (1292.25 vs 1859.875 event services). The enhanced protection is partly because P is sized for full G, not magic interoperability.

## Affordability and reversals
At aligned amplitude .70, reserve-only usable onset 105.375; flex cold0 18.3125, cold10 5, cold5 2.5, early .1875, high-cost cold10 0. More frequent exercises (5 vs 10) can improve long-event deliveries (432.6875 vs 423.625) but reduce whole-horizon provision by 49.6875 (CI +47.44 to +51.63 unmet, all 16 worse) through recurring debit. At scrambled .70 long-event whole-horizon relative to single reserve: flex cold10 -386.6, cold5 -388.4, high-cost cold10 +89.2; aligned .70 corresponding -241.1, -191.4, +608.9. High-cost aligned .70 vs lower-cost cold10 +850.06 unmet (all 16 worse). Early activation vs on-demand in low-amplitude aligned geography improves long case only 14.125 unmet but worsens quiet by 167.75 and short by 111.9375. Scrambled low amp early vs on-demand short +7 unmet. At amplitude1.10 early markedly improved short, warning cost smaller. No universally ideal cadence. Five/ten warning exercise intervals are designed cases, not precise prescribed thresholds.

Across 576 correlated holdout combinations (16 x 2 x 3 x 6; not independently sampled worlds), whole-horizon relative to single reserve:
| Arm | Better | Equal | Worse |
|---|---:|---:|---:|
|fixed active|266|91|219|
|fixed warm|191|34|351|
|fixed cold10|72|0|504|
|flex active|254|127|195|
|flex warm|255|137|184|
|flex cold0|193|179|204|
|flex cold10|192|169|215|
|flex cold5|248|139|189|
|flex cold10 early|258|127|191|
|flex cold10 high|146|97|333|

All negative outcomes retained by world in seed_metrics.csv. Comparisons are not independent across conditions; intervals paired within a seed-geography-amplitude-event cell, descriptive and unadjusted for multiplicity.

## Concord / Legacy Ladder implications
A capability's nominal presence, physical infrastructure, recoverability from retained information, and recently demonstrated operational readiness differ. Preserve dependency paths as well as knowledge. Reserve buffers cover latency while standby output ramps. Cost of exercise and carrying capacity competes with provision and can be unaffordable in scarce states; an alert policy has false-positive/false-negative exposure. A mature Legacy Ladder architecture should distinguish active, warm, cold maintained and archival methods; represent actual reactivation time, required resources, fault-domain dependence, testability and degradation; evaluate joint disturbance and lead/duration distributions under physical limits. None of these results is a rule to deny resources to persons or demand sacrifice. 

## Limits and next experiment
Exogenous G, stylized integer B-equivalent costs, immediate routing headroom, no capital accounting beyond debit, deterministic readiness age and test-reset assumptions, startup debit on first productive period (not before) capped with no debt, no partial reactivation work retained, no simulated human skill aging, repair, infrastructure restart, external production or actual life outcomes. Flexible variants have additional installed P headroom not a free equal-capital comparison. Quantitative curves depend on these assumptions. Next research: **reactivation dependency chains and bootstrapping**—whether dormant capabilities depend on unavailable maintenance/energy/skills/inputs, staged restart, reserves to bridge restart inputs, and failures propagated through dependent capabilities. Test explicit resource-consuming startup before productive output, not simply output-debit, while retaining previous controls and physical boundaries.
