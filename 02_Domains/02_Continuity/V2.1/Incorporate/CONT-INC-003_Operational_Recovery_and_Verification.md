# CONT-INC-003 — Operational recovery and verification

**Source:** `02_Domains/02_Continuity/Continuity Protocol Companion Upgrade 001 — Operational Recovery and Verification Architecture.md` (live blob `e84cdc6a89a55d15ea58ad0a6fdeec60e760b960`; exact same-path Concord-1.3 original `e84cdc6a89a55d15ea58ad0a6fdeec60e760b960`). Material for later incorporation only. Published V2.1 remains unchanged.

## Section 05, Chapter 41 — Continuity Services

**Destination:** `02_Domains/02_Continuity/V2.1/Sections/Section_05_Chapters_041-050.md`, after the existing service list and voluntary-participation text, before Chapter 42. Add proposed §§41.1–41.5.

### 41.1 Declared continuity object and disruption envelope

For each consequential continuity assessment identify the legitimate valuable function/object and the disruption envelope it must survive. Objects may include service, knowledge, responsibility, operational capability, infrastructure, provenance, institutional function, identity state or correction/review capability. The current implementation need not be the object; a different implementation may legitimately preserve the function.

State the particular failure boundary assessed: component, building/site, credential or identity plane, supplier, staff, institution, region, long-duration technological decay or other relevant envelope. Evidence under one envelope does not establish recoverability under another. Record material excluded or unknown threats.

### 41.2 Required state and recovery targets

For the declared object and target distinguish:

- **CS1 Recorded:** relevant information/state exists.
- **CS2 Accessible:** intended future users/systems can lawfully retrieve it.
- **CS3 Interpretable:** meaning, context and provenance can be understood.
- **CS4 Actionable:** procedures, dependencies and current permissions permit use.
- **CS5 Recoverable:** sufficient enabling capability exists or can realistically be reconstructed to restore the required function.
- **CS6 Operational:** the audited target function is presently operating in the audited role.

These states are object-relative. A high component state is not high system recoverability; a tested standby not presently carrying the target function can be CS5, not automatically CS6. State the required level. Where material define **Recovery Time Objective (RTO)**, maximum acceptable time to reach the required state; **Recovery Point Objective (RPO)**, maximum acceptable state/history loss between last usable preservation point and disruption; and **Minimum Acceptable Function (MAF)**, complete minimum functional set including applicable capacity, destination, quality, safety and provenance. Every mandatory target dimension must be satisfied. Legitimate domain obligations/authority supply these requirements; Continuity does not invent acceptability thresholds.

### 41.3 Evidence and minimum recovery basis

Identify material dependencies, their availability and evidence status (verified, documented, inferred, unresolved). Criticality depends on object, envelope, recovery target and available paths: critical on one path need not be critical on another. A named dependency or recovery plan is not proof of availability or recoverability. The minimum recovery basis is the evidenced set of preserved state, artefacts, provenance, instructions, tools, credentials, prerequisite capabilities, successor/handoff information, verification tests and known failure records needed to reach the target. It need not reproduce the original system. Evaluate correlated failure across physical, credential, supplier, software, knowledge, infrastructure and other dependencies; copy count does not establish independence.

### 41.4 Restoration, succession and verification

For the declared object and target record the continuity route: trigger → responsible actor/system → recovery source → required dependencies → restoration sequence → expected output → verification → failure route. Completion of restoration is not verification. For high-consequence claims, perform practical recovery exercises where justified rather than rely on documentation alone. Check current validity; a technically actionable artefact can be obsolete, unauthorised or superseded. Never restore old authority or configuration merely because it was preserved.

Where the route uses succession, record the function/responsibility, predecessor state, successor, knowledge and capability handoff, independent authority/permission, activation, verification and unresolved liabilities/dependencies. A legitimate appointment does not establish successful handoff. Chapter 62 governs succession/authority; this is the operational verification interface, not a grant of appointment or execution authority.

### 41.5 Claim discipline and record

Preserve uncertainty about dependencies and alternative recovery paths; the evaluation space is bounded. No additional dependency/path found is not proof none exists. A claim must not exceed recovery evidence: archive existence is not recoverability, one successful test is not universal resilience, current accessibility is not future interpretability and formal succession is not successful handoff.

For consequential assessments record: object; legitimate value/function; disruption envelope; required state; RTO/RPO/MAF where applicable; critical dependencies and evidence status; recovery basis; current continuity state; restoration/succession route; verification evidence; uncertainties; provenance; and review trigger.

Use existing domain-owned knowledge/dependency, prerequisite technological capability and state/review interfaces. KCS knowledge/dependency evidence is not Continuity success or authority; recovery evidence may inform State Map/maturity and Clock/event-triggered review, without assigning civil priority, custody or authority. The competent owners retain their own functions.

## Section 05, Chapter 49 — Continuity of Civilisational Services

Extend the existing recovery-interface paragraph:

Review continuity mechanisms when material dependencies, formats, technology, responsible actors, threats, continuity objects or requirements change, or when recovery tests fail. Retain useful superseded mechanisms as provenance, not live procedure merely because they are historical.

## Placement boundaries

Chapters 1–5, 15, 23–27, 40–49, 62–66 already preserve valued capability, lawful restoration, recurring stewardship, independently authorised succession and owner boundaries. The new assessment chain, six states, recovery targets, evidence, failure envelope, minimum recovery basis, verification/record and concrete review triggers add operational specificity without repeating constitutional principles. Historic 42/42 specification-transfer evidence and PMEDG/graduation chronology remain in the archived companion; they do not establish empirical/deployed validity. CONT-INC-004 adds only additional recovery-distance/graph detail.
