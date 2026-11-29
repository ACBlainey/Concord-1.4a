# Governance V2.1 — Decision Validity and Interface Gates 006

## Remaining implementation requirements

V2.2 §§12.0e–j and 12.9 govern competence, forum, participation, substantive resolution and consequential commitment. The following design requirements and event matrix remain to be finalised; no independent authority arises from them. Ordinary completion requires all three official ballots from a lawfully constituted triad. Only separately lawful emergency action may proceed after two matching official ballots. Completed decisions are immutable historical events; review or remedy requiring a new decision must have independently legitimate authority and a new identity.

**G-01 — Six-Steward vertex map.** Precisely identify each of the six positions at a GTP vertex, the triangle-office relation and the independence and representation implications. No inference from geometry alone.

**G-02 — Origin-included participation.** Nine distinct eligible holders are mandatory under V2.2 §12.9.2. Correlated influence and independent eligibility checks remain to be specified.

**G-03 — Quorum and procedural invalidity.** Define quorum for ordinary triads, each constituent triad and the virtual resultant; treatment of recusal, conflict, failed authentication and temporary unavailability; and whether F/F/U may be legally operative under each decision class.

**G-04 — Common-competence instrument.** Specify who may authorise a binding cross-jurisdictional question, affected jurisdiction consent and rights, shared resources, limits, record, expiry and review. Mere four-of-five regional agreement cannot override an independent fifth jurisdiction.

**G-05 — Emergency preservation.** Define independently authorised harm threshold, minimum necessary action, expiry, restoration, appeal, audit and remedies. U does not automatically activate emergency authority; A does not convert into U merely because the result is undesirable.

**G-06 — Operational hysteresis.** Define workload measurement, subdivision and consolidation thresholds, persistence windows and independent review. These are staffing and coverage rules, not constitutional jurisdiction rules.

### Provisional event/guard/transition matrix — no new constitutional authority

| Current state | Event | Required guard | Transition / effect |
|---|---|---|---|
| Created | Authority validation | Competence, forum, contextual mandate and legitimate participation established, including three distinct lawfully selected holders | Open voting under unique decision ID; otherwise hold/reject without a vote |
| Voting open | First valid position ballot | Authenticated eligible official Steward; correct decision ID and position; no prior accepted ballot for that position | Atomically record ballot and updated position state |
| Voting open | Matching second valid ballot | Two distinct authorised official positions; same decision ID and current valid context | Atomically fix F/A result; third-position ballot no longer changes substantive outcome |
| Voting open / unresolved | Split, U or missing decisive position | No matching valid majority yet | Remain pending; consider separately authorised continuation routes, not an automatic new mandate |
| Voting open / unresolved | Steward absence or conflict | Actual event classification, eligible authorised route and position exclusivity | Await, initiate authorised expanded constituent vote, or activate lawfully appointed bounded parallel replacement; otherwise hold |
| Constituent expanded vote | Constituent resultant returned | Independently authorised expansion; one-resultant-for-one-position; unique Steward participation within the whole decision | Record exactly one original-position resultant; re-evaluate same decision ID |
| Any nonterminal voting state | Duplicate or stale vote | Same ID/position already transitioned, or invalid mandate | No second vote or state effect; record duplicate receipt or reject |
| Determined | Ordinary implementation trigger | All three official ballots received, applicable Clock/effective-time transition and revalidated host authority | Initiate lawful host action without re-voting |
| Determined | Lawful emergency implementation trigger | Separately lawful emergency authority and current host-state checks, not mere urgency or the vote | Initiate bounded host action without waiting for Clock |
| Action pending | Resultant action receipt / retry | Distinct action identity; host-owned state; atomic durable idempotency | Complete each authorised action once; duplicate delivery causes no repeat consequence |
| Emergency action committed; voting record incomplete | Outstanding third official ballot | Valid remaining position authority and current vote state | Record mandatory third ballot once; complete voting record without changing fixed result or replaying action |
| Completed | Later evidence | Historical provenance permission | Append attributable evidence without changing committed ballots or replaying action |
| Completed | Appeal, new evidence, remedy, changed circumstances | Independently lawful fresh decision mandate | Create new unique decision instance with ancestry link; historical event remains unchanged |

**Orthogonal states:** substantive result, provenance completeness, position availability, host action execution and Clock timing must not be collapsed into one status. A decision can have an F/A majority while its third-position provenance remains outstanding, and its lawful action can be awaiting an ordinary Clock trigger. Parallel Stewards can provide advice without an official ballot; an expanded vote is not automatically triggered by any vacancy. State-machine triggers **route** only to existing authorised procedures. CAP ≠ PERM ≠ AUTH.

**Validation still required:** precise host state/event definitions, real appointment/expansion authority, concurrent atomic vote and action receipts, constituent identity across nested expansion, cancellation/expiry, and paused-Clock emergency transitions. This is a source-aligned developmental matrix, not a tested executable state machine.
