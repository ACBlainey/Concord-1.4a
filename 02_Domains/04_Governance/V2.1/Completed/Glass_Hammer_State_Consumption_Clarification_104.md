# Glass Hammer — State-Conditioned, Single-Use Authority 104

**Status:** user-directed clarification to correction 103; implementation/source reconciliation required.

The state-conditioned, single-use authority rule, fresh enabling state, replay prevention and external-effect reconciliation are incorporated in Governance V2.2 §§12.0e, 12.0g–i. Retained below are the explicit transaction contract and implementation requirements.

## State transition contract

For a given event identity E and action A:

- Verify the authoritative current state S and all context guards for A, including any independently required consent, rights, scope, necessity, and relevant safeguards.
- Permit only the defined transition S --(E,A)--> S'. No generic authority token is minted.
- Commit a durable, immutable event record and the new state as **one atomic state-machine transaction**. Once S' is committed, replay of E or A against S must not succeed.
- Distinguish duplicate requests for E (return prior outcome, no new transition) from new event identities that lack a fresh legitimate enabling state (reject). Merely choosing a new event ID must not recreate authority.
- If an external host effect is involved, the local state transition cannot by itself guarantee an atomic physical consequence. The host must reconcile actual effect identity and unknown-commit outcomes; do not blindly replay. Document the external boundary rather than claiming distributed atomicity.
- An ACK is evidence of receipt or reconciliation, not authority or a new enabling state.

## Correction to earlier stages

Stages 100–101 model validity windows and revocable prerequisite evidence, not a continuously valid authority resource. Stage 102 demonstrates an evidence-check/effect race, but **the primary authority mechanism is state-conditioned consumption**, not an authority lease. The proposed one-use lease/commit-fence must not be promoted as Concord's authority model. Stage 103's 'authority at exact decision/act' remains correct but incomplete without **mandatory state change and non-repeatability**.

## Follow-up executable validation

Implement an atomic compare-and-transition journal, test concurrency, replay with same and different IDs, stale state, failed guard, restart durability, and external-effect uncertainty. Keep owner boundaries with CBPR, MKA, BTA, G05 and the state-machine architecture. Original legacy glass-hammer text still requires recovery; this note preserves the user's explicit clarification without falsely attributing it to a located historical file.
