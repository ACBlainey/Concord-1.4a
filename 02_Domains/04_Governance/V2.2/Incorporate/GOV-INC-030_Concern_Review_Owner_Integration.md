# GOV-INC-030 — Concern review owner integration

**Source:** `02_Domains/04_Governance/V2.1/Completed/Glass_Hammer_Concern_Review_Existing_Domain_Integration_116.md`, reduced live blob `cddc12ada656a622ca097474d2e459344d4a0009`; full same-path Concord-1.3 original `05b46ddda84972ca5e2a8a965183699694c5befa`. Published incorporation pending.

**Destination:** `02_Domains/04_Governance/V2.2/Section_02_Chapters_011-020.md`, Chapter 12 §12.0h (Cross-owner execution, acknowledgements and independent review). Insert after the append-only Steward concern paragraph, before **Open owner contracts**.

## Material for incorporation

**Architecture to be designed — concern review integration:** Connect the protected concern outbox to the existing STRA review-routing, Civil Contact intake and Historical provenance interfaces. Deduplicate repeated delivery of the same review ground without collapsing distinct grounds. Resolve the concern referral and replacement-decision authority assertions through the competent jurisdictional owner and independently verified issuer mapping, using the existing attestation requirements. Define protected coercion/peer-pressure reporting, pseudonymous identity and evidence-access safeguards jointly with the relevant contextual-information, Judiciary and Historical owners.

**Replacement-panel design question:** Evaluate the proposal that the original Steward whose vote is under review be excluded from a separately authorised replacement decision where needed to establish independence. Resolve the exact scope of exclusion and eligibility with the Judiciary and legitimate Governance decision owners; the concern alone does not establish that exclusion is justified. Retain this as an unresolved selection safeguard, not a change to the secured original vote.

## Placement boundaries

The published §12.0h already specifies append-only concerns, distinct review grounds, owner-separated review/remedy, separate authority for a stay/replacement/new decision and immutable committed ballots; §§12.0c–d protect sealed-ballot disclosure. Stage GOV-INC-054 already addresses authoritative owner-set resolution, and GOV-INC-015/016 owner attestation binding. The residual here is their application to concern-specific routing, protected coercion reports and unresolved panel eligibility. Source 115 remains a distinct pending source for further comparison. Existing owner interfaces verified read-only: Judiciary Matter Intake Adjudication Review and Closure 001 blob `d163490518065f1695eb230c68338c0238604a4e`, Historical Cross-Domain Interface Test 002 blob `a4da6042b8af03363c8342b97165a2281f4a82ae`, STRA Review Composition Source Resolution 001 blob `ad93bdecb8d90fadde2be9a841050ba03cffb67b`. Do not invent a review service or modify those owners.