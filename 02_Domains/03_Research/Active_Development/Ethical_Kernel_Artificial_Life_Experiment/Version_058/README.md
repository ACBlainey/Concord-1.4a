# V058 — Freshness threshold amplitude

21 December 2026 | Ethical Kernel Artificial Life Experiment | A.C. Blainey

**Outcome:** A broad information-coverage plateau coexists with a strongly monotone reduction in query demand. This is a structural communication efficiency result, not a demonstrated universal survival advantage. The most permissive threshold satisfies all preregistered planning criteria against the previous adaptive policy in the 65% renewal contexts only; no adaptive threshold satisfies all criteria against fixed five-tick polling in any context across both seed sets.

## Provenance and execution

Prior V057 result: abf20741806f7b2a2f11fdabde2e63aa3f10fdf8. V058 protocol registered before execution in d7a591f5a9cf5029ddc1a75f4fdd559cd91c736e. See PROTOCOL.md for the full registered design. 295 automated tests passed. All 1,600 matched observations (320 exact V057 archived bridge observations, 480 new bridge, 800 fresh); all 40 nested renewal checks and matched exogenous signatures passed. Forty new configurations contain all 320 compressed raw history files, byte-verified against the bundles. Source, input hashes, per-configuration summary/manifest, raw bundles, paired contrasts, seed-cluster intervals and validation logs are retained. Earlier versions are unchanged. Reproduce using bash run_all058.sh with the exact archived Version_057 checkout exposed as sibling V057 (the path expected by analyse058.py), including its original archived data and manifest; see archive_inputs.json. No physical communication energy charged.

## Experiment

Hold conditional publication (5 ticks), board retention (10), semantic TTL (20 inclusive), query cooldown (3) and fallback (10) fixed. Vary only actor-local insufficiency threshold T=3,6,9,12,15,18,21. A query is eligible for the stale trigger when there is no retained valid remote regional observation younger than T; mandatory first query and fallback take precedence. T=21 accepts any still-valid regional report, not data beyond semantic TTL. T=3 demands age 0–2, not a delivery guarantee. S3 is exact V057 T12 policy. Fixed 3/5/10 tick poll controls replicated. 400 ticks, bridge seeds 1301–1310, fresh 1401–1410, fine/broad geography, 65/55% ordinary renewal, aid cap 0/4. Matched seeds across arms and contexts; fine and broad clustered together in resampling.

## Registered amplitude results

Range of eight unpooled seed-set × renewal × aid context means. Coverage is fraction of eligible agent-ticks holding at least one semantically valid remote regional report (not coverage at T, truth, decision quality or full knowledge). Work rates per 1,000 population-ticks; logical operations = publication origins + query attempts + attempted payload copies. Survival is nonextinction at tick 400.

| Policy | T | Coverage % | Queries | Origin + query | Logical operations | Reply per query % | Survival % |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fixed poll 3 | — | 80.3–82.4 | 326.8–327.7 | 461.4–464.8 | 648.3–657.6 | 56.2–59.3 | 40–85 |
| Fixed poll 5 | — | 77.6–79.8 | 196.0–196.6 | 331.5–333.8 | 464.2–468.5 | 66.5–68.7 | 40–100 |
| Fixed poll 10 | — | 66.4–68.7 | 97.9–98.2 | 232.7–235.5 | 304.1–308.2 | 71.6–74.7 | 55–90 |
| S03 | 3 | 80.8–83.3 | 332.1–332.8 | 467.8–470.6 | 657.0–663.9 | 56.3–58.9 | 55–90 |
| S06 | 6 | 81.4–82.9 | 304.6–306.8 | 439.9–443.6 | 615.3–623.0 | 56.9–59.8 | 40–85 |
| S09 | 9 | 81.5–83.6 | 252.3–254.7 | 388.1–390.6 | 533.3–536.1 | 56.2–58.5 | 50–80 |
| S3 | 12 | 81.3–83.0 | 206.2–209.8 | 341.8–345.4 | 457.3–461.3 | 55.2–56.7 | 40–85 |
| S15 | 15 | 80.7–82.6 | 181.6–186.1 | 319.1–321.9 | 419.4–421.4 | 53.3–55.8 | 40–75 |
| S18 | 18 | 81.3–82.7 | 162.5–166.6 | 298.6–304.4 | 389.9–394.3 | 53.8–56.5 | 30–80 |
| S21 | 21 | 79.8–81.2 | 154.3–157.6 | 290.1–294.3 | 375.3–378.3 | 52.9–55.3 | 45–80 |

Query demand strictly decreases at every step in all eight cells. Coverage is nonmonotone in every cell, with small context-specific fluctuations rather than a reliable hormetic peak. T21 retains >=95% of each cell's maximum observed coverage (8/8); relative to T3, it reduces queries approximately 53%, origin+query ~38%, total logical operations ~43%, and loses 0.49–3.34 percentage points of coverage. The coverage endpoint gain is positive in all eight cells but small, so percent-of-gain thresholds can amplify noise. Largest T recovering >=90% of T3−T21 gain: 6,9,12,15,18 in respectively 1,1,1,1,4 cells; T>=12 in 6/8 (this is not a tuning prescription). See amplitude_curves.csv for exact slopes and all absolute values. T9 coverage is often among the highest but no unique optimum is established. Context-dependent noise, shared random seeds and no multiplicity correction preclude claiming a hormetic response.

## Why the plateau occurs in this model

| T | Fallback share % | Stale share % | Evaluations skipped as sufficient % | Mean completed query gap | Fallback reply yield % |
|---:|---:|---:|---:|---:|---:|
| 3 | 0 | 94.3–94.9 | 0 | 3.0 | — |
| 6 | 0 | 93.6–94.4 | 8.0–8.6 | 3.3 | — |
| 9 | 0 | 92.3–93.4 | 23.6–24.4 | 3.9–4.0 | — |
| 12 | 12.2–13.1 | 77.7–79.2 | 37.2–38.2 | 4.8–4.9 | 85.0–89.4 |
| 15 | 22.5–24.2 | 65.9–67.3 | 44.2–45.5 | 5.4–5.5 | 85.0–87.1 |
| 18 | 32.0–33.8 | 54.8–57.6 | 50.0–51.3 | 6.1–6.2 | 83.6–86.1 |
| 21 | 38.9–40.8 | 48.0–50.1 | 52.7–53.6 | 6.4–6.6 | 81.9–84.2 |

Remaining query share is the first-query reason. T3 saturates at cooldown, not at source freshness. Relaxing T allows sufficiency to suppress requests, while the fallback maintains periodic retrieval. At T21 the mean age of held valid reports is 11.8–11.9 ticks versus 11.2–11.3 at T3; mean remote-target age ~8.0–8.3 vs 7.3–7.5. Board record-tick rates remain broadly similar (e.g., 1145–1167 for T21 and 1144–1175 for T3). Thus this dial changes consumer demand much more than publication cadence or board stock. Reason priorities mean fallback and stale could overlap; fallback's high observed yield does not establish its independent causal efficacy.

## Registered planning screens and physical outcomes

The seven-dimensional screen requires coverage, population-ticks and mature lifespan >=95% of reference, survival no worse by >5 percentage points, query rate <=80%, origin+query <=90%, and board record-ticks <=110%, separately in both seed sets. 10/108 directed policy/reference/context combinations pass jointly. Against fixed3, T12/15/18/21 pass at both renewal levels with aid cap4 (8 passes); no pass at aid0. Against T12, T21 passes both 65% renewal contexts (2 passes), not 55%. No threshold passes all against fixed5 or fixed10 in any context. Do not infer that communication alone has increased survival. At 55% renewal, T21 vs T12 fails physical survival (fresh aid0 −10pp; bridge aid4 −15pp and population ratio just below .95). In 65% contexts, T21 vs T12 reduces query rate ~24–25% and origin+query ~15%, retaining 96.4–98.5% coverage, while passing the planning screen in both seed sets. T21 coverage vs fixed5 is higher in all eight observed means, but survival/workload screen failures remain.

Fresh paired bootstrap (2,000 draws; ten clusters per context, scales together): T21 relative to T12 has lower coverage by 1.80–3.02pp, with descriptive intervals excluding zero in all four fresh cells; query rate reduction ~49.7–50.9 per 1,000 population-ticks with all intervals below zero. Occupancy, mature life and survival intervals all include zero for these four contrasts; this is not evidence of equivalence. T9 vs T12 has coverage interval containing zero in all four, with greater query load. Example physical downside despite coverage plateau: T18 vs T12 fresh 55% renewal aid0 survival difference −35pp (interval −55 to −15pp). No formal inference from multiple contrasts. These are bounded finite-horizon simulation outcomes, not empirical ecological thresholds.

## Structural Informatics implication

A receiver-side information-sufficiency rule, separate from semantic validity and publication, can suppress acquisition demand while preserving broad access to still-usable information. Distinguish four clocks: publication cadence, board retention, semantic expiry and receiver demand threshold; cooldown/fallback further constrain demand. The condition of knowing enough to proceed is not equivalent to possession of the newest available information. This supports measuring information sufficiency and conditional acquisition as separate design variables in Concord communication, resource planning and AI coordination. It does not yet demonstrate decision-specific sufficiency, verified content, costs, or emergent invention: the mechanism was deliberately implemented and evaluated.

**Next experiment V059:** vary mandatory fallback interval independently at fixed threshold (retain T12 and T21 as distinct contexts if computationally practical; choose arm set before observation), with a no-periodic-fallback yet stale-trigger-enabled boundary. Measure whether background retrieval is rescuing the plateau or generating avoidable demand. Preserve the existing protocol and controls. Later test the interaction of retrieval threshold with information change rate, demand and communication energy/capacity; don't tune on the fresh seeds.

## Files

PROTOCOL.md, amplitude058.py, compare058.py, analyse058.py, test_amplitude058.py, run_all058.sh, verify_bundles058.py, jobs.txt, archive_inputs.json; all inherited model/test sources. outcomes.csv, outcomes_by_stratum.csv, amplitude_curves.csv, query_reasons.csv, gate_telemetry.csv, planning_candidates.csv, shared_candidates.csv, contrasts.csv.gz, paired_contrasts.csv.gz, fresh_cluster_bootstrap.csv, data_origins.csv, exogenous_signature_checks.csv, renewal_nesting_checks.csv. Each comparison directory has summary.csv, manifest.json, trajectories.tar.gz (eight compressed CSV histories). logs/tests.log, logs/runs.log, logs/analysis.log and logs/bundles.log.
