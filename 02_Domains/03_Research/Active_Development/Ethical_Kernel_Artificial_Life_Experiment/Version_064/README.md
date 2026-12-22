# V064 — Adaptive communication reach
22 December 2026. Ethical Kernel Artificial Life Experiment. Parent V063.
Protocol committed before comparative runs: 967ebf2e632befbc76b2aa350ee346a608553981.

## Design and verification
840 matched 400-tick runs, 7 peer policies × 3 initial populations (8,24,60) × 2 geographical scales × 20 seeds. Fresh seeds 2001–2010; V063 bridge 1901–1910. All 318 unit tests passed. All 240 fixed-control bridge runs reproduced every shared end-summary and every shared trace field exactly (except summary seed-set label); parent bundle SHA-256 values verified. 40 exogenous seed/scale groups and 120 matched founder groups. End-tick population/coverage/contact checks and renewal invariance passed. See PROTOCOL.md and verification.csv. The only ecological intervention is local scope selection. Fixed controls reproduce V063; added slot counters are passive. The V063 reach observer is reused, with symmetry enforced only for fixed undirected scope.

## Finding 1: local adaptation without knowing the global population
Primary window ticks 1–40, fresh seeds, pooled over both scales. Radius is maximum Manhattan reach, not actual attempted send distance.

| Founders | Contact2 mean radius | Graded mean radius | Graded mean attempted distance | Peer12 attempted distance | Graded covered actor-ticks | Peer12 covered actor-ticks |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 12.63 | 11.70 | 8.58 | 7.87 | 77.02% | 74.09% |
| 24 | 8.18 | 8.44 | 6.33 | 8.05 | 78.39% | 78.44% |
| 60 | 5.78 | 6.11 | 4.53 | 8.04 | 76.90% | 77.33% |

The graded rule selects radius 4 on 17.8%, 33.6%, 55.0% of scheduled slots as founder size increases; radius 18 on 36.7%, 9.5%, 0.6%. It adjusts scope with local contact availability and local incoming-report freshness, no population oracle. All primary graded-minus-peer12 coverage intervals include zero (not demonstrated equivalence). Graded and contact2 have similar early coverage; no established added value from the specific 1/2/4 freshness mapping over a simple two-contact rule. On eight founders, four-contact target is met only 55.1% of slots, despite selecting radius 18 on 81.1% of slots: target unattainability is itself an informative signal.

## Finding 2: relevance/uptake and availability can decouple
Fresh 60-founder primary phase:

| Policy | Coverage | Mean attempted send distance | Remote exploitation harvest / 1,000 live actor-ticks | Total harvest / 1,000 | Final survival (20 runs) |
|---|---:|---:|---:|---:|---:|
| Fixed4 | 75.85% | 2.98 | 151.80 | 2494.23 | 80% |
| Fixed8 | 77.99% | 5.56 | 92.90 | 2489.45 | 90% |
| Fixed12 | 77.33% | 8.04 | 54.76 | 2498.75 | 90% |
| Fixed18 | 76.39% | 11.66 | 28.18 | 2491.65 | 90% |
| Contact2 | 77.72% | 4.41 | 134.66 | 2506.08 | 70% |
| Contact4 | 77.19% | 5.90 | 95.22 | 2505.83 | 90% |
| Graded | 76.90% | 4.53 | 127.25 | 2490.41 | 65% |

With comparable but not proven equivalent coverage, the graded rule shortens attempted distance by 43.6% vs fixed12 and yields 2.32x the specific remote exploitation harvest rate. Paired seed-cluster 95% percentile intervals: distance difference -3.60 to -3.42 cells; remote exploitation harvest +61.24 to +85.61 units/1,000; coverage -1.1 to +0.3 pp; total harvest -34.08 to +17.55 units/1,000. Mean retained-report age difference -0.255 to -0.074 ticks. At 24 founders both contact2 and graded have positive remote exploitation harvest rate contrasts vs fixed12; total harvest contrasts cross zero. Over full horizon, all three founding sizes show positive remote exploitation harvest contrasts for contact2 and graded vs fixed12, with total harvest intervals crossing zero. This is a recorded action-specific use measure; it is not a direct assessment of decision relevance, marginal information value or welfare. Complete results, fresh and bridge, in outcomes064.csv; uncertainty in bootstrap064.csv.

## Finding 3: efficiency proxies do not establish resilience
In fresh 60-founder runs contact2 survives 14/20 and graded 13/20 vs fixed12 18/20. Paired bootstrap intervals for these differences are -35 to -5 pp and -45 to -5 pp respectively. Contact4 survives 18/20, but its interval vs fixed12 is wide (-25 to +20 pp). On bridge seeds fixed12 survives 17/20, contact2 and graded 16/20, contact4 12/20. This is a concerning context-specific tradeoff, not a universal ordering. At 8/24 founders contact2 and graded survive 20/20 on fresh seeds. Bootstrap has only ten distinct fresh seed clusters; no multiplicity adjustment. Death and population differences can alter outcome denominators. Mean lifespan at 60 founders fresh is 57.99 ticks fixed12, 56.46 contact2, 56.28 graded. Narrow scope may reduce diversity of contacts or information sources, but no direct mechanism established. No selection solely by coverage, distance, freshness or harvested resource proxy.

## Candidate reusable planning principle (not adopted architecture)
Select the minimum scope sufficient for a specified objective and contextual constraints, but separately evaluate robustness, coverage of distinct information sources, option preservation and consequences of error. A controller that is efficient on average can be too narrowly optimized for resilience. In this run local age modestly changes the selected scope; information freshness measured at sender is not knowledge of recipient's need. Neither an absolute information value nor a universal monotonic distance discount has been established. Information value is conditional on the action, reachable resource, age and travel/decision delay, redundancy/novelty and cost. Next: test independent-source and occasional long-range exploration floors or risk-triggered expansion, matched at equivalent message volume, and price discovery/latency before selecting policy. Inspect high-founder failures, phase-specific tail risk and distribution of contacts (not just contact count). Consider cross-domain civic communications, logistics and distributed intelligence only as hypothesis-generation.

## Limits and reproduction
Perfect contact discovery within each probed radius is an explicit simplifying assumption. Probes are logical calls, not physical network costs; at 8/24/60 founders the graded rule uses 2.74/2.06/1.53 probes per slot early; fixed has zero *additional adaptive* probes, not zero discovery work. Each slot recomputes scope even when sending is blocked; selected range telemetry is not necessarily used, and contact observer uses last-selected directed range. Freshness bins and counts were specified for the experiment, not optimized. All message energy charges remain zero, same model cadence and payload. Delivery latency unchanged; timeliness proxy is report age, not actual action deadline. No aim to reproduce historical or civilizational systems directly.

Python 3.12, NumPy. From this directory run python -m unittest discover, python run064.py, python analyse064.py. Analysis reads archived sibling Version_063 (or local v063) to verify original parent hashes, summaries and traces. bridge064.json.gz includes exact reference summary/trace subsets and signatures; bridge_checks.csv identifies reference bundle SHA-256 values. 42 compressed bundles of 20 runs retain full summaries, selected 401-tick traces, 20-tick full sampled telemetry and founder/lifetime/opportunity/facility histories; not full world-state snapshots. TRACE in run064.py defines columns. Archive manifest covers result bundles. Parent versions and preregistered protocol retained. No raw chat archives published.
