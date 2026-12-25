# GOV-INC-017 — Decision-event boundary proof and communications recovery

**Source:** `02_Domains/04_Governance/V2.1/Completed/Decision_Event_Boundary_Source_Limited_Review_018.md`, live reduced blob `144055dfb8c463a765361e1bb09faf13300ce6ea`; complete same-path Concord-1.3 original `b9e277a2bb374da496f54171e260ef18eefb7abb`. Authorial decision-state and ACKS clarifications dated 12 October 2026. This is staged material, not published incorporation.

## Section 02, Chapter 12 §12.9.3a — Vote-specific bounded authority and decision-event identity

**Destination:** `02_Domains/04_Governance/V2.2/Section_02_Chapters_011-020.md`. Extend the final decision-event record paragraph with the following additional fields:

For authoritative decision-boundary proof, explicitly record the intended consequence and independently verified closure or commit state of relevant related events. Before giving an apparent new stage a separate uniqueness domain, establish the actual relationship and authority from these fields together with the existing question/version, mandate, jurisdiction, ancestry and identity evidence. Unknown related-event status must not be taken as proof of separateness.

## Section 02, Chapter 12 §12.29.13 — deferred implementation interfaces, G-007

Extend G-007: Specify which reconsideration initiators or forums are competent, under which conditions, and distinguish a new substantive decision, a validity-only appeal/review and any otherwise lawful review procedure. Resolve the corresponding completion/closure predicates and owner responsibilities. Do not invent a universal appeal route or treat review as authority to reopen committed ballots. The original standalone Triadic Governance Decision Protocol was not recovered during the source-limited 018 review; verify that source before claiming complete protocol recovery.

## Section 02, Chapter 12 §12.0h — Cross-owner execution, acknowledgements and independent review

Insert after the existing **Open owner contracts** paragraph, adjacent to the staged GOV-INC-015/016 ACKS contract additions:

**Architecture to be designed — durable communications ordering:** Persist the uniquely identified decision, ballot or action intent and applicable authoritative local transition/outbox state before transmitting the outbound request. Persist the correlated receiver acknowledgement and reconcile its revision after receipt. The local persisted intent or transition does not establish remote commitment or external effect. This is the authorial ACKS communications-interruption design direction, not a deployed protocol. The retired 090 projection prototype (Concord-1.3 `02_Domains/04_Governance/V2.1/Validation/g05_reconciliation_acknowledgements_090.py`, blob `d35ec1d7591513e10b8a223f9489d992e485de18`) remains archival evidence, not a second authority or execution service.

## Placement boundaries

The remainder of BoundaryProof(S), immutable historical events, new-instance authority, state-gated idempotency, ordinary third-ballot completion, lawful continuation routing and protected alias uniqueness are already covered in §§9.41.2, 12.0e–j, 12.9.3a–4a and 12.29.13. Existing §12.0h and staged GOV-INC-015/016 already cover acknowledgement identity, owner/mandate validation, physical-effect uncertainty, status query before retry, durable transport coupling and earlier ACKS lineage. Add only the explicit pre-send persistence and post-receipt reconciliation sequence here. Do not resurrect retired fixtures or infer authority from them.