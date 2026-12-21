# V062 — Standalone communication architecture comparison

Registered 21 December 2026 before comparative execution. Follows V061 (87c82c6cf61af8530937de5cd347c6deb600d286), in which the ready recipient-addressed peer fallback exceeded the healthy shared-board control during the board failure. The aim is to determine whether that advantage is specific to that interval/transition, or also appears in full-horizon ordinary operation. The usual variable-winter and renewal ecology continues unchanged; no physical communication costs are added.

## Design

Five policies:
- board: exact V061 healthy T21Foff, board publication period 5, retention 10, adaptive stale age 21 and cooldown 3.
- peer: exact V051 AddressedWorld (period 5, Manhattan radius 12, conditional recipient-addressed send, local observation payload, random eligible recipient, four next-tick inbox positions).
- none: same truthful observation/planning/ecology configuration, CoveragePeriodic with transmission suppressed. No messages, no board. Measures the contribution of communication relative to local observation, not the absence of cognition.
- board_outage: exact V061 D80_lost; disable board read/write payload path on ticks 81–160 inclusive with natural expiration; preserve attempted adaptive queries. Restore at 161.
- peer_outage: identical standalone peer except no peer transmission admitted on ticks 81–160 inclusive; prevent new admission on tick 80 as well, so no tick-81 deliveries cross onset. Resume normally at 161. This anticipatory boundary guard affects tick 80 send telemetry but not physical state before 81 because direct send cost is zero and delivery is next-tick. Explicitly test pre-outage equality through tick 79. This represents failure of a peer transport, not a claim that the same fault would disable both architectures.

Full 400-tick horizon; fine/broad spatial scales, 55% and 65% renewal amplitudes, aid 0 and 4; bridge seeds 1701–1710 (exact V061 reruns: board and board_outage) and unseen 1801–1810. 5 × 2 × 2 × 2 × 20 = 800 new simulations. Verify exact inherited healthy/board-loss summary fields on 160 matched V061 bridge runs apart from seed-set and policy naming. Match founder and opportunity schedule signatures and weather; nested renewal amplitude each tick; compare full pre-fault history within each architecture except new fault-state telemetry and peer boundary tick 80.

## Measures

Primary: population-weighted fraction of surviving actor-ticks with at least one valid remote region report age <=20, across full horizon, pre-fault (1–79), outage interval (81–160), last 20 outage ticks, and restoration (161–200); full history retained. Compare peer vs board, no communication vs each, and each faulted arm vs its own healthy architecture. Secondary: live actor-ticks, horizon survival, starvation rate, mature cohort lifespan, remotely informed plans and remote exploit harvest, direct receptions and board replies, logical operations (publication + query + board reply + peer attempted copy), coverage per 1,000 operations (descriptive, not resource efficiency). Report means of within-context pooled ratios, individual paired contrasts, and fresh 2,000 seed-cluster bootstrap intervals resampling both scales together; no multiplicity correction. Given inherent differences in scope, selection, payload latency, and service memory, compare configured mechanisms rather than claim causality for any single difference. Do not infer actual energy/resource costs or real-world failure probabilities. Report adverse or null outcomes; no artificial survival or fitness bonus.

Expected: peer may deliver greater coverage throughout ordinary operation with fewer logical operations, but survival and decision relevance remain open. If so, next test scope/cadence amplitude and then retention/readiness costs; if not, identify phase-dependent complementarity.
