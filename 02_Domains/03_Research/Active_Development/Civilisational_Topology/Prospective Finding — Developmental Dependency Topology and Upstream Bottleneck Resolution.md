# Prospective Finding — Developmental Dependency Topology and Upstream Bottleneck Resolution

**Status:** V1.2a PROSPECTIVE FINDING / TESTABLE  
**Date:** September 2026  
**Canonical effect:** NONE  
**Origin:** CDRP → TIF-001 → Civilisation Clock dependency observation

# 1. Finding

**Developmental Dependency Gap (DDG):** a required capability has an identifiable legitimate owning system, but that upstream system has not reached the maturity required by one or more dependents. Local coherence does not imply ability to advance.

Distinguish Structural Gap (no adequate function/owner), Integration Gap (adequate function exists but connection is inadequate), and DDG (correct owner, insufficient maturity). See CRADP §§13–14 and CDT Foundations §§4–10.

# 2. Core Relation

A --requires x--> B; M(B) < R(B|A,x), where M is owner maturity and R the maturity/capability required to satisfy A. This is a DDG: identify the legitimate owner, assess maturity, develop the owner, propagate and retest rather than automatically invent a local subsystem. See CRADP §§12–19.

# 3. Bidirectional Developmental Information

Dependency topology carries information in two directions.

## Downstream

**Capabilities flow downstream.**

An upstream system's developed functions enable dependent systems.

## Upstream

**Unmet requirements flow upstream.**

A downstream system can reveal that an upstream owner lacks a capability now required by the wider architecture.

Therefore:

Upstream Capability → Downstream Development

while:

Downstream Unmet Requirement → Upstream Development Signal.

This creates a recursive developmental feedback structure.

# 4. Upstream Bottlenecks

**Upstream Development Bottleneck (UDB):** multiple independent systems A–D require a capability legitimately owned by the same insufficiently developed upstream system U. Prefer developing U, propagating the capability, retesting A–D and retaining surviving local residuals over independent local patches. See CDT Foundations §§9–10,16; Mathematical CDT §§20–24.

# 5. Development Priority

The most underdeveloped system is not necessarily the system that should be developed first.

Development priority should consider at least:

- maturity deficit;
- number of downstream dependencies;
- criticality of the required capability;
- severity of blocked downstream development;
- whether one upstream improvement can satisfy multiple domains;
- whether delay creates safety/rights/continuity risk;
- whether the dependency is genuine or only convenient.

A numerical score is not yet justified.

The dependency graph itself should first be tested as a qualitative prioritisation mechanism.

# 6. Developmental Levelling Reinterpreted

Levelling is dependency-aware, not uniform nominal maturity: map owned capabilities and dependencies, identify maturity deficits and bottlenecks, develop prerequisites, propagate, retest, repeat, then advance abstraction layer when sufficient. See CDT Foundations §§18,24 and CRADP operating cycle.

# 7. Gap Attribution Rule

A gap observed in system A should not automatically be attributed to A.

Candidate diagnostic:

MissingRelation(A,r)
+ ExplicitOrLegitimateOwner(B,r)
+ Maturity(B)BelowRequired
→ DevelopmentalDependencyGap(A→B,r)

and:

DevelopmentalDependencyGap(A→B,r)
→ DoNotCreateDuplicateLocalSubsystemInAWithoutIndependentNeed.

This extends the existing architectural-unit anti-false-positive rule.

# 8. First Candidate Empirical Case — Civilisation Clock

CDRP exposed the need for consequence-relevant ordering of divergent civil events.

Initial classification produced TIF-001.

Subsequent architectural reasoning identifies the early-stage **Civilisation Clock** as a plausible legitimate owner of at least part of this temporal/dependency function.

Therefore the case becomes:

CDRP
→ consequence-relevant ordering requirement
→ Civilisation Clock
→ assess Clock maturity
→ develop Clock if required
→ retest CDRP/TIF-001.

The hypothesis is stronger if the Clock is independently found to be upstream of multiple other systems.

# 9. Falsification Conditions

The model is weakened if:

- apparent upstream dependencies repeatedly prove artificial;
- developing the proposed owner does not resolve downstream gaps;
- most requirements still require domain-local mechanisms;
- dependency mapping merely redescribes document references without predicting useful development order;
- high-connectivity systems are not development bottlenecks;
- the model systematically routes functions to inappropriate owners;
- local solutions outperform upstream development without architectural duplication or inconsistency.

# 10. Test

Construct a dependency map centred on the Civilisation Clock.

For every candidate dependent:

1. identify the required capability;
2. verify that the Clock is a legitimate owner rather than merely related;
3. determine whether the capability currently exists;
4. classify current maturity;
5. determine whether missing Clock development blocks the dependent;
6. specify the minimum Clock extension;
7. predict which downstream gap should reduce if that extension is developed;
8. develop/retest only after the prediction is frozen.

If multiple independently identified downstream problems converge on the same missing Clock capability, this supports the Upstream Development Bottleneck model.

# 11. Broader Implication

If supported, topology identifies missing functions, legitimate owners, underdevelopment, dependents and development leverage to test development order. This remains a prospective, falsifiable finding; it does not establish empirical efficiency or an authoritative planner.
