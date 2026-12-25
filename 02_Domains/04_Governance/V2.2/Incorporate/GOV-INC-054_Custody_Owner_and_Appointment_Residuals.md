# GOV-INC-054 — Governance custody, owner mapping and appointment residuals

**Source:** `02_Domains/04_Governance/V2.1/Outstanding_Issues_Register.md`, exact Concord-1.3 and pre-review V1.4a blob `73bc11c9bcc3f78270eac16ab41a10143c0fbdb3`. The October 2026 V2.1 audit is closed. Its historical status labels, superseded quorum discussions, fingerprints and comparison history are not new operational architecture.

## Section 06 — Chapter 54 §54.26, Custody Reconciliation — Independent Owner Projections

Insert after the existing protocol boundary in **Custody Reconciliation — Independent Owner Projections**, before **Negative invariants**:

**Governance record lifecycle:** Apply the established Concord-wide allocation of records: working/live records remain with the active system domain responsible for their current function; non-live records transfer to Historical for long-term custody. A completed Governance decision record can become non-live while separately owned implementation, review, remedy or consequences remain live. Conversely, completion of one act does not make a record non-live if it still serves an active function. The competent owner determines the record's lifecycle state; preserve linked live references and independently applicable protections without creating duplicate unrestricted masters. Use Historical's existing HCM-1 custody modes (TRANSFER, DUAL_CUSTODY, REFERENCE_PRESERVATION) and HI-1 handoff interface for justified transitional or exceptional configurations. These modes do not override the default allocation of live/non-live custody.

Source: the source register's **Authorial rule — active-domain custody and Historical non-live custody** and **G-017/G-020 — Historical source-verified custody interface reconciliation**, 12 October 2026. Existing Historical schema: `02_Domains/06_Historical/Historical Domain — Formal Schema Set 002 — Core Objects and Interfaces.md`, §§12, 17 (blob `a1397b7285e8e6f322be433d37ac27af4bf0c120`). Do not reproduce that owner's schema or invent another handoff contract.

## Section 06 — Chapter 54 §54.37 (Decision Architecture Principle), Multi-Owner Acknowledgement Contract

Insert after the paragraph identifying Stage 090's caller-supplied owner list as non-authoritative:

**Architecture to be designed — authoritative owner-set resolution:** Establish how the competent authoritative owner identities and complete required acknowledgement set are independently established for the actual objects and domain context. A caller-supplied owner list is not authoritative. Specify the owner/source-of-truth mapping and its validation at the reconciliation boundary; do not treat a journal of caller-selected acknowledgements as independently verified multi-owner agreement.

Source: G-017/G-018/G-020 and the **Reusable architecture audit / G05 mapping and remaining real gaps**. Existing §54.26 already requires independent owner acknowledgements, signed lineage, revisions, real access controls and lawful HI-1/HCM-1 acceptance; do not duplicate them. Cross-reference Chapter 198's G-018 owner-adapter design boundary; this is an addition to §54.37 rather than a duplicate of §54.26.

## Section 02 — Chapter 12 §12.29.10, Steward appointment: settled constraints and unresolved founding mechanism

Extend **Architecture to be designed — stewardship appointment and founding legitimacy** with the following expressly non-adopted design considerations:

If a bounded appointing Steward or board is later selected, evaluate independent membership and recusal, rotating or distributed membership where appropriate, auditable selection reasons under protected candidate-record constraints, challenge/appeal, and safeguards against self-appointment and reciprocal patronage. These are candidate anti-capture safeguards to be assessed, not a required board, a chosen appointment procedure or a new authority. Keep the distinction between founding legitimacy, ordinary vacancies and independent bounded appointment competence.

Source: **Steward appointment — bounded HR-style appointment and founding bootstrap** and **Authorial scope control — Steward appointment remains provisional**, 12 October 2026. Shared selection/allocation is the owner architecture (`03_Cross_Domain_Architecture/Stewardship_Selection_and_Allocation/README.md`, §§10–13, blob `a5d7741514bb76fd158caff1f3e7bd0878fadfca`). Existing §19.18 and §12.29.10 already preserve nonconformist ascension, evaluation deferral, separate eligibility, selector, mandate, tenure and anti-capture design; no universal formula or board is prescribed.

## Placement boundaries

G-001–003 settled ordinary triad constitution/completion, independently authorised emergency timing and the confidence metric; G-004–G-022 design boundaries already occur in §§12.29.13, 29.8.2, 54.26, 100.18, 132.14, Chapter 198 and the staged GOV-INC-025 implementation residual. G-023–027 are historical audit/readiness/validation matters, not a governance graduation gate. Preserve existing owner architectures and defer workflow-specific interfaces until actual workflows justify design. No operational V2.2 section is modified by this staging file.
