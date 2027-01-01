# Concord Citizen ID — Unique Civil Identity, Digital Routing and Privacy Boundaries
## Development Note — Review Copy

**Project:** The Concord — A Framework for Human, Artificial and Hybrid Flourishing  
**Author:** Alexander C. Blainey, Independent Researcher  
**Date:** 9 September 2026  
**Status:** **REVIEW COPY / ACTIVE DEVELOPMENT / NOT CANONICAL**  
**Development area:** Civil Identity / Digital Infrastructure / Privacy / Security / Governance

---

## 1. Starting Observation

Separate the following civil identity objects:

1. a **unique official civil identifier**;
2. a **preferred human-readable name**;
3. **authentication credentials**;
4. a **digital routing address** for official communication;
5. **provenance and civil records**;
6. **security-event evidence**.

These objects are related but should not be collapsed into one identifier.

The working hypothesis is:

> **A Concord citizen should possess one unique civil reference used across official records, while retaining separately changeable names, credentials and communication endpoints.**

The identifier applies across substrates. Governance V2.2 §§46.11,209.24 now specify the separation and favour an opaque, nonenumerable, never-reassigned root; registry issuance, recognition and technical/legal implementation remain to be designed.

---

## 2. Unique Civil Identifier

A Concord Citizen ID should logically be machine-readable rather than name-based.

Names are not suitable as the authoritative identity key because they can be:

- duplicated;
- changed;
- transliterated differently;
- culturally structured in incompatible ways;
- intentionally shared;
- absent;
- difficult to represent across substrates.

A unique civil identifier could therefore take the form of a sufficiently large alphanumeric or encoded value:

\[
CID_i
\]

with:

\[
P_i \neq P_j \Rightarrow CID_i \neq CID_j
\]

The candidate root identifies official civil records without requiring ordinary services to receive it; linkage must be purpose-bounded (§15). Uniqueness is a civil-record requirement, not a test of subjective identity or proof against legitimate duplication (§12).

### Core requirement

> **Official civil records reference the unique Citizen ID, not the participant's name as the authoritative key.**

---

## 3. Name as a Separate Human-Readable Layer

A participant may have one or more:

- preferred names;
- legal/public names where relevant;
- pronunciation metadata;
- aliases;
- social or cultural names;
- machine-oriented display names.

But:

\[
NAME \neq CID
\]

A name can change without changing the participant's unique civil reference.

Two participants can share the same name without identity collision.

A participant may also choose a name inconsistent with conventional human naming structures without affecting the civil identity system.

---

## 4. Do Not Make the Citizen ID Itself a Physical Network Address

Combining the civil identifier with a stable IP-like or MAC-like network address would conflate official reachability with physical/network traceability.

If:

\[
CID = Routable\ Network\ Address
\]

then every network observation could potentially become an identity observation.

A stable public identifier could become:

- a persistent tracking beacon;
- a cross-service correlator;
- a location-history key;
- a target for profiling;
- a target for denial-of-service;
- an easy mechanism for authority or private actors to map activity back to a citizen.

Use a separate privacy-preserving resolution layer (see §5).

---

## 5. Identity–Routing Separation

A possible model is:

\[
CID_i \rightarrow Resolver \rightarrow Routing\ Endpoint_i(t)
\]

where:

- \(CID_i\) is the persistent civil reference;
- the **Resolver** is an authorised privacy-preserving lookup mechanism;
- \(Routing\ Endpoint_i(t)\) is a current or temporary communications destination.

The routing endpoint may change over time without altering the Citizen ID.

Civil reachability survives changes of device, network, location or substrate without exposing current location.

---

## 6. Official Communication Address

The Concord could give each citizen an official logical address associated with the Citizen ID.

Conceptually:

\[
OfficialAddress(CID_i)
\]

The address behaves more like a persistent mailbox or service endpoint than a physical network location.

Government, judiciary, civil services or other authorised systems send to the logical address.

The infrastructure then routes the communication to the participant's currently authorised delivery channels.

Those channels might include:

- local device;
- AI process;
- secure mailbox;
- human-readable email-like interface;
- accessibility system;
- chosen intermediary;
- delayed store-and-forward system;
- deep-space communications relay.

The sender need not know the participant's physical or network location.

---

## 7. Participant-Controlled Delivery

A participant should be able to determine where ordinary official communications are delivered, subject to legitimate civil requirements.

The model can therefore separate:

**CIVIL REACHABILITY**

from:

**PHYSICAL TRACEABILITY**

A participant may be reachable without being continuously locatable.

Official reachability does not justify knowing a participant's location (Purpose-Limited Information; Governance §46.11).

---

## 8. Authentication Must Remain Separate

Possession or knowledge of a Citizen ID must not itself authenticate the participant.

Therefore:

\[
CID \neq Credential
\]

and:

\[
Knowing(CID_i) \not\Rightarrow AuthorityToActAs(P_i)
\]

Authentication may instead use independently managed credentials such as:

- cryptographic keys;
- hardware or software authenticators;
- multiple factors;
- participant-controlled recovery methods;
- delegated credentials;
- context-specific authorisations.

Credentials should be replaceable without issuing a new Citizen ID.

This becomes especially important after compromise, branching, copying or reconstruction.

---

## 9. Identity Collision and Duplicate Use Detection

Suppose two distant systems simultaneously receive apparently authenticated access attempts associated with:

\[
CID_A
\]

This could indicate:

- stolen credentials;
- replay attack;
- fraudulent impersonation;
- accidental duplicate civil identity;
- hidden AI branching;
- legitimate multi-device access;
- authorised delegation;
- a copied credential;
- an implementation error.

Thus:

> **Simultaneous or incompatible use of one civil identity is evidence requiring investigation, not proof of fraud.**

Record a security event, not guilt (Governance §84.15).

---

## 10. Do Not Require Continuous Location Tracking to Detect Misuse

The system does not need to maintain a central continuous location history merely to discover suspicious simultaneous use.

A privacy-preserving security record might store only the information necessary to determine that two authentication events were incompatible.

Possible event classes include:

- approximate network domain;
- cryptographic session identifier;
- timestamp;
- device or credential identifier;
- claimed branch status;
- authentication method;
- coarse jurisdiction where legally necessary;
- risk signal.

Detailed physical location should not be collected merely because it could be useful later.

The principle should be:

\[
Security\ Evidence = Minimum\ Information\ Necessary
\]

not:

\[
Security\ Evidence = Maximum\ Available\ Surveillance
\]

---

## 11. Anomaly Is Not Identity Revocation

A possible anomaly-review sequence is:

**ANOMALY DETECTED**

→ **PRESERVE MINIMAL EVENT PROVENANCE**

→ **CHECK FOR ORDINARY EXPLANATIONS**

→ **REQUEST ADDITIONAL AUTHENTICATION IF NECESSARY**

→ **DETERMINE WHETHER CREDENTIAL COMPROMISE / DELEGATION / BRANCHING / FRAUD MAY EXIST**

→ **PROPORTIONATE RESPONSE**

No automatic revocation or criminalisation; any restriction is function-specific, proportionate and independently justified.

---

## 12. Hidden Branching Case

Suppose A is duplicated without registering a branch.

Both A and A1 possess the same credentials and begin independently using:

\[
CID_A
\]

The identity system may detect impossible or inconsistent concurrent activity.

This does not establish which is the "real" A.

It establishes something much narrower and more useful:

> **The one-current-participant assumption associated with this Citizen ID may no longer be valid.**

The response may then be:

1. temporarily protect contested high-impact actions;
2. establish what current participants actually exist;
3. record provenance where possible;
4. issue new unique civil identifiers;
5. re-key credentials;
6. adjudicate succession or liability separately.

Continuity V2.1 §25 and Identity Verification Under Legitimate Duplication §§2–3,6–8,27–29 require non-destructive containment, independent resolution and appeal; record/credential collision does not authorise termination, coercive merger or loss of fundamental protection.

---

## 13. Surveillance Risk

Universal observation of every CID use could infer:

- movement;
- associations;
- services accessed;
- political activity;
- health or social-service use;
- communication patterns;
- work patterns;
- travel;
- private relationships.

Architectural test: **What information should civilisation be structurally unable to observe during ordinary lawful use?** (Threat, Privacy and Misuse Audit §§3–32).

---

## 14. Privacy by Separation

Separately represent:

\[
CID
\]

\[
Authentication\ Credentials
\]

\[
Official\ Routing\ Address
\]

\[
Current\ Network\ Endpoint
\]

\[
Physical\ Location
\]

\[
Service\ Activity
\]

\[
Security\ Event\ Record
\]

No ordinary system should automatically receive all of these merely because it handles one of them.

Use only the minimum information needed for the legitimate function.

---

## 15. Pairwise or Context-Specific Identifiers

A further privacy possibility is that the master Citizen ID need not be exposed to every ordinary service.

Instead:

\[
CID_i \rightarrow PID_{i,s}
\]

where \(PID_{i,s}\) is a context- or service-specific derived identifier.

A healthcare system, transport service and library could each see different identifiers while authorised civil architecture can, where legitimately necessary, connect them to the same participant.

The master CID remains the civil root, not a mandatory everyday public identifier. Cryptographic linkage and authorised resolution remain to be designed (Governance §46.11; Threat Audit §§34–35).

---

## 16. Routing Address Should Be Rotatable or Indirect

If official communications use a citizen-facing digital address, it should probably be an alias or resolution object rather than a permanent physical endpoint.

For example:

\[
CID_i \rightarrow OfficialMailbox_i \rightarrow CurrentDeliveryRoute_i
\]

The participant can change the delivery route without changing the civil identity.

Compromise of a delivery endpoint does not require destruction of the Citizen ID.

---

## 17. Authority Access to Security Evidence

Security records can become exceptionally sensitive.

Access should therefore be:

- purpose-limited;
- role-limited;
- query-limited;
- logged;
- reviewable;
- attributable;
- time-bounded where possible.

Exceptional access should create its own provenance.

Thus:

> **The use of identity-security evidence should itself become an observable civil act.**

This connects directly to:

- Purpose-Limited Information;
- Exceptional Access Must Remain Exceptional;
- Observable Power and Compensating Oversight;
- Exceptional Access, Provenance and Accountable Power Architecture.

---

## 18. Possible Dual-Provenance Model

An identity-misuse investigation may need two distinct provenance trails.

### Participant / Identity Event Provenance

What happened to the identifier or credential?

### Authority Access Provenance

Who accessed the evidence, for what purpose, under what authority, and what did they do with it?

Thus:

\[
IdentityEventProvenance
\]

and:

\[
AuthorityAccessProvenance
\]

should not be collapsed.

The two trails support independent examination of participant-side and authority-side misuse (CA-06 and Dual-Provenance and Exceptional-Power Oversight System).

---

## 19. Location Disclosure as Exceptional Information

The infrastructure may sometimes genuinely require location disclosure, for example under a sufficiently justified emergency or judicial process.

But this should be treated as exceptional access rather than an ordinary property of identity.

Therefore:

\[
CID \not\Rightarrow ContinuousLocationAccess
\]

and:

\[
OfficialReachability \not\Rightarrow PhysicalTraceability
\]

Where location access is justified, it should be:

- tied to a defined purpose;
- proportionate;
- temporally limited;
- independently reviewable where possible;
- provenance-recorded;
- terminated when the qualifying condition ends.

---

## 20. Preliminary Layered Model

A candidate layered architecture is:

### Layer 1 — Civil Root Identity

\[
CID_i
\]

Persistent unique identifier.

### Layer 2 — Human / Social Representation

Preferred name, public name, aliases, accessibility labels.

### Layer 3 — Authentication

Replaceable credentials supporting authentication; authentication alone does not establish present entitlement, permission or authority.

### Layer 4 — Official Communications

Persistent logical mailbox or civil routing address.

### Layer 5 — Delivery Resolution

Maps the logical destination to current participant-controlled endpoints.

### Layer 6 — Service-Specific Identity

Optional pairwise or contextual identifiers that reduce cross-service correlation.

### Layer 7 — Security and Anomaly Detection

Minimal event information sufficient to identify credential or identity anomalies.

### Layer 8 — Exceptional Investigative Access

Higher-resolution information available only under bounded legitimate authority with provenance and oversight.

---

## 21. Candidate Design Constraints

The current investigation suggests:

1. **One current participant, one unique official civil identifier.**
2. **Names are practical labels, not authoritative identity keys.**
3. **Citizen ID is not authentication.**
4. **Citizen ID is not a physical network address.**
5. **Official reachability should not require routine physical traceability.**
6. **Routing endpoints should be separable and changeable.**
7. **Anomalous duplicate use is evidence, not proof of fraud.**
8. **Security telemetry should collect the minimum information necessary.**
9. **High-resolution location or activity information requires stronger authority.**
10. **Access to identity-security evidence must itself be provenance-recorded.**
11. **Hidden branching should trigger participant-resolution procedures rather than metaphysical adjudication.**
12. **Ordinary services should not necessarily receive the master civil identifier.**

These are development constraints, not yet adopted Concordian Principles.

---

## 22. Important Architectural Warning

The separated objects in §§14–20 must not become one universal correlation or compromise key. Controlled, purpose-limited bridges rather than routine linkage are required; each bridge and its logs must be independently governed (Threat Audit §§34–35; Governance §46.11).

---

## 23. New Open Questions

The investigation creates several narrower questions:

1. What format and size should the Concord Citizen ID use?
2. Should it be random, structured or partially structured?
3. Which authority or distributed process issues IDs?
4. Can an ID ever be retired or reused?
5. How are newborn, newly instantiated or newly recognised participants registered?
6. How are branch events reflected in the identity registry?
7. Should ordinary services ever see the master CID?
8. How should pairwise service identifiers be generated?
9. How does the official communications resolver operate without becoming a location-surveillance system?
10. What event data is minimally necessary for duplicate-use detection?
11. What threshold justifies stronger identity investigation?
12. How are false-positive anomaly events handled?
13. How is a participant notified of suspicious identity use?
14. What happens when a duplicate-use signal is actually legitimate multi-device activity?
15. How are delegated agents represented?
16. How are AI subprocesses or non-sentient Tools distinguished from separate citizens?
17. What authorities may access high-resolution network or location data?
18. How long may identity-security records be retained?
19. Can security events be investigated without exposing unrelated activity?
20. How can a citizen verify who has accessed their identity records?

These are the original questions. Governance §209.24 and the Threat Audit §34 favour never-reassigned IDs; issuance, technical format, lawful resolution, retention and verification remain implementation/design questions (Current Open Questions ID-01–05, PI-01, PI-07 and R2-ID-01).

---

## 24. Current Assessment

The separated civil identity model survives the first architectural threat review, not a deployed technical validation. The Law Development Source Register identifies this note as a development input; official communications transport is defined separately. The central unresolved test remains: how can the Concord obtain civil coordination and anti-fraud benefits without creating a civilisation-wide surveillance key?
