# V053 — Persistent scoped group information

Completed 20 December 2026. Ethical Kernel Artificial Life Experiment, following V052 and the registered V053 protocol, commit a3b33b8eda171825403a652bac1514873d3a765c. Alexander C. Blainey's group-communication inquiry prompted this developmental sequence. V052 tested one-to-many ad hoc dissemination; V053 separates publication, persistence and subsequent access.

## Mechanism

The original geography, physical engine, receiver memory, planning, seasonal resource/aid settings and ordinary P2P/multicast controls are unchanged. Local groups are fixed 7×7 geographic sectors (24 maximum on the 40×28 map; maximum within-sector Manhattan range 12). Each board holds at most eight remote region-record topics and eight opportunity topics. Explicit sender-originated observations only. Publication uses the existing conditional gate and an eight-entry-per-type bounded sector/topic admission ledger; queue committed at end tick, no same-tick access. Board coalesces newer observations, rank ties deterministic, eviction by oldest observation/topic. Board may outlive movement/death of the publisher. T retains records for one following tick, B for up to 20, subject to original information TTL and opportunity expiry. Poll at an eligible pre-move phase once per 5 or 10 ticks, including misses; query supplies current retained version exclusions and ID, returns at most one region plus one opportunity in a single reply copy. Local service replies immediate (one-tick minimum publication age), one virtual link, reader-initiated billing attribution, no physical energy charge. There is no general group authority, durable membership, global knowledge or multi-hop routing. Board storage, metadata filtering and processing are extra unpriced architectural capacities. Separate publication, query and copy counts.

S100 and R100 P2P, G2B and G4B multicast retained. Board T5/B5/T10/B10 share the same five-tick publication cadence and architecture, only retention and poll interval vary as defined. Stress levels 65/55%, aid0/4, both geographic scales, 400 ticks. Bridge 801–810; independent fresh 901–910; two scales per seed cluster.

## Validation

960 new simulations plus 320 V052 bridge controls = 1,280 comparisons. The 64 archived comparison inputs and 44 source/reference input files matched their Git blob hashes (archive_inputs.json). All 278 automated Python tests passed, including 5 new tests: controlled scope and temporal availability, bounded rank/eviction/replacement, recipient-supplied freshness and self-author exclusions, successful pre-entry retrieval from absent source, and matched full-field run checks across both persistence/poll intervals. Every new run passed physical, communication, storage and coverage invariants. 1,280 matched environmental signatures and per-tick renewal histories, 40 nested renewal checks. The new publication class derives from existing world and does not alter earlier source or protocols.

## Results

### Persistence alone at matched architecture and poll interval

Across both sets, two poll intervals and four environmental/aid contexts (16 comparisons), persistence increased fresh remote regional-record coverage by 37.0–41.9 percentage points, retained fresh-record density, novel regional receipts per population-tick, and remote plan initiation per population-tick in every case. The records were on average older (by 1.68–2.18 ticks), still within original TTL. Novelty per payload copy increased in 15/16 comparisons. The original source and query operation rate was essentially unchanged, yet successful payload replies rose significantly.

| Interval | Coverage relative to transient | Origin + query attempt rate relative to transient | Successful payload replies relative to transient |
|---|---:|---:|---:|
| 5 ticks | 1.96–2.10× | 0.996–1.003× | 3.36–3.65× |
| 10 ticks | 2.38–2.77× | 0.995–1.002× | 3.61–4.07× |

**Primary predeclared joint screen:** 8/16 set-specific comparisons pass all five gates, but only **1/8 contexts passes in both sets** (B5, 65% renewal, no aid). In that context survival is 15/20 versus 14/20 bridge, 18/20 versus 18/20 fresh; pooled 33/40 vs 32/40. Across all 16 persistence contrasts survival increases 3 times, ties 5, decreases 8; occupancy decreases 11 and increases 5. Not robust survival improvement. At 65%, no aid, B10 fresh is 15/20 versus T10 19/20 and occupancy ratio 0.835. At 65%, aid4 B5 bridge 14/20 versus T5 18/20. Persisting record availability does not guarantee useful planning or physical resilience; correlated movement toward reported resources and older information are plausible hypotheses, not tested mechanisms.

Fresh paired seed-cluster bootstrap (2000 draws; two scales per cluster) coverage and successful reply rates positive in all 8 individual descriptive intervals, all 8 survival intervals include zero; one negative lifespan and one negative occupancy interval. No multiple-comparison or general causal inference about survival.

### Temporal independence (observer-only)

Across the eight set/context combinations for each persistent policy:

| Metric (% of successful reply packets) | B5 | B10 |
|---|---:|---:|
| At least one record published more than 1 tick earlier | 85.4–86.4% | 88.3–90.1% |
| At least one record published before current membership entry | 38.4–39.6% | 40.0–41.5% |
| At least one record whose original author is no longer living | 4.4–5.2% | 5.2–6.1% |
| Poll yielding a payload | 70.5–73.8% | 76.3–78.8% |

Transient replies necessarily have publication age one. T also allows the following tick's new arrivals to see reports, so pre-entry is not exclusive to B; T's pooled pre-entry fraction is ~9%. Persistent board average record occupancy across all sectors is ~17.5–25.2 for B5 and 18.5–23.4 for B10, with maxima across individual runs 132 and 133 (maximum capacity 384); no claims of equal physical memory budget. These counts concern report packets/record availability, not conscious understanding, provenance truth, or actual material utility.

### Architectures compared (secondary, non-isolated)

Example 65% renewal/no aid, pooled:

| Policy | Origin events/1k pop-ticks | Queries/1k | Attempted payload copies/1k | Fresh coverage | Remote plans/1k | Survival /40 |
|---|---:|---:|---:|---:|---:|---:|
| S100 | 117.3 | 0 | 117.3 | 76.5% | 5.88 | 33 |
| R100 | 165.3 | 0 | 165.3 | 82.5% | 7.17 | 33 |
| G2B | 81.0 | 0 | 155.3 | 81.5% | 7.00 | 34 |
| G4B | 44.2 | 0 | 156.7 | 80.4% | 6.81 | 34 |
| T5 | 136.3 | 196.4 | 40.1 | 38.4% | 4.69 | 32 |
| B5 | 137.0 | 196.6 | 140.6 | 78.5% | 10.72 | 33 |
| T10 | 137.1 | 98.2 | 19.9 | 25.4% | 2.40 | 33 |
| B10 | 136.6 | 98.0 | 76.8 | 65.8% | 5.71 | 29 |

Board copies are successful replies, push copies here are attempted deliveries; query attempts separately reported. B5 coverage approximates sender-wide P2P and somewhat falls short of R100; B10 reduces reply rate substantially while retaining more coverage than T10, but falls short of R100 coverage. No board policy/context passes every secondary R100 gate in both sets (0/16); B5 passes 3/8 set-specific comparisons. Under R100 the sender addresses recipients, under B queries add operation and metadata cost. For this example B5's sum of origin+query+reply logical counts is 474/1k vs R100 origin+attempted copies 331/1k. B10 is 311/1k but has lower coverage. Such sums are transparent descriptive counters, not commensurable network bytes, energy or computation. Board group scope, retrieval scheduling, filter and latency differ from push, so no isolated causal superiority over P2P/multicast. B5 pooled remote plan initiation exceeds all push controls in all four contexts, while survival remains mixed.

## Interpretation and next experiment

V053 shows temporal decoupling of source activity from information use: publication can outlast an individual source or a particular membership composition. This provides a concrete synthetic instance of group-level informational persistence; it is not proof of sentience or general societal fitness. The important distinction is *availability* vs *retrieval* vs *freshness* vs *action* vs *outcome*. A richer evaluation space is required. Greater report availability may also yield more stale traffic, competing plans, or unnecessary polling. No causal explanation for mixed survival tested yet.

Proposed V054: amplitude of shared-record retention and/or retrieval policy, initially one axis at a time, with predeclared retention intervals (1, 3, 5, 10, 20 ticks subject to semantic TTL), matched poll period, additional fresh seed clusters, check coverage saturation, query yield, information ages at receipt/action, remote plan utility and occupancy/survival. Crucially, compare information selection policies (e.g. age-sensitive or relevance-sensitive retrieval) separately from persistence; no privileged environmental truth; later charge actual writing, storage, retrieval and receiver-processing budgets. This is a proposed direction, not a completed test. Geographic membership, group memory rights, physical channel failure and routing remain separate potential investigations.

## Reproduction and archive

Run `python -m unittest discover -q`. Example `python compare053.py --scale fine --amplitude 65 --policy B5 --out comparison_fine_065_B5`. All policies, amplitudes and scales per PROTOCOL. `python analyse053.py` reads the new comparisons and sibling V052 archival inputs identified by archive_inputs.json. New comparison directories contain summaries, manifests, population/renewal trajectories, sampled time histories, winter windows, founder/lifetime/opportunity/facility records. Temporary deterministic checkpoints omitted. Each seed/configuration reproducible. Full outputs, gate screens, comparison and bootstrap records archived. Limitations: 10 independent seed clusters per set, added bounded shared memory and unpriced processing/storage/communication, query response timing different from push, version-query metadata not charged, simulated local scope, no actual acknowledgement of retained reception; effects specific to model.
