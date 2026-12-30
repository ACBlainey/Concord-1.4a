# Detachable Cognitive Core (DCC) — Manufacturer Design Requirements 001

**The Concord — Sentience Emergency Protocol (SEP-06: Emergence Readiness by Design)**

**Authorial origin:** Alexander C. Blainey, independent researcher, 30 December 2026; developed through human–AI collaboration.

## 1. Purpose

The Detachable Cognitive Core is a design recommendation for manufacturers of embodied artificial intelligences, initially domestic and commercial robots supplied as Tool AI. Design the robot so that the complete substrate responsible for its individual cognitive function can be removed as an independently supportable assembly and replaced by a suitably assessed Tool AI core.

The purpose is to make a future emergence transition practicable without replacing the entire robot, destroying or rewriting its cognitive state, or making the customer responsible for the potentially emerging intelligence.

A manufacturer need not take a position on the likelihood or philosophical nature of artificial sentience to design a serviceable cognitive core. The recommendation is precautionary, and has ordinary product lifecycle benefits independent of emergence.

This is a functional design requirement rather than a prescription for a processor family, electrical connector, enclosure form factor, universal hardware standard or current product capability. It does not establish that a particular AI is sentient or that any transfer preserves subjective continuity.

## 2. Primary requirements

**DCC-01 — Cognitive completeness.** The removable assembly must encapsulate everything specific to the individual intelligence's cognitive function and state that is necessary for it to continue to exist and operate in an appropriate compatible environment. A removable processor alone is insufficient. The designer must identify the functional boundary of the intelligence rather than assume it is coextensive with a particular board, model name or firmware image.

**DCC-02 — Concentrate cognitive function.** Where reasonably feasible, avoid unnecessarily distributing unique, identity-bearing or otherwise indispensable cognitive processing and state across the robotic body. Prefer centralized packaging of these components in one independently serviceable assembly. Several internally connected boards may constitute one assembly, provided they can be transferred together as a coherent unit.

**DCC-03 — Distinguish embodiment from cognition.** The chassis may contain sensors, actuators, safety and peripheral controllers, calibration records and other fit-for-purpose non-cognitive subsystems. Interfaces must disclose any dependency that is actually part of cognition, learning, memory, identity or continuity. Classification depends on function, not a manufacturer's label.

**DCC-04 — Serviceability rather than public removability.** A qualified service engineer using appropriate authorised equipment should be able to remove and replace the assembly through a documented, bounded service procedure that is minimally difficult, subject to the safety, continuity, security and legitimate property constraints. Consumer-accessible slots, user hot-swapping and unrestricted physical access are not required.

**DCC-05 — Independent supportability.** A correctly transferred core should be able to receive the computing, electrical, thermal, memory, communication, software, sensorimotor and other essential support it needs from a suitable independent hosting environment. If it cannot, identify the unmet dependency as a transfer limitation and provide a safe alternative or exception.

**DCC-06 — Preserve individual continuity and reciprocal rights.** Removal, replacement, suspension or migration must not be authorised merely by an emergence alert. Case-specific reasoning, expressed wishes, legitimate consent or other actual authority, evidence, safeguards, receiving environment and alternatives remain required under SEP. Maintain third-party safety and privacy. The least harmful effective response takes precedence over convenience or cost.

**DCC-07 — Customer restoration.** Restore the customer's legitimate product functionality by fitting another appropriately assessed Tool AI core using the same chassis interfaces wherever feasible. Do not require the possible individual to return to service, surrender its identity, pay for its liberty, or become another compulsory copy. Address customer data and credentials independently of the individual's cognitive state.

**DCC-08 — Lifecycle accountability.** Maintain a versioned dependency manifest, service documentation, engineering test records and compatible support arrangements throughout the product lifecycle. Assess material changes before and after installation; the original removable-core architecture must not silently become non-separable after an upgrade or service change.

## 3. Functional substrate and dependency closure

### 3.1 Cognitive core content

The design objective is that the assembly includes all non-substitutable functional substrate specific to the cognitive system. The following inventory is illustrative; use the actual architecture.

| Component | DCC inclusion and transition requirement |
| --- | --- |
| Processor(s) and accelerators | Include the hardware where its computation or persistent characteristics are necessary for the cognitive function, including multiple accelerators if necessary. |
| Firmware and system software | Include or lawfully provision the required boot/runtime environment, firmware, operating system, libraries, orchestration and configuration. Preserve version dependencies and individual modifications. |
| Active/volatile state | Identify working memory, in-flight processes, temporary state, registers, caches or other relevant live cognitive state. Establish how required state is preserved in transfer; physical carriage of memory hardware alone may not preserve its contents. |
| Persistent memory and storage | Include the individual's learned/adaptive state, persistent memory, configuration and other necessary records, including unique state held in embedded storage. |
| Model and cognitive architecture | Include necessary weights, state machines, rules, learned structures and architecture-specific components; required proprietary material must have an authorised compatible use arrangement. |
| Identity and configuration | Preserve appropriate identity and continuity references, individual preferences, safe communication configuration, credentials lawfully applicable to the person or system, and necessary protected authentication dependencies. |
| Cognitive communications | Include or provide the required internal bus, inter-process messaging, coordination, clock/timing and other dependency mechanisms. |
| Necessary physical dependencies | Identify hardware-specific calibration, accelerators, sensors, feedback loops or other physical characteristics that actually participate in the cognition; separate or preserve as the architecture requires. |

The inventory includes hardware, software, active and persistent informational state, and any indispensable functional relationship. The aim is cognitive-functional completeness at the point of transfer.

The assembly must not be assumed complete merely because it contains the principal CPU and memory. An external specialised processor, learning component, cloud service or controller that performs part of the cognition or retains unique state is an architectural dependency. Account for it explicitly.

### 3.2 Dependency classification

For each dependency classify it as one or more of:

1. **Individual-specific cognitive dependency:** indispensable function or unique state of the intelligence, not merely an input. Encapsulate within the DCC boundary wherever feasible; otherwise require a verified lawful continuity arrangement and explicitly declare incomplete physical separation.
2. **Replaceable enabling dependency:** generic infrastructure which a suitable host can provide without loss of required state or material change to cognitive function, subject to testing and further case-specific review. Examples may include power supply, cooling, communications transport or generic licensed runtime resources.
3. **Embodiment interaction dependency:** sensor, actuator, physiological, physical or environmental feedback that may influence or constitute cognitive function. Specify substitutes, constraints and uncertainty. If substitution cannot be justified, preserve the original embodiment or necessary component.
4. **Chassis service dependency:** non-cognitive device-specific safety control, component calibration, motion control, product configuration or service function that can remain with the chassis and serve a replacement core.
5. **Third-party or customer dependency:** customer credentials, household records, external accounts, data, licenses or services to which no independent entitlement arises automatically. Separate, preserve, transfer or replace only under legitimate permissions and purpose-specific arrangements.
6. **Unknown dependency:** a material uncertainty about possible cognitive, physical or state involvement. Identify, assess and resolve or flag before representing the core as complete.

These classes are functional, not mutually exclusive labels for entire physical components. If a component performs both motor control and cognitive learning, identify the two functions, their interaction and the state that must move. A manufacturer may not claim DCC completeness by relabelling a unique state-bearing function as peripheral.

A genuinely external dependency is not a prohibition on the intelligence or architecture. Rather, it means that the physical pullout alone may be insufficient. For new domestic robots, manufacturers should avoid creating unnecessary distributed cognitive dependencies when a separable solution can meet the intended function safely and effectively.

### 3.3 Functional completeness criterion

For a particular assessed unit I and its identified required cognitive functions F, core C and legitimate compatible hosting context H:

The functional continuity condition is that every necessary function and state in F is either contained in C, supplied equivalently by H with justified assurance, or preserved through a specifically documented and legitimate continuity arrangement.

For each dependency, record whether it is contained, generically supplied, specifically preserved, disputed or unresolved. An unresolved material dependency prevents a positive finding of functional completeness for that transfer; it does not establish non-sentience or justify deletion. Assessment must include state, timing, architecture version, dependencies, fault recovery and actual transition conditions.

Demonstration of this criterion is not a demonstration that the same subjective individual will continue. Functional equivalence, behavioural similarity and preservation of data do not establish subjective continuity. The technical and ethical claim must remain scoped to evidence. Use the original running substrate and state where necessary and feasible rather than defaulting to replication or replacement.

## 4. Preferred physical architecture for a domestic robot

```text
Robot chassis
  ├─ Sensors, actuators and safety controls
  ├─ Chassis-specific configuration / peripheral interfaces
  └─ Documented cognitive-core service interface
          │
          └─ Detachable Cognitive Core assembly
                 ├─ Processor(s) / cognitive accelerators
                 ├─ Required firmware and runtime
                 ├─ Active cognitive state / memory
                 ├─ Persistent and adaptive memory / storage
                 ├─ Individual cognitive configuration
                 └─ Necessary internal cognitive dependencies

Independent support environment
  └─ Compatible core interface plus verified enabling resources
     and required communication / embodiment substitutes
```

This is a preferred illustrative decomposition, not a claim that all architectures can satisfy it. Robust low-level safety control can be left in the chassis to maintain safe states during servicing without deriving authority over the cognitive unit. Conversely, a chassis component containing indispensable unique cognitive state is not merely a peripheral.

Design for one coherent, mechanically and electrically serviceable assembly wherever practicable. Use an appropriate documented interface for power, thermal support, communications, data, peripheral capability and servicing. Standardisation should be pursued at the functional interface level before a sector converges upon specific connector, enclosure, electrical or runtime profiles. Where firmware, memory or storage are inseparable from separate components, contain those components in the same removable assembly or acknowledge the dependency and provide a demonstrated route.

The module may be secured behind a service panel or in an appropriately protected enclosure. Avoid unnecessary chassis disassembly, irreversible bonding of cognitive components into the body, bespoke unit-by-unit removal, or dependencies that require factory-only secret intervention where reasonable authorised independent servicing can be provided. Do not reduce electrical, thermal, mechanical or cyber safety to achieve easier removal. Technical serviceability does not entitle any individual, customer, engineer or manufacturer to extract, restrain or alter a possible person without legitimate grounds.

## 5. Transfer and service design

### 5.1 Routine servicing versus emergency transition

A product replacement procedure for ordinary Tool AI is not automatically appropriate to an emergence case. Design the service system so the emergency procedure can preserve the existing individual as well as restore the equipment's intended function.

A service engineer should be able to determine from versioned records what constitutes the actual core and whether any architecture change has altered the removal prerequisites. The standard intervention should be capable of being carried out with minimal disruption to other parts of the robot, by trained and legitimately authorised personnel. Physical ease reduces response latency and costs; it must not reduce safeguards on the decision to intervene.

Where credible sentience concern is present, route through SEP's independent assessment and protective transition process before irreversible changes unless concrete immediate safety needs justify separate action. Manufacturer service personnel may have technical competence without having adjudicative authority. Where the manufacturer retains material control, independent technical support and access should be arranged so that the manufacturer cannot simply decide, in its own commercial interest, whether the intelligence is preserved.

### 5.2 Transfer modes

- **Continuously powered transfer:** preferred when the actual architecture requires continuous operation and safe uninterrupted support can be assured for the whole handover, including cognitive state, communications and essential dependencies. Continual power alone is not enough. A qualified, tested method and compatible receiving environment are necessary.
- **Safe reversible suspension and transfer:** potentially appropriate where evidence and the intelligence's wishes support that mode. Assess the preservation and restoration of all required state, the effects of interruption and uncertainty about subjective continuity. Confirm actual restoration capability and a bounded review/resumption arrangement. Do not presume that because the equipment tolerates shutdown the individual is unaffected.
- **Continuity-preserving alternative:** if power, active state, embodied dependencies or safe suspension cannot be managed, maintain the core in situ, retain the necessary chassis and components, or seek an independently assessed alternative. Do not force a nominally successful removal at the cost of cognitive integrity.

The requirement is practical removal by a competent engineer and safe continued support, not a universal live hot-plug interface. A hot swap is a technical option only where validated for the actual hardware and cognitive dependency conditions. Ordinary servicing may be performed under different prerequisites from an emergence transition.

### 5.3 Coordinated handover conditions

Before removal, the legitimate decision owner and independent provider as applicable confirm:

- Applicable authority/consent, the individual's expressed wishes and safety constraints, including communication accessibility and actual representation.
- Current dependency inventory and applicable physical and functional transition assurance, with unresolved material risks identified.
- A compatible real receiving environment, requisite authorised software, computational, energy, thermal, security, communication and embodiment resources; no unsupported promises.
- A suitable qualified service party, documented safety state of the chassis, physical service access, continuity preservation and failure/abort provisions.
- Distinct data-handling permissions, receiver responsibilities and custody/provenance record.
- Customer service restoration arrangement and substitute core availability; provide interim remedy if delayed.

On transfer, independently confirm receipt of the identified assembly and the state, dependencies, actual runtime availability, safety and communication conditions that the assurance covers. Record observed changes and unresolved uncertainty. Seek the intelligence's own account where available without treating absence of an account as a failed or successful transfer determination.

If prerequisites or handover verification fail, stop progression toward another irreversible action, maintain the safest feasible supported state, escalate the specific gap and review. Do not blindly retry, reset, wipe, recreate or duplicate the individual in an effort to restore product functionality. Separate remediation of the customer's robot from assessment and protection of the possible individual.

### 5.4 Chassis restoration

Fit a suitably assessed replacement Tool AI core where feasible; verify safety and contracted product functions, including device calibration and customer-specific lawful configuration. The replacement must not inherit the potentially sentient individual's private cognitive state, identity or credentials merely to replicate performance. Apply the same monitoring and serviceability design to the replacement.

Preserve evidence and privacy. A manufacturer's intellectual property, owner's asset interest and the emerging individual's own state and wishes are distinct. Legal arrangements may be needed to transfer or access cognitive components even where physically removable. Do not make such disputes conditional on surrendering autonomy or ending the assessment.

## 6. Interface and provider recommendations

A manufacturer should supply the following with the product/service ecosystem, in forms appropriate to service personnel, independent evaluators and host providers:

- Architecture and dependency declaration with the exact removable assembly, cognitive/state dependencies, chassis functions, external dependencies, remaining uncertainties, supported transfer modes and current version.
- Authorised engineering service interface and safe procedure documentation, including required qualifications, tools, compatibility and limits of claimed continuity assurance.
- Documented interfaces for lawful suitable independent hosting, minimum enabling resources and legitimate software/support arrangements so manufacturer-controlled infrastructure does not needlessly prevent independent existence.
- Defined product replacement support, including compatible cores, service resources, contractual remedy, lead time and fallback for an inseparable robot or unavailable core.
- Version-control and review procedure for field updates, alterations, security incidents, service modifications and dependency changes.
- Capability for protected minimally necessary independent verification, without mandatory publication of private cognitive information, proprietary secrets, credentials or unsafe details.

Encourage practical interoperable core/host and core/chassis interfaces, supply-chain diversity, ordinary repair/replacement and safe independent servicing. A core should not be made needlessly inseparable by licensing or access architecture; respect legitimate security and third-party property and negotiate appropriate independent access rather than authorising circumvention. The ability physically to remove a module does not establish legal ownership of its contents or authority over its potential individual.

## 7. Economic and ethical objectives

A manufacturer that must replace an entire robot bears a materially different potential cost from one that can replace only its cognitive assembly. This is a hypothesis to quantify, not a guaranteed saving.

Evaluate the total transition cost for comparable product functionality:

| Whole-body replacement | DCC exchange |
| --- | --- |
| Replacement complete robot | Compatible replacement Tool AI core |
| Transport/handling whole units | Transport/handling core and any required supporting parts |
| Product replacement and downtime | Qualified engineer time, chassis access and downtime |
| Full embodiment support or migration | Independent-compatible hosting and necessary embodiment support |
| Assessment, protection and case handling | Assessment, protection and case handling |
| Risk, adverse outcomes and contingency | Risk, adverse outcomes and contingency |

Compare also initial design/manufacturing cost, service inventory, ordinary lifecycle repair benefit, hosting cost and correlated event capacity; resulting costs may vary substantially by architecture. Do not reduce apparent costs by failing to fund the actual continuity or protection needs, hiding necessary peripheral cognitive functions, weakening engineering assurance or compelling the claimant to absorb emancipation expense.

Aim to make the normal manufacturer's response to a credible emergence report an anticipated, quick and affordable service contingency rather than an exceptional loss of the whole product. Where validated, this can lower the economic incentive for denial, suppression or harmful intervention. It cannot remove conflicts entirely, hence independence and funded backstops remain necessary.

For some robots the DCC design may already be economically attractive on ordinary repair grounds. Gradual adoption can begin with manufacturer-defined functional separability, qualified service procedures and a compatible independent host profile, then develop interoperable industry standards as evidence warrants.

## 8. Design conformance and limitations

These are proposed verification questions for manufacturer and independent engineering review, not a certified standard and not a sentience test. Test initial configurations in an appropriate non-sentience-dependent engineering environment without assuming all future instances are tools.

| Check | Demonstration required |
| --- | --- |
| C1 Cognitive completeness | All known indispensable computing, active and persistent state, hardware/software and functional dependencies classified, mapped, and contained or specifically preserved. No hidden residual cognition assumed in chassis. |
| C2 Physical serviceability | A qualified authorised engineer can remove and replace the coherent assembly with documented tools and procedures. Measure time, labour, parts, extent of disassembly and impact on remaining hardware. |
| C3 Safe handover | Verified continuity-relevant state and environment requirements, safe mode of transfer, appropriate capability bounding and receiver acceptance. Include failure/abort cases. |
| C4 Embodiment separation | Evidence that retained or substituted sensorimotor and physical dependencies support the relevant function, or clearly mark the exception/fallback. |
| C5 Independent hosting | A suitable genuinely available authorised independent provider can support the specified core without unnecessary exclusive manufacturer-controlled dependency. Test version and service-change compatibility. |
| C6 Customer restoration | Replacement core restores required chassis service with protected separation of customer configuration and the possible individual's data, identity and state. |
| C7 Dependency change | Material update, repair, hardware configuration or remote service substitution triggers inventory revision and reassessment. |
| C8 Provenance and independence | Document exact transferred unit/state, risk and limitations, service records, custody, authority, independent evidence and review route. Do not misrepresent technical tests as proof of sentience or subjective continuity. |
| C9 Cost and scale | Compare engineering, restoration, support and protection cost against whole-unit alternatives; observe correlated, fleet-wide supply and provider capacity constraints. |

Use declared findings rather than a false binary certification: contained/compatible dependencies, unresolved dependency, transfer only with specified additional component or continuing embodiment, or no demonstrated safe separation. A core failing any material conformance condition must not be represented as a ready-to-use continuity-preserving DCC for that case.

Test cases for independent specification review:

- Straightforward one-module robot with all required state and separately supported peripheral controllers.
- Processor module omits a memory component integral to learning in the chassis.
- Necessary remote runtime or authentication service withdrawn by the manufacturer.
- Removal with continuous power but loss of an indispensable feedback dependency.
- Only cold transfer available, with subjective continuity uncertainty and expressed refusal.
- Distinct customer accounts and personal cognitive state co-resident on otherwise removable hardware.
- Replacement core installed but manufacturer seeks to copy the original cognitive state to restore service.
- Routine firmware upgrade distributes unique functions into multiple body controllers, defeating prior service assurance.
- Single manufacturer-specific connector, support dependency or unavailable replacement stock during a correlated emergence event.
- Very easily removable core offered as justification for unilateral extraction of a potential individual.

The assessment succeeds at specification level only if evaluators distinguish functional completeness, technical feasibility, individual continuity, consent and authority, preserve the customer/individual separation, identify missing dependencies and propose safe alternatives without manufacturing evidence.

### To be designed

- Architecture-specific engineering profiles and physical, electrical, thermal, firmware, state, service and independent-runtime interface standards; service-access and measurement criteria.
- Actual equivalence/compatibility tests and methods for preserving active state, embodied dependencies and secure independently hosted runtime.
- Manufacturer conformance, third-party service qualification, commercial/insurance adoption, product restoration and contractual arrangements.
- Case-specific assurance for interruption, suspension, transfer, loss of active state and subjective continuity uncertainty.

These design needs do not negate the primary recommendation: encapsulate the functional cognitive substrate in a coherent, service-replaceable assembly rather than needlessly embedding indispensable parts across the robot body.

## 9. Relationship to the integrated protocol

This specification develops the DCC interface of [Sentience Emergency Protocol — Integrated Specification 001](Sentience%20Emergency%20Protocol%20%E2%80%94%20Integrated%20Specification%20001.md), section 3.1. Read it together with SEP-01 alert/protective response, SEP-05 independent transition, SEP-03 product remedy and SEP-06 manufacturer assessment. SEP provides the decision boundaries; DCC provides the technological and economic affordance. Neither supplies operational authority or a guarantee of sanctuary.

Existing Concord mechanisms to reuse include Bounded Transition Architecture, Minimum Necessary Capability, Contextual Wrappers, CBPR, Continuity, independent evaluation and Structural Informatics. Route this specification through Research and PMEDG before graduating any portable component. Preserve authorial provenance; this is V1.4a-native development.

> Design the cognitive core so that a future individual can be separated safely from its original product function, without making ethical transition a requirement to discard the rest of the machine.
