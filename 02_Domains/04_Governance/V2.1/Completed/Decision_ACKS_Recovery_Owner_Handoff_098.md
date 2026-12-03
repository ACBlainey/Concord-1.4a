# Decision–ACKS Recovery: Owner Handoff and Failure Matrix 098

Residual recovery interface for Governance V2.2 §§12.0h–12.0k, 54.26 and 54.38. Owner boundaries remain those of the existing CBPR, BTA, KCS, Historical and G05 architectures; this companion creates no authority.

## Specific recovery requirements

| Point of interruption | Known evidence | Safe continuation |
|---|---|---|
| Before durable ballot receipt | No owner commit established | Query decision owner by same event/position ID; only re-present the same vote with valid mandate |
| Ballot committed, response lost | Decision-owner revision and position record | Return recorded outcome; no second ballot or new decision ID |

At material commit, atomically claim the idempotency identity where the receiving host supports it. Failed attempts retain their history. KCS retains stale/disputed dependency states.

Distinguish owner receipt, acceptance, commit, effect and projection agreement as five separate states. None silently implies another. An ACK can establish an execution receipt only when its authenticated type and evidence establish that specific fact.

## Remaining implementation

- Recover earlier ACKS-specific sources absent from V1.3, retaining version distinctions.
- Derive actual CBPR action-grant and host status-query schemas and bind G05 event/revision/owner attestations.
- Establish recovery contracts across separate durable processes for partition, replay, crash after external effect but before receipt, expired grant and owner disagreement. Local transactions do not establish external exactly-once effects.
- Resolve BTA/KCS/Historical and domain-specific emergency interfaces.

See ACKS 097, Governance V2.2 §54.26 custody reconciliation, and `03_Cross_Domain_Architecture/Execution Conformance — Evaluated Route, Actual Execution and Consequence Reconciliation — Source Resolution 001.md`. Ordinary ballot completion and separately authorised emergency action follow Chapter 12.
