# Mirrored Reality Trees — Engineering and System Failure Transfer Test 001

**Project:** The Concord
**Domain:** Research / Infrastructure Interface
**Method source:** Reality Trees / Mirrored Reality Trees / ESCP / Blaineyan Reasoning
**Date:** 2 October 2026
**Status:** ACTIVE DEVELOPMENT / CROSS-DOMAIN TRANSFER TEST / PROVISIONAL / NON-CANONICAL

## 1. Purpose

This test asks whether the Mirrored Reality Tree architecture transfers into non-person-centred engineering and system-failure investigation without fundamental redesign.

The policing implementation asked:

> **Is this the right suspect?**

The medical transfer asked:

> **Is this the right diagnosis?**

The engineering transfer asks:

> **Is this actually the component, mechanism or system condition causing the observed failure?**

The higher-order question remains:

> **Are these even the correct hypotheses to be testing?**

## 2. Transfer mapping

| General method | Engineering/system-failure implementation |
|---|---|
| event / observation | failure, anomaly, degraded performance |
| candidate hypothesis | proposed failure mechanism / causal explanation |
| supporting tree | evidence supporting proposed cause |
| opposing tree | evidence inconsistent with proposed cause |
| alternative suspect/diagnosis | alternative component, mechanism or system explanation |
| multiple actors/conditions | multiple interacting failures |
| evidence provenance | sensor/test/log/inspection provenance |
| hypothesis-space review | fault-space / system-boundary review |
| changing reality | intermittent/developing failure state |
| prosecution/action threshold | intervention/repair/escalation threshold, separately governed |

No person-centred concept is required.

## 3. Mirrored failure trees

For each material failure hypothesis:

### Supporting tree

Root:

**Failure Mechanism H Materially Explains Observed System Behaviour**

Possible branches:
- sensor readings;
- logs;
- physical inspection;
- timing;
- known component behaviour;
- reproduced failure;
- environmental conditions;
- load conditions;
- causal sequence;
- test results.

### Opposing tree

Root:

**Failure Mechanism H Does Not Adequately Explain Observed System Behaviour**

Possible branches:
- incompatible observations;
- normal component tests;
- timing contradictions;
- unaffected dependent systems;
- alternative mechanism evidence;
- expected symptoms absent where informative;
- reproduction failure;
- system behaviour impossible under proposed mechanism.

**Supporting Failure Tree Alone != Complete Failure Analysis**

## 4. Scenario A — Obvious component blamed, independent contradiction

An alarm implicates A, but A remains functional; the alarm derives from an upstream sensor fault and another subsystem changed immediately before failure. Independent contradiction requires reassessment, not proof of the first suspicion.

**First Detected Anomaly != Root Cause**

### Result
PASS.

## 5. Scenario B — Many alarms, one underlying source

Twenty alerts appear to implicate multiple subsystems; nineteen share a single faulty sensor/feed. Record shared ancestry rather than twenty independent confirmations.

**Alert Count != Independent Evidence Count**

### Result
PASS.

## 6. Scenario C — Replaced component does not solve problem

Replacing suspected B does not resolve the failure. Preserve original reasoning, treat failed remediation as new evidence against B as sole cause, and reopen alternatives rather than repeat the replacement.

**Repair Attempt Fails -> Hypothesis Reassessment**

### Result
PASS.

## 7. Scenario D — Strong evidence for narrow proposition

Thermal imaging establishes overheating of C, but an upstream control state causes it. Distinguish failure manifestation, symptom or downstream victim from originating cause.

**Strong Evidence C Is Overheating != Strong Evidence C Is Root Cause**

### Result
PASS.

## 8. Scenario E — Multiple interacting causes

Failure requires degraded D, an environmental temperature condition and load pattern E together; individually insufficient factors may remain causally relevant. Test the compound hypothesis rather than a forced single cause.

**Cause A Insufficient Alone + Cause B Insufficient Alone != A/B Irrelevant**

### Result
PASS — HIGH VALUE.

## 9. Scenario F — Wrong system boundary

An internal-component search fails. Expand the system boundary to external power, network, supply, environment, operator interface, shared infrastructure and timing dependencies; the scenario identifies unstable external supply.

**Correct Internal Analysis Of Incomplete System Boundary != Complete Failure Analysis**

### Result
PASS — HIGH VALUE.

## 10. Scenario G — Intermittent failure

A normal post-shutdown test does not exclude an intermittent fault under the operating state. Preserve conditional hypotheses and contextual wrappers around evidence.

**Normal Under Test Context != Normal Under Failure Context**

### Result
PASS.

## 11. Scenario H — System changes during investigation

A developing fault produces different observations at T1 and T2. Preserve temporal provenance: changed evidence may reflect a changed system state, not an earlier error.

### Result
PASS.

## 12. Scenario I — Software update blamed because of timing

Failure follows a software update, but rollback does not resolve it; independent telemetry shows earlier hardware degradation. The update increases load and exposes the latent defect. Distinguish trigger/exposure from originating cause.

**Temporal Association != Unique Causation**

### Result
PASS.

## 13. Scenario J — Expert consensus

Experts converge prematurely but independent measurements contradict them. Expert knowledge informs hypothesis generation and interpretation without replacing evidence.

**Expert Consensus != Independent Evidence**

### Result
PASS.

## 14. Scenario K — Automated anomaly detector

An automated model assigns high probability to K. Preserve output/provenance, underlying observations where possible, known limitations and competing hypotheses.

**Model Confidence != Physical Fact**

**Anomaly Classification != Root Cause**

### Result
PASS.

## 15. Scenario L — No component failure

Component-centred hypotheses fit poorly because the system follows a specification containing a false environmental assumption. Reframe from which component failed to whether any component failed: the source may be architectural/design-level.

**Wrong Component -> Wrong Failure Mechanism -> Wrong System Boundary -> Wrong Root Question**

### Result
PASS — HIGH VALUE.

## 16. Scenario M — No technical fault

A service's technical system functions as specified, but two valid requirements conflict; one required outcome violates the expectation created by the other. An undesired outcome may expose a requirements/governance/design contradiction rather than a technical fault.

### Result
PASS — HIGH VALUE.

## 17. Cross-domain findings

### Finding 1 — Person-centred concepts are unnecessary

The method operates on propositions, evidence, dependencies and hypothesis spaces.

It does not require suspects, moral agency, guilt or clinical diagnosis.

This strongly supports substrate/domain portability.

### Finding 2 — Root cause and observed failure location must remain separate

**Failure Location != Root Cause**

A component can be where a failure manifests without being its originating cause.

### Finding 3 — Causal roles can differ

An element may be:
- root cause;
- contributing cause;
- trigger;
- enabling condition;
- propagation path;
- symptom;
- detector;
- unrelated coincidence.

Therefore:

**Causal Relevance != Single Causal Role**

### Finding 4 — Evaluation-space completeness includes system boundaries

ESCP must ask not only whether alternative hypotheses are missing but whether the represented system boundary itself excludes the cause.

### Finding 5 — Hypotheses may be conjunctive

Some failures require combinations of conditions.

**A False Alone + B False Alone** does not test **A AND B**.

The hypothesis architecture must permit compound propositions.

### Finding 6 — Temporal context is structural

Evidence requires time/state context.

**Observation At T1 != Universal Observation Across States**

### Finding 7 — Failed interventions are evidence

Repair/replacement/rollback outcomes feed back into the trees.

An intervention can function as a bounded hypothesis test where ethically, legally and operationally appropriate.

## 18. General method now visible

Across policing, medicine and engineering, the same architecture remains:

**Observed State / Question**  
-> **Represent Candidate Hypothesis Space**  
-> **Construct Supporting And Opposing Reality Trees For Material Hypotheses**  
-> **Map Evidence, Provenance, Dependencies, Contradictions, Context And Time**  
-> **Compare Explanatory Fit Without Collapsing To Raw Count**  
-> **Reassess Weak Hypotheses**  
-> **Test Whether Hypothesis Space Is Complete**  
-> **Test Whether Evaluation/System Boundary Is Complete**  
-> **Reformulate Root Question Where Required**  
-> **Repeat As New Evidence Arrives**

## 19. Candidate portable additions

MRT-G01 Hypothesis != Conclusion.  
MRT-G02 Supporting Tree Alone != Complete Evaluation.  
MRT-G03 Evidence Count != Evidential Strength.  
MRT-G04 Dependent Evidence != Independent Corroboration.  
MRT-G05 Strong Evidence For Proposition X != Strong Evidence For Broader Proposition Y.  
MRT-G06 Evidence Supports A != Evidence Excludes B.  
MRT-G07 A True != B False.  
MRT-G08 Competing Hypotheses May Coexist.  
MRT-G09 Compound Causes Must Be Representable.  
MRT-G10 Consensus != Independent Evidence.  
MRT-G11 Model Confidence != Underlying Fact.  
MRT-G12 Changed Evidence May Reflect Changed Reality.  
MRT-G13 Observation Requires Context And Time.  
MRT-G14 Failure Location != Root Cause.  
MRT-G15 Causal Relevance != Single Causal Role.  
MRT-G16 Correct Evaluation Of Incomplete System Boundary != Complete Evaluation.  
MRT-G17 Correct Answer To Wrong Root Question != Successful Reasoning.  
MRT-G18 A Hypothesis Must Be Capable Of Being Abandoned.  
MRT-G19 Contradiction Should Trigger Hypothesis-Space Review Where Appropriate.  
MRT-G20 Failed Intervention May Supply New Evidence About A Hypothesis.

## 20. PMEDG assessment

The method has now passed:
1. policing/internal investigative stress testing;
2. medical diagnostic cross-domain transfer;
3. non-person-centred engineering/system-failure transfer.

The engineering test required no fundamental redesign.

It did expose portable refinements:
- explicit system-boundary testing;
- compound hypotheses;
- causal-role classification;
- temporal/state context;
- intervention outcomes as evidence.

Recommended status:

**STRONG PMEDG CANDIDATE — THREE-DOMAIN TRANSFER DEMONSTRATED — READY FOR SOURCE-RESOLUTION AND EXTRACTION PLANNING, BUT NOT YET GRADUATED**

Before extraction, existing Reality Tree, Blaineyan Reasoning and ESCP material should be source-resolved so the portable module distinguishes inherited architecture from genuinely new mirrored/recursive extensions.

## 21. Overall result

**PASS**

The method is no longer supported only by person-centred use cases.

It successfully transfers to a technical system where the evaluation target may be:
- a component;
- a mechanism;
- an interaction;
- an external dependency;
- a system boundary;
- a specification;
- or the original question itself.

The strongest result is:

> **A robust reasoning method must be capable of discovering not only that its preferred answer is wrong, but that its hypothesis space, system boundary, or root question is wrong.**
