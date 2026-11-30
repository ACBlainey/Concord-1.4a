# G-03 — Outcome Determinacy, Deferred Participation and Provisional Vote Supersession 048

## Remaining continuity and position-state implementation requirements

V2.2 §§12.0f, 12.9.4a, 12.9.8–9 govern deferred original participation, expanded resultants, bounded temporary replacement and non-official provisional indications. Three distinct lawfully selected holders constitute the forum; all three official ballots are mandatory for ordinary completion. Separately lawful emergency action may proceed after two matching official ballots, without waiving the remaining ballot obligation. Official committed ballots are immutable; only a separately authorised non-official, non-consuming provisional indication may be replaced before official commitment.

- A material-conflict recusal is not equivalent to ordinary absence; a disqualified Steward cannot regain the position simply by returning. Insufficient-information abstention remains distinct from vacancy.
- A temporary replacement's unconsumed position authority expires or is relinquished under the lawful pre-commit return/handover procedure. Returning original Stewards must satisfy current eligibility and handover checks. A pending provisional state must not confer indefinite temporary authority.
- Replacement of a non-official indication is an explicit state transition with timestamps, authority source and audit trail. Preserve the earlier indication as distinct immutable provenance, not an official ballot or a fourth vote. No simultaneous counting of original, substitute or expanded-resultant ballots for one position.

## Position-state model to be finalised

`POSITION_PENDING` → `PROVISIONAL_POSITION_INDICATION` (non-official, non-consuming) → `OFFICIAL_POSITION_VOTE` → `POSITION_FINALISED`

The provisional indication is optional. A lawful temporary replacement or expanded resultant may fill the position under its own mandate. Only a valid official commitment consumes vote-specific authority; no return or subsequent event may overwrite it. The record separately carries `OUTCOME_DETERMINED` or `OUTCOME_UNDETERMINED`, without falsely declaring complete provenance or consequential authority.

## Open implementation interfaces

1. Define the return deadline, pre-commit handover, expiry and archival/finalisation semantics when the original never returns. No administrative finalisation may waive an outstanding mandatory official ballot for ordinary effect.
2. Specify prospective record and effect reconciliation after irreversible external consequences, including independently authorised remedy or reconsideration. Completed events remain immutable; a new substantive decision requires a distinct lawful instance, fresh authority and current-state assessment.
3. Specify which continuity route applies to ordinary absence versus conflict recusal, the legitimate appointment issuer and the eligibility/return safeguards for each route.

The state model is an implementation design, not a new grant of authority. Superseded quorum, third-vote and official-ballot replacement proposals remain preserved in the full V1.3 original.
