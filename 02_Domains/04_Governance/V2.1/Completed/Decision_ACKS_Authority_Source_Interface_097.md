# Decision, ACKS and Bounded Authority — Source Interface 097

Residual interface requirements for Governance V2.2 §§12.0h–12.0k, 54.26 and 54.38. No new authority or deployed credential-verification mechanism is established here.

## Owner attestation and recovery contracts

- Bind `expected_revision`, `mandate`, `host_authorised` and the actual ACK owner to independently verifiable owner-controlled versioned attestations and CBPR commit/effect references. The attestation must identify source owner, verifier, version, expiry and revocation. Caller-supplied `authenticated` and `scope_verified` flags are not proof.
- Specify atomic ballot recording after acceptance-time verification of identity, appointment, position, participation rights, conflict state, context and current mandate.
- Preserve distinct RECEIVED, ACCEPTED, COMMITTED and EFFECT_CONFIRMED states rather than collapsing them into ACK/REJECT. ACKS transports and reconciles owner-specific acknowledgements; the receiving host owns actual action status and effect receipts.
- Resolve atomic transition and durable outbox/inbox coupling, multi-node partitions, and crashes between physical effect and persisted receipt using authoritative host evidence. Exactly-once physical effects cannot be inferred from local transactions.
- Recover earlier ACKS architecture: migration completeness is not established, and G05 stage 090 does not exhaust that architecture.

## Cross-domain ownership boundary

Retain the interface to `03_Cross_Domain_Architecture/Execution Conformance — Evaluated Route, Actual Execution and Consequence Reconciliation — Source Resolution 001.md`. CBPR owns Action Proposal, effective target, consequence classification, scoped Action Grants, commit-time revalidation, unknown-commit reconciliation, receipts and idempotency; MKA/BRSP perform upstream route evaluation and CWA participates in contextual authority validation. Governance references a host-owned proposed action rather than establishing a parallel execution or recovery system.

Custody projection reconciliation remains distinct from action execution; see V2.2 §54.26 and `G05 — Custody Reconciliation Protocol 002.md`.

Ordinary completion requires all three official ballots; earlier fixture arithmetic is not an ordinary early-effect rule.
