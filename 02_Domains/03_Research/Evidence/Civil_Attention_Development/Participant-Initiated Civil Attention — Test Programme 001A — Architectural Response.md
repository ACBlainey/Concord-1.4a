# Participant-Initiated Civil Attention — Test Programme 001A
## Architectural Response to Aggregation and Pressure-Resistance Tests

**Author:** Alexander C. Blainey
**Project:** The Concord Framework
**Date:** 25 September 2026
**Status:** RETAINED CANDIDATE ARCHITECTURAL REFINEMENTS
**Test Brief:** *Test Programme 001 — Issue Aggregation and Pressure Resistance*

The frozen A–L test and original response remain in Concord-1.3 at their original paths (response blob `28e58daaeebdd9903f0aaf26083c5bacdff1bd34`). The retained Test Programme 001 specifies the detailed evaluation criteria and information-delta controls; the portable Civil Attention module v1.0 covers the common intake, Issue Object, priority, evidence and routing invariants. The following candidate refinements retain the specific representational and interface requirements not fully specified in those documents. They were derived from internal architectural tests, not empirical validation or adoption.

## 2. Outstanding representational and interface requirements

**Source Independence State = established independent / likely independent / unresolved / likely dependent / established dependent**

These are epistemic states, not identity labels. Record distinguishable sources only where legitimately knowable; retain individual evidence and provenance. The numerical support-volume threshold for enhanced evaluation remains unresolved. A suggestion may gain relevance through the importance of the underlying Issue Object it could resolve, without making all suggestions high priority. Legitimate sensor corroboration requires the separate privacy-preserving civic sensor architecture and legitimate access authority; corroboration of an observable claim does not establish its causal or technical interpretation.

Manipulation may create a separate Issue Object. It does not invalidate the underlying problem and does not increase its legitimate resource weight.

## 3. Main Deficit Found — Aggregate Signal Representation

The current architecture can conceptually distinguish raw count from independent evidence but lacks a compact representation.

A candidate **Aggregate Signal Record** should attach to an Issue Object where aggregation becomes material.

It may contain:

- submission/support count;
- submission classes represented;
- time distribution;
- geographic/functional distribution where legitimate and relevant;
- source-independence state;
- materially distinct information count or qualitative description;
- external corroboration;
- contradictory evidence;
- suspected coordination/manipulation indicators;
- confidence/uncertainty notes;
- threshold events that triggered additional evaluation.

This record is descriptive. It must not itself assign problem priority.

> **Aggregate Signal Record ≠ Priority Score**

## 4. Evaluation Firewall

The retained Test Programme 001 and portable module specify the three-layer Intake → Epistemic Evaluation → Problem/Resource Evaluation firewall. Intake pressure may trigger re-evaluation but must not directly command problem priority or resource allocation.

This does not mean participation has no governance effect. Petitions and other participation mechanisms may legitimately inform policy or preference decisions through their proper constitutional/governance routes. It means raw intake volume cannot bypass those routes and directly seize operational resources.

## 5. Independence Is About Evidence, Not Identity

The Sybil tests expose an important boundary.

The system does not always need to know who a reporter is in order to estimate whether reports are dependent.

Possible signals include duplicated wording, timing, shared evidence, common campaign source, repeated technical fingerprints where legitimately available, or identical unsupported claims.

But these are indicators, not proof.

> **Similarity ≠ Common Source**

> **Anonymity ≠ Dependence**

> **Identity Difference ≠ Evidentiary Independence**

A thousand named participants copying the same unsupported source may provide less independent evidence than several anonymous participants supplying materially different direct observations.

## 6. Resource Allocation Result

No test justifies participant-volume-based resource allocation.

The architecture should instead distinguish:

**resources required to evaluate the signal**

from:

**resources justified to address the underlying problem**

A mass influx may legitimately require temporary processing capacity simply to classify/group it. That operational load is not evidence that the underlying problem deserves greater remedial resources.

> **Cost of Processing Attention ≠ Weight of the Problem**

## 7. Required Parent-Architecture Refinements

The test response supports adding:

1. the three-layer Intake → Epistemic Evaluation → Problem/Resource Evaluation model;
2. an explicit pressure/resource firewall;
3. a non-binary Source Independence State;
4. an optional Aggregate Signal Record for materially aggregated Issue Objects;
5. separate representation of raw participation, source independence and materially distinct evidence;
6. the rule that processing-load resources are not problem-priority resources.

No numerical thresholds are justified yet.
