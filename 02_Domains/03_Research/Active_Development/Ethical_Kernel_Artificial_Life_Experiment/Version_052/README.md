# V052 — Local group communication

Completed 20 December 2026. Continuation of the Ethical Kernel Artificial Life Experiment and V051. Alexander C. Blainey's question about P2P versus mesh and group communication prompted a change in research sequence: group dissemination was evaluated before the previously proposed memory-amplitude experiment. Protocol registered at 27c643b9a64a8c1e77d18de20a547ae89e94f184. Earlier versions unmodified.

## Architecture

The normal regional information model uses direct one-to-one communication between mobile peers in local range (12). Connectivity is mesh-like, but there is no general routed multihop mesh. Regional reports come from sender-owned observations; recipient knowledge is not exposed. V051 added recipient/topic admission history, increasing memory pressure. Older specialised opportunity mobilisation alerts and coordination are disabled in V051/V052. V052 adds an ad hoc local one-to-many communication event, selecting at most two or four distinct peers and applying one unchanged sender-wide topic gate. Each attempted delivery carries the same original payload, follows capacity/one-tick transport, and independently succeeds or drops; the sender's ledger updates once if any admission occurs. No guaranteed receipt, durable group/channel membership, persistent shared group memory, global discovery, or general relay. Sender origination events and receiver-copy attempts are separately accounted. No energetic cost.

Eight policies (period in ticks / max recipient count): S100 5/1, R100 5/1 recipient-addressed, S050 10/1, S025 20/1, G2E 5/2, G4E 5/4, G2B 10/2, G4B 20/4. E holds emission cadence; B holds only nominal max receipt opportunities per organism-tick relative to S100 (.20), NOT actual throughput. Same-cadence controls for B are S050/S025. Registered environmental pressure 65%/55% renewal, two aid caps 0/4, two scales, five years (400 ticks), 10 bridge seeds 701–710+10 fresh 801–810, two scales per seed cluster.

## Verification

1,120 new simulations and 160 archived bridge V051 rows, 1,280 total. Verified 32 archival comparison-file hashes and 40 source/input-file hashes (see archive_inputs.json; the previous archive-input manifest is part of the reference set). All 273 Python automated tests passed including four new tests: K1 exact S replay, first draw / distinct bounded local candidates, controlled partial/full drop and admission-history update, matched group run bounds. Every new run verified internal physical and coverage invariants. All 1,280 environmental signatures and per-tick renewal sequences match in context; 40 adjacent-amplitude nested checks. Unchanged physical model, observer and previous code and tests preserved.

## Results

### Same emission cadence vs S100

Across 16 bridge/fresh context and fan-out pairs, group coverage, novel regional receipt rate, novel regions per event, and remote plan initiation rate all increased; novelty per attempted delivery decreased every time. Event rate remains approximately unchanged, but copy traffic increases with fan-out. Group survival improved in four, tied in one, and decreased in eleven comparisons. This is not evidence that more information universally improves survival.

| Group | Relative fresh-record coverage increase | Relative event rate change | Copy rate relative to S100 |
|---|---:|---:|---:|
| G2E | 13.3–15.6% | −1.1 to +1.0% | 1.90–1.95× |
| G4E | 18.6–20.9% | −0.1 to +1.7% | 3.56–3.73× |

### Same *nominal* copy opportunity budget vs S100

| Group | Relative fresh-record coverage increase | Relative reduction in event rate | Copy rate relative to S100 |
|---|---:|---:|---:|
| G2B | 5.3–7.3% | 30.0–31.2% | 1.32–1.36× |
| G4B | 4.6–7.2% | 61.7–62.5% | 1.33–1.39× |

Coverage, novel regional receipt rate, novelty per event, and remote plan initiation all increase in every set-specific comparison. Novelty per copy increased in nine and decreased in seven. Survival gains six, ties two, losses eight. **No policy/context passed the registered joint criterion in either set (0/32 set-specific; 0/16 joint contexts).** Even nominal-budget groups increase attempted copy rate above the 25% margin. G4B coverage gain falls below 5% in one fresh comparison. Survival and occupancy bounds sometimes fail as well. Longer spacing means the change/freshness gate is triggered on a greater proportion of slots: pooled 65% renewal and no aid: S100 59.8%, G2B 82.6%, G4B 90.5%. Therefore nominal slots × max fanout do not equal actual attempts. Equal-budget or traffic-constrained comparison is a distinct future problem.

At identical slower cadence, groups outperform their P2P counterparts in the same coverage and information-flow proxies, with more copy attempts and mixed survival. Fresh cluster bootstrap (paired 2,000 draws, two scales per seed) coverage and copy rate intervals are strictly positive in all 24 primary comparisons (8 same event, 8 nominal copy budget, 8 same slower event). Event-rate differences for B vs S100 are negative in all eight. Survival intervals include zero in 21/24, with one negative interval in each comparison type; no positive intervals. Descriptive unadjusted intervals, not universal guarantees.

### Group dissemination vs recipient-addressed P2P

The secondary comparison versus R100 is interesting. Across four pooled contexts, G2B uses 49.0–49.6% of R100's event rate and 93.8–95.2% of its copy rate, with coverage within −0.74 to +0.13 points of R100. G4B uses 26.9–27.3% of its events, 95.8–97.1% of its copies, and coverage −2.14 to −0.59 points. This is promising sender-side consolidation, not equal-cost proof. Pooled G2B survival improves in one context, ties one, and worsens in two; G4B improves one, ties one, worsens two. At 65% renewal and no aid the group-of-two slower treatment improves survival vs S100 in both sets (bridge 17/20 vs 14/20; fresh 17/20 vs 16/20; pooled 34/40 vs 30/40), but at 55% without aid fresh S100 16/20 and G2B 7/20. Do not claim robust superiority.

Illustrative pooled 65% renewal, aid cap 0:

| Policy | Events / 1000 pop-ticks | Attempted copies / 1000 pop-ticks | Fresh regional report coverage | Novel regional reports per event | Survival / 40 |
|---|---:|---:|---:|---:|---:|
| S100 | 117.4 | 117.4 | 76.5% | 0.616 | 30 |
| R100 | 165.6 | 165.6 | 82.7% | 0.608 | 29 |
| G2E | 118.0 | 227.5 | 88.0% | 1.110 | 28 |
| G4E | 117.8 | 422.1 | 91.4% | 1.812 | 31 |
| G2B | 81.2 | 155.3 | 81.9% | 1.161 | 34 |
| G4B | 44.5 | 158.7 | 80.5% | 2.276 | 30 |

More than one novel recipient-region receipt per event is possible because information may be new to multiple recipients; this is not more than one distinct new fact per emission. Group attempts still carry separate recipient transport and processing demand. In this context sender ledger evictions/event are 0.248 for R100, 0.00052 G2B, 0 G4B. The group ledger avoids per-recipient state but cannot tell whether individual group members actually received information. Very low eviction alone is not proof of welfare benefit.

## Structural Informatics and developmental progression

Group dissemination separates originating information from distributing and receiving it. The cost of composing a message, addressing a recipient, sending a copy, receiving, validating, retaining and using it are not necessarily proportional. The architecture can achieve broadly similar coverage to recipient-addressed P2P with fewer origin events and somewhat lower copy volume; survival still depends on contextual dynamics. No general benefit of group communication is proven. V052 is bounded local multicast, not a real shared group channel. A next experiment should evaluate a scoped group publication mechanism (local membership/access and bounded expiring report records; members query or subscribe using local rights, not global omniscience). Distinguish writing once from reading many times, membership change, coverage and expiry, and retain one-to-one and multicast controls. Compare actual traffic budgets (e.g. a bounded sender token budget with no unpriced unlimited copies), rather than assuming nominal schedule equivalence. Information/communication/memory costs and acknowledgement remain separate future tests. Cross-domain civic/AI design implications remain hypotheses only.

## Reproduction

Python `-m unittest discover -q` runs inherited and V052 tests. `compare052.py --scale fine --amplitude 65 --policy G2B --out comparison_fine_065_G2B` (prefix with python). Other policies, scales and amplitudes per PROTOCOL. `analyse052.py` reads the new results and sibling V051 archived inputs as listed in archive_inputs.json; preserve archived sources unmodified. Comparison directories contain complete summary, population and renewal trajectories, sampled history, seasonal windows, founder/lifetime/opportunity/facility records and manifests. Temporary checkpoints omitted, deterministic reproduction from config/seeds. All results and logs stored. Ten seed clusters per set, no energetic price, same nominal but not realised copy budget, positive-only opportunities, synthetic small-world model and receiver proxies limit generalisation.
