# GOV-INC-049 — Nested resultant proof and context identity

**Source:** `02_Domains/04_Governance/V2.1/Completed/Voting_as_Abstract_Contextual_Wrapper_Cross_Module_Review_014.md`, reduced live blob `883ef98cd35a3298e4a3655522c9bf1d11ad6e68`; complete same-path Concord-1.3 original `41feb2bf01cef52e5d50b4931fd829dc8548ec36`. Voting-specific contextual-wrapper proposal; not adoption of an independently published module.

**Destination:** `02_Domains/04_Governance/V2.2/Section_02_Chapters_011-020.md`, Chapter 12 §12.0i (Bounded voting context and conserved constituent authority). Insert after the paragraph describing the one-resultant-per-receiving-slot contract:

**Architecture to be designed — authenticated nested-resultant proof:** Define a signed or equivalently auditable and authenticated output for each constituent's one resultant, bound to the original receiving position and the specific constituent's lawful scope and validity evidence. The receiving context must validate that evidence and current eligibility/timing before accepting the resultant; valid constituent outputs do not by themselves establish the authority for their composite consequence. The precise non-replayable vote identity/provenance mechanism remains an implementation choice: assess a unique technical replay guard versus equivalent protected state/commit evidence, without treating either as a stored authority grant.

Extend the protected voting-context record paragraph:

Use only context-authorised projections of eligibility/appointment evidence; the relevance of such evidence to a verification does not itself authorise its disclosure. Specify the protected holder-identity proof at the nested context boundary without requiring unrestricted personal/credential records.

## Placement boundaries

Published §§9.41.2,12.0e,g–j,12.9.2–4,12.29.12–13 and 198.23 already preserve owner-issued authority, scope/expiry, validity, protected identity, equal receiving weight, no pooled ballots, composite permission checks, non-operative arithmetic and separate execution. Staged GOV-INC-013/017/042 supplies diagnostic and mapping proof; GOV-INC-015/032 covers general owner proof/atomic acceptance. No new portable-module authority, authority token, group vote weight or host execution permission is established. Retain only the specific resultant proof and evidence-projection design, not the historical cross-module compatibility argument.