# GOV-INC-013 — Voting quorum and commitment diagnostics

**Source:** Bounded Voting Context Candidate 016, `02_Domains/04_Governance/V2.1/Completed/Bounded_Voting_Context_Portable_Module_Candidate_016.md`, reduced blob `31095f877deae286e80140bb4cf91c3a346ef2bf`; complete unchanged original also preserved as `02_Domains/04_Governance/V2.1/Validation/BVC_Candidate_016_Frozen.md` and in Concord-1.3, blob `9b2c40fde3ff11959c839195b697098b614f91c9`. Candidate 015 is likewise preserved as `BVC_Candidate_015_Frozen.md`, blob `c92f08b25e7a7695ce940159890f6fec0ea6bc46`. The generic BVC specification, full record-field contract, nominal/exceptional state-machine proposals, nested worked examples and PMEDG requirements remain in those frozen sources. They are not adopted Governance provisions.

## Material for incorporation — Section 02, Chapter 12

**Destination:** `02_Domains/04_Governance/V2.2/Section_02_Chapters_011-020.md`, §12.0j (Decision Validity Gates and Event Boundaries), immediately after its opening gate-description paragraph and before the decision-event-boundary paragraph; cross-reference §12.0e for owner-evidenced commitment and unknown-state reconciliation.

**Architecture to be designed — decision-status diagnostics.** Candidate 016 §13 proposes these implementation distinctions for evaluation, not an alternative voting rule:

- Distinguish an unknown or unverifiable quorum basis/evidence (`QUORUM_UNKNOWN`) from a known quorum rule demonstrably not met (`QUORUM_FAILED`). Both withhold operative commitment, but the reason must remain separately auditable; missing proof is not evidence of a failed condition.
- Where the otherwise available ballots can be arithmetically evaluated but the forum, mandate, identity, quorum or composition gate is invalid, label that arithmetic explicitly as non-operative diagnostic evidence (`NON_OPERATIVE_TALLY`). It is not an authoritative decision/resultant.
- Distinguish the state in which all presently required commitment gates have passed and commitment is permitted but not yet proven (`COMMITTABLE`) from verified authoritative commitment (`COMMITTED`). An unknown prior commitment (`COMMIT_UNKNOWN`) is reconciled under the decision identity, consistent with §12.0e; it must not be treated as permission for blind replay.
- Verify uniqueness of occupied position identifiers as well as distinct verified holder identities throughout the decision-event graph. A duplicate holder in distinct occupied positions invalidates the forum; lawful reconstitution requires its own valid process, not silently dropping one ballot to salvage the existing tally.

## Placement boundaries

The existing §§12.0i–j already preserve bounded decision-context fields, the injective holder/position contract, equal receiving-slot weight, scope conservation and no pooling. §§12.9.2–4 preserve nine distinct holders in ordinary expanded configurations, pending versus completed U and three-official-ballot/resultant ordinary completion. The frozen candidate's seven-holder nested example illustrates the existing recursive substitution rule; do not import it as a new rule or use it to bypass the independently lawful forum or ordinary completion gate. The generic failure-state vocabulary, full field schema and PMEDG transfer/graduation work remain candidate-owner work in the frozen sources. The proposed labels are not an enacted implementation specification, new authority or altered voting mechanism.
