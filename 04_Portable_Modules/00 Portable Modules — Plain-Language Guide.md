# Portable Modules — Plain-Language Guide

**Project:** The Concord  
**Purpose:** A non-technical front door to the graduated portable modules  
**Status:** Living guide — expand as additional modules graduate  
**Date:** September 2026

## Why this guide exists

The portable modules are intended to be reusable outside the Concord, but their formal names and specifications can make them look more specialised or technical than the underlying ideas actually are.

This guide answers a simpler question:

> **What does this tool actually help me do?**

It does not replace the formal specifications. The examples below are deliberately simple illustrations. They show the kind of problem a module addresses; they do not prove that the module has been empirically validated in every listed domain.

For rigorous application, use the corresponding portable-module specification.

---

# 1. Reality Trees

## Plain-English name

**Map the realistic possibilities before choosing one.**

## What does it do?

Reality Trees help you lay out several possible explanations, choices, outcomes or pathways without prematurely deciding that one must be correct.

Instead of thinking:

> “It must be A.”

you deliberately ask:

> “Could it be A, B, C or something we have not considered yet? What evidence and assumptions belong to each possibility?”

Branches can then be examined, tested, weakened, strengthened, deferred or rejected as new information appears.

## Simple example

Your car will not start.

One possibility is a flat battery. Another is that there is no fuel. Another is a starter-motor problem.

Rather than immediately buying a new battery because that was your first idea, you make the alternatives explicit and check what evidence would distinguish them.

A failed branch is still useful: discovering that the battery is healthy removes one explanation and improves the remaining search.

## Where could it be applied?

Potential applications include everyday decisions, troubleshooting, diagnosis, research, engineering, planning, strategy, investigation, design, risk analysis, AI reasoning and situations where personal belief and available evidence point in different directions.

## Use it when

Use a Reality Tree when there are several materially different possibilities and choosing one too early could hide a better explanation or pathway.

## What it does not do

A Reality Tree does not prove that a branch is true. Showing a possibility does not make it equally likely to every other possibility, and a confidence weight is not automatically a mathematical probability.

**Formal module:** *Reality Trees — A Portable Method for Weighted Possibility-Space Reasoning*

---

# 2. Functionally Bounded Summits

## Plain-English name

**Solve the problem you actually came to solve without dragging every other dispute into it.**

## What does it do?

Functionally Bounded Summits provide a way for people, organisations or systems that disagree about many things to cooperate on one specific problem.

The basic idea is:

> **Bound the problem. Bound the negotiation. Bound the failure. Expand only when the problem genuinely requires it.**

Participants do not have to become friends, settle every disagreement or agree on a common worldview before solving the limited problem in front of them.

## Simple example

Two neighbours have argued for years about noise, parking and a boundary fence. A tree then falls across both driveways.

A functionally bounded discussion can address:

> “How do we remove this tree?”

without requiring either neighbour to settle the fence dispute, apologise for every previous argument or renegotiate their entire relationship.

If removing the tree genuinely requires access across the disputed boundary, that dependency can be brought into scope deliberately.

## Where could it be applied?

Potential applications include workplace disputes, business negotiations, communities, institutions, technical standards groups, federated systems, multi-agent systems, jurisdictions and other situations where limited cooperation is possible despite wider disagreement.

## Use it when

Use it when a practical problem may be separable from a much larger contested relationship and allowing every surrounding dispute into the negotiation could prevent useful cooperation.

## What it does not do

It does not pretend wider disagreements have disappeared. It also must not artificially exclude something that the bounded problem genuinely depends upon.

**Formal module:** *Functionally Bounded Summits — A Portable Protocol for Bounded Negotiation and Failure Containment*

---

# 3. Blaineyan Reasoning

## Plain-English name

**Explore a difficult problem from more than one angle, including the possibility that you are asking the wrong question.**

## What does it do?

Blaineyan Reasoning is an exploratory reasoning method for complex or poorly defined problems.

Its operating cycle can move through:

**Observe → Compare → Abstract → Ground → Speculate → Branch → Examine → Prune → Reconsider → Re-ground → Refine**

The important feature is that the initial framing of the problem is not treated as untouchable. If exploration reveals that the question, boundary or abstraction level is wrong, the method allows you to move back and reformulate it.

It permits speculation, but keeps speculation separate from evidence.

## Simple example

A shop asks:

> “How do we make the checkout queue move faster?”

A narrow answer might be “hire another cashier.”

Blaineyan Reasoning allows the problem to be reconsidered. Perhaps the real issue is not cashier speed at all. Customers may be waiting because price labels are unclear, payment equipment is unreliable, or everyone arrives during one short period.

The method explores these possibilities, checks them against reality, rejects weak branches and returns promising explanations or designs to appropriate specialist methods for testing.

## Where could it be applied?

Potential applications include research, engineering, system design, strategy, invention, organisational problems, policy analysis, AI reasoning and other complex questions with uncertain boundaries or incomplete possibility spaces.

## Use it when

Use it when a problem is complex, interacting, poorly framed or resistant to obvious solutions—especially when you suspect the apparent question may not be the underlying question.

## What it does not do

It does not replace scientific testing, engineering verification, legal analysis or other specialist methods. Speculating about a possibility is not evidence that it is true.

Reality Trees can be used within Blaineyan Reasoning, but Reality Trees are a separate method and are not required.

**Formal module:** *Blaineyan Reasoning — Portable Module*

---

# 4. Minimum Necessary Capability

## Plain-English name

**Give someone enough power to do the job, but not more power than the job actually needs.**

## What does it do?

Minimum Necessary Capability (MNC) helps determine how much access, authority, permission or practical capability is justified by a legitimate function.

It guards against two opposite mistakes:

- giving too much capability; and
- giving so little capability that the assigned job cannot actually be done.

Its basic chain is:

**Purpose → Function → Need → Minimum Sufficient Capability → Bounded Exercise → Review → Termination or Re-Justification**

So “minimum necessary” does not mean “as little as physically possible.” It means the least capability that is still sufficient for the legitimate function.

## Simple example

A plumber needs to repair a leaking pipe in your house.

The plumber may need access to the house, the affected room and the water shut-off.

That does not mean the plumber needs permanent access to your house, your computer, your bank account or every locked room.

But giving the plumber permission to look at the pipe while refusing access to the shut-off valve might also make the repair impossible.

MNC asks what capability is actually required, what would be excessive, how long it should last and when it should end.

## Where could it be applied?

Potential applications include software permissions, AI-agent tool access, employee roles, contractor access, data permissions, delegated authority, infrastructure administration, physical access, emergency powers and other situations where one actor can materially affect another person, resource or system.

## Use it when

Use MNC when somebody or something needs consequential capability in order to perform a legitimate function and you need to determine appropriate limits.

## What it does not do

MNC does not decide whether the underlying purpose is legitimate. That legitimacy must come from the applicable legal, contractual, organisational, consensual or other legitimate framework.

It also does not mean that logging an action makes an otherwise unjustified action legitimate.

**Formal module:** *Minimum Necessary Capability — A Portable Architecture for Bounding Power, Permission and Access*

---

# 5. Contextual Wrapper Architecture

## Plain-English name

**Make it clear when you enter a place or situation where the rules are different—and exactly what those differences mean.**

## What does it do?

Contextual Wrapper Architecture (CWA) handles bounded situations where rules, permissions, risks, roles or expectations legitimately differ from the surrounding environment.

Its principle is:

> **Standardise the interface; preserve legitimate contextual variation.**

The aim is not to make every environment obey identical rules. It is to make the change of context understandable: where it begins, what changes, what does not change, who has relevant responsibility or authority, how someone exits, what happens in an emergency and when the special context ends.

## Simple example

A boxing match allows actions that would normally be unacceptable between two people outside the ring.

But stepping into the ring does not mean:

> “Anything whatsoever is now permitted.”

There are still boundaries, rules, consent conditions, officials, stopping conditions and emergency procedures.

The boxing ring is therefore a simple example of a bounded context: some conditions change inside it, while other protections remain.

## Where could it be applied?

Potential applications include sports, laboratories, workplaces, medical settings, private or restricted spaces, websites, online communities, games, temporary events, transport systems, institutions, special jurisdictions and mixed physical/digital environments.

## Use it when

Use CWA when entering or creating a bounded context materially changes rules, permissions, restrictions, roles, risks, responsibilities or expectations.

## What it does not do

CWA does not decide what every context's rules should be, and it does not mean entering a context automatically constitutes unlimited consent.

It standardises how contextual difference is represented and managed more strongly than it standardises the substantive outcome.

**Formal module:** *Contextual Wrapper Architecture — A Portable Architecture for Bounded Contexts*

---

# 6. Architectural Unit Resolution

## Plain-English name

**Before saying something is missing from a system, check whether you are looking in the right part of the system.**

## What does it do?

Architectural Unit Resolution (AUR) helps prevent two opposite errors:

1. declaring that a system is missing something merely because one component does not contain it; and
2. assuming that something is adequately handled elsewhere merely because another component is mentioned.

Its simplest principle is:

> **Document ≠ necessarily System**

AUR asks what the component is actually responsible for, what neighbouring components legitimately belong to the relevant system family, whether the missing function belongs elsewhere, and whether the connection to that external function actually works.

## Simple example

You inspect a restaurant kitchen and notice that it contains no cash register.

It would be a mistake to conclude:

> “This restaurant has forgotten how to take payment.”

Payment may correctly be handled at the front counter.

But it would also be a mistake to accept:

> “Payments are handled somewhere else.”

without checking whether a payment system actually exists and connects properly to the restaurant's operation.

AUR distinguishes a legitimate division of responsibilities from a genuine missing function or a broken connection between components.

## Where could it be applied?

Potential applications include software architecture, organisations, businesses, engineering systems, research frameworks, AI systems, institutional design, documentation sets and other systems made from multiple connected parts.

## Use it when

Use AUR when someone argues:

> “This component doesn't contain X, therefore the system is missing X.”

or:

> “Another component handles X, therefore there is no problem.”

AUR tests both claims.

## What it does not do

AUR does not redesign the system or decide what should be built next. It diagnoses where a function belongs, whether it exists and whether the relevant interfaces are adequate.

Finding no mechanism within the bounded search also does not prove that no mechanism exists anywhere.

**Formal module:** *Architectural Unit Resolution — A Portable Method for Resolving Architectural Units Before Gap Classification*

---

# 7. Continuity Protocol

## Plain-English name

**Preserve what matters so it can still work after change, loss or replacement.**

## What does it do?

The Continuity Protocol helps distinguish merely keeping copies from preserving enough knowledge, capability and dependencies to recover a valuable function.

Its core idea is:

> **Preserve what remains valuable; adapt what must change; retain enough knowledge, provenance and enabling capability to recover legitimate function after disruption.**

It asks what actually needs to continue, what may legitimately change, what disruption is being planned for, what dependencies recovery requires, how quickly recovery must happen, how much recent state may be lost, and how recovery will be verified.

## Simple example

A business backs up its customer database every night.

The backup exists, so the data is recorded. But after a fire the business discovers that the backup requires obsolete software, the decryption key was stored in the destroyed building, and nobody has tested a restoration for years.

The business had copies, but it did not have a complete recovery basis.

The Continuity Protocol would have asked whether the backup was accessible, interpretable, actionable and genuinely recoverable—and what other dependencies had to survive with it.

## Where could it be applied?

Potential applications include organisations, software and digital services, engineering systems, research programmes, archives, infrastructure, succession planning, emergency recovery, long-duration projects, institutional knowledge, AI systems and other situations where valuable function must survive change or disruption.

## Use it when

Use the Continuity Protocol when something important must survive staff turnover, technical replacement, failure, disaster, institutional change or another discontinuity—and merely saying “we have a backup” is not enough.

## What it does not do

The protocol does not require the current implementation to survive forever. Preserving a function may legitimately involve replacing the original system.

It also does not create legal authority, establish ethical legitimacy, guarantee recovery under every possible disruption or prove that every dependency has been discovered.

**Formal module:** *Continuity Protocol — Portable Module*

---

# 8. Cross Boundary Externality Recognition

## Plain-English name

**Notice when your actions affect someone outside your boundary—without assuming that gives either side unlimited authority over the other.**

## What does it do?

Cross Boundary Externality Recognition helps represent consequences that pass from one organisation, system, community or other bounded domain into another.

Its simplest principle is:

> **Make the consequence legible; keep responsibility, authority and remedy separate.**

A consequence can be real even when the parties do not share a government, contract, regulator or decision process. But recognising that consequence does not automatically prove who caused it, who is responsible, who has authority to act or what remedy is legitimate.

## Simple example

A farm changes how it uses fertiliser. Later, a downstream reservoir detects elevated nitrate levels.

That is enough to investigate whether a cross-boundary consequence exists.

It is not enough by itself to conclude:

> “The farm caused everything downstream, so the reservoir operator may now control how the farm operates.”

Rainfall, seasonal changes or other tributaries may also contribute. The reservoir operator may have authority to monitor or manage its own water system without having authority over the farm.

The module keeps those questions separate while allowing evidence, voluntary mitigation and legitimate response pathways to develop.

## Where could it be applied?

Potential applications include environmental effects, shared infrastructure, digital networks, supply chains, organisations, communities, federated systems, resource management, cross-jurisdictional problems and other situations where consequences cross boundaries that authority does not automatically cross.

## Use it when

Use it when one bounded actor, system or condition may materially affect another domain and the affected parties do not share a simple or uncontested authority structure.

It is particularly useful when causation is uncertain, responsibility may be distributed, parties disagree about standing or authority, or some useful response is possible without resolving the entire relationship.

## What it does not do

The module does not turn an allegation into proof, a consequence into automatic responsibility, responsibility into jurisdiction, or jurisdiction into unlimited authority.

It does not calculate legal or financial liability, determine universal standing, impose compensation or manufacture a shared government.

**Formal module:** *Cross Boundary Externality Recognition — Portable Module*

---

# 9. Exit Interview Protocol

## Plain-English name

**Learn from people who leave without making leaving harder.**

## What does it do?

The Exit Interview Protocol helps a system learn from voluntary departure while protecting the departing person's freedom to leave.

Its simplest principle is:

> **Respect the exit; preserve the evidence; learn from patterns; route findings without turning learning into retention pressure.**

It keeps several questions separate: what the departing person says, what evidence supports, whether similar cases form a pattern, what privacy permissions apply, and whether some separate legitimate process should review or act on the information.

## Simple example

A volunteer leaves a community project and says that one organiser repeatedly dismissed inexperienced contributors.

The project can record that account, check any evidence the volunteer chooses to provide, and compare it with other legitimately retained feedback.

But it should not say:

> “Someone left and complained, therefore the organiser is guilty.”

Nor should it say:

> “Only one person complained, therefore it does not matter.”

A serious single report may justify review, while a claimed pattern requires appropriate evidence and comparable cases. The volunteer must also remain free to leave without answering questions or agreeing to future contact.

## Where could it be applied?

Potential applications include voluntary organisations, teams, open-source projects, research collaborations, membership systems, online communities, federations, service programmes, institutional participation and other settings where learning from departure could improve a system.

Specialised legal, employment, healthcare, safeguarding, education or regulated contexts still require their own domain-specific procedures.

## Use it when

Use the Exit Interview Protocol when people can voluntarily leave or withdraw and their experience may contain useful information that would otherwise disappear.

It is particularly useful when you need to distinguish individual testimony from verified facts, isolated cases from recurring patterns, legitimate learning from retention pressure, and useful feedback from authority to impose a remedy.

## What it does not do

The protocol does not make an interview a condition of leaving, turn feedback into proof, create authority to punish or change the system, guarantee anonymity, or replace grievance, safeguarding, whistleblowing, legal or other specialised processes.

Declining to give feedback also does not mean that no problem existed.

**Formal module:** *Exit Interview Protocol — Portable Module*

---

# 10. Fractal Permission Architecture

## Plain-English name

**Work out who may do what, where, why and for how long—without confusing ability with permission.**

## What does it do?

Fractal Permission Architecture (FPA) helps represent permission when access is more complicated than a simple yes/no.

Its basic question is:

> **Who may do what, where, why, when, under which conditions, by which legitimate basis, and until when?**

A person may be allowed into a place without being allowed to use everything inside it. A software account may technically be able to open a file without the user being permitted to read it. A temporary role may justify access for one task without creating permanent authority.

FPA makes those differences explicit while trying not to turn ordinary life into permission bureaucracy.

## Simple example

A repair engineer is allowed into an office to fix the air-conditioning.

That may permit the engineer to enter the office, inspect the air-conditioning unit and use the controls necessary for the repair.

It does not automatically permit the engineer to read documents on desks, photograph people's work, open unrelated locked cupboards or return next week after the repair is finished.

Even if a door or computer account technically allows one of those actions, technical capability is not the same thing as permission.

## Where could it be applied?

Potential applications include physical spaces, software permissions, AI-agent access, workplaces, laboratories, research data, shared facilities, contractor access, cloud systems, emergency response, delegated roles, online communities and mixed physical/digital environments.

## Use it when

Use FPA when permission depends on several things at once—such as the participant, action, location or resource, purpose, role, consent, route, current state, time or legitimate basis—and treating access as simply “allowed” or “denied” would lose important information.

It is especially useful when permissions are temporary, nested, delegated, context-dependent or technically possible but normatively restricted.

## What it does not do

FPA does not decide that every rule it represents is legitimate, manufacture authority, turn ownership into unlimited control, or automatically resolve conflicts between law, consent, policy and other competing claims.

It also does not require a formal permission record for every ordinary low-consequence interaction.

**Formal module:** *Fractal Permission Architecture — Portable Module*

---

# 11. KCS Change Propagation

## Plain-English name

**Work out what else needs checking when something important changes.**

## What does it do?

KCS Change Propagation helps a complex system trace the consequences of change through its dependencies without assuming that everything connected to the changed item has automatically failed.

Its basic pattern is:

> **Something changes → identify what materially depends on it → review those dependents → continue only where the effect is material.**

It is particularly useful where software, evidence, data, procedures, infrastructure, models or other systems depend on one another.

## Simple example

A software library used by several services is corrected after a defect is discovered.

KCS Change Propagation does not simply declare every connected service broken.

Instead, it asks which services actually use the affected part of the library. A service that never uses the defective feature may need no further action. A service that does use it requires review. Only if that service's state materially changes does the review continue to systems that depend on its output.

The result is a bounded review chain rather than either ignoring the change or triggering an uncontrolled cascade.

## Where could it be applied?

Potential applications include software dependencies, engineering systems, research evidence, data and model pipelines, standards and procedures, infrastructure, organisational architecture, configuration management, recovery systems and other environments where changes can have downstream consequences.

## Use it when

Use KCS Change Propagation when changing one object may affect others and you need to know:

- what materially depends on the changed object;
- which downstream items actually require review;
- where propagation can safely stop;
- where uncertainty or failure requires further investigation;
- whether an alternative genuinely satisfies the dependency;
- how to preserve history while updating current state.

## What it does not do

It does not automatically invalidate everything downstream, decide organisational priorities, allocate authority, determine legal or ethical legitimacy, prove that the dependency map is complete, or execute whatever remedy a review suggests.

A dependency tells you that something may need reconsideration. It does not make the upstream object the ruler of everything that depends on it.

**Formal module:** *KCS Change Propagation — Portable Module*

---

# 12. Knowledge Control System

## What problem does it solve?

Long-running projects and organisations accumulate more knowledge than any one person, team or AI system can keep continuously in working context.

Simple storage is not enough. Old conclusions may be superseded, failed work may still contain useful lessons, tools may survive after their runtime disappears, summaries may lose provenance, and a search may fail to find something that still exists.

The Knowledge Control System provides a structured way to preserve and retrieve accumulated knowledge without pretending the repository is complete or infallible.

Its core idea is:

> **Record → preserve provenance → classify represented state → retain history → make retrievable → reuse → evaluate/update → preserve the new state without silently erasing the old one.**

## Simple example

An engineering team discovers that an old design rule is no longer suitable for new hardware.

KCS can preserve the original rule, the evidence that once supported it, the later anomaly, the replacement rule and the scope in which each applies.

A future team can retrieve the current guidance without loading the entire historical archive, while still being able to reconstruct why the guidance changed.

## Where could it be applied?

Potential applications include research organisations, engineering programmes, software projects, institutional memory, long-duration projects, AI-agent ecosystems, technical archives and other complex learning systems.

## Use it when

Use KCS when you need to:

- preserve knowledge outside individual working memory;
- retain provenance and correction history;
- distinguish current, uncertain, rejected and superseded knowledge;
- preserve useful negative results;
- retrieve bounded task-relevant packages rather than entire archives;
- preserve dormant tools or capabilities without pretending they are currently executable;
- represent restricted information without confusing restricted access with truth status;
- record unsuccessful searches without treating “not found” as “does not exist.”

## What it does not do

KCS does not decide truth merely because something is stored, assign authority from contribution records, determine legitimate access or retention policy, make preserved tools executable, perform continuity recovery, or execute downstream dependency propagation.

Its key boundaries include:

> **Knowledge State ≠ Authority**

> **Preserved Knowledge ≠ Recoverable Function**

> **Not Retrieved ≠ Does Not Exist**

**Formal module:** *Knowledge Control System — Portable Module*

---

# 13. State Triggered Review Architecture

## What problem does it solve?

Some things should be reviewed because enough time has passed. Others should be reviewed because something meaningful has changed.

State Triggered Review Architecture (STRA) provides a structured way to represent when review, reconsideration, reactivation or action candidacy becomes due using conditions such as state, capability, dependencies, events, risk, recurrence, evidence, participant-declared conditions and time.

Its central boundary is:

> **Triggering Review ≠ Authority Over Outcome**

A trigger can say that something now needs attention without deciding what the substantive answer must be.

## Simple example

A research project is paused until a new instrument is both available and validated.

STRA can watch those two conditions. If the instrument becomes available but validation is still uncertain, the trigger remains partial rather than reopening the project prematurely.

When both conditions are satisfied, STRA can route a review candidate to the legitimate research owner. It does not itself decide whether the project should resume.

## Where could it be applied?

Potential applications include research programmes, engineering and maintenance systems, software lifecycle management, safety review, long-duration projects, archives, organisational processes, agent systems and other environments where meaningful review depends on changing conditions rather than calendar time alone.

## Use it when

Use STRA when you need to:

- reopen work when a prerequisite reaches a required state;
- review earlier than a calendar deadline when risk or evidence changes materially;
- preserve UNKNOWN or DISPUTED conditions instead of forcing a binary result;
- combine temporal and non-temporal conditions;
- reactivate dormant work when relevant capabilities or evidence appear;
- route satisfied conditions without granting the trigger mechanism substantive authority;
- prevent stale, impossible or superseded triggers from remaining active indefinitely;
- contain trigger cascades and preserve provenance.

## What it does not do

STRA does not decide substantive domain outcomes, own the full dependency graph, determine scientific or engineering materiality, manufacture legitimate authority, resolve every event-order dispute, own memory/archive systems, or turn participant-declared notifications into broader consent.

Its key boundaries include:

> **Condition Satisfied ≠ Action Authorised**

> **Missing Evidence ≠ Condition False**

> **Timestamp Order ≠ Universal Material Precedence**

**Formal module:** *State Triggered Review Architecture — Portable Module*

---

# 14. State and Maturity Mapping

## Plain-English name

**Describe what a system can actually do now, how developed it is, and whether that is good enough for the situation.**

## What does it do?

State and Maturity Mapping (SMM) helps a complex system represent the developmental condition of its required functions without collapsing several different questions into one score.

It separates questions such as:

- Does the function exist or is it supplied somewhere?
- How mature or assured is it?
- Is that level sufficient for this particular context?
- Is it blocked by something upstream?
- Is it supplied by another component or organisation?
- Is the evidence current, uncertain or disputed?
- Is somebody already working on the problem?
- Does the result identify a possible need for review or development without deciding what must happen?

Its core principle is:

> **Presence ≠ Maturity ≠ Context-Relative Sufficiency**

## Simple example

A spacecraft ground system can detect and diagnose a communications fault, but recovery requires an external service that is currently unavailable.

It would be misleading to say the recovery function simply “does not exist.” It may be present and technically mature while operationally blocked by a dependency.

It would also be misleading to give the entire communications function one simple readiness label if detection, diagnosis and recovery are in different states.

SMM preserves those distinctions so the system's represented state remains useful.

## Where could it be applied?

Potential applications include engineering programmes, research organisations, software and platform architectures, safety and assurance systems, institutional capability maps, long-duration projects, distributed organisations, AI-agent ecosystems and infrastructure portfolios.

## Use it when

Use SMM when you need to understand the current condition of a complex system and a simple present/absent, ready/not-ready or percentage-complete label would hide important differences.

It is particularly useful when capability may be distributed, context changes what counts as sufficient, evidence can become stale, dependencies can block otherwise mature functions, or an unresolved gap may already have legitimate work underway.

## What it does not do

SMM is a self-model, not the system itself.

It does not prove that its inventory is complete, decide universal maturity criteria, allocate resources, choose final priorities, assign convenient owners, execute remediation or turn a development candidate into authority to act.

A search that finds no supplier within its declared boundary also does not prove that no supplier exists anywhere.

Its key boundaries include:

> **Represented State ≠ Complete System Reality**

> **State Description ≠ Permission**

> **Development Need ≠ Authority**

**Formal module:** *State and Maturity Mapping — Portable Module v1.0*

---


# Bounded Transition Architecture (BTA)

## Plain-English name

**Keeping a consequential change coherent when different parts of the change happen at different times**

## What does it do?

BTA helps represent one consequential transition that crosses several independently owned systems without pretending that all of those systems change together.

It is useful when something can be complete in one respect, pending in another, failed in a third, and still be part of the same overall transition.

Its core principle is:

> **Transition Coherence != Synchronous Completion**

and its central boundary is:

> **Integration Must Not Become Sovereignty**

BTA connects state references. It does not take ownership of the systems that supply them.

## Simple example

An organisation replaces an old software service with a new one. The new service is running and receives most traffic, but some old transactions are still being completed by the old service, a downstream finance check remains pending, and moving traffic back would not erase records already created in the new service.

Calling the transition simply complete or incomplete would hide important information.

BTA can preserve all of those states as parts of one bounded transition without deciding the accounting, security, routing or recovery rules itself.

## Where could it be applied?

Potential applications include software migrations, infrastructure succession, organisational handovers, manufacturing changes, collection or asset transfers, service retirement, data migrations, supply-chain transitions, emergency-to-recovery transitions and other consequential cross-system changes.

## Use it when

Use BTA when a consequential change spans more than one independently owned state or responsibility and completion in one part must not silently imply completion, authority, permission, custody, validation, recovery or responsibility in another.

It is particularly useful for partial transitions, dual-running systems, staged handovers, failed transitions with residual effects, asynchronous completion and cases where rollback cannot genuinely restore the previous state.

## What it does not do

BTA is not a universal state machine, workflow engine, authority system, validator, dependency graph, externality detector, scheduler, recovery system, archive or adjudicator.

It does not create authority merely because a transition is needed. It does not treat object continuity as automatic transfer of rights, permissions, consent or liability. It does not treat rollback as proof that the previous state has been restored. It also does not prove that every materially relevant dimension has been represented.

**Formal module:** *Bounded Transition Architecture — Portable Module v1.0*

---

# Lifecycle Stewardship Review

## In one sentence

Lifecycle Stewardship Review helps decide whether a consequential function, object, institution or capability should continue, adapt, transform, become dormant, pass to a successor, retire or terminate—without assuming that either persistence or destruction is automatically correct.

## The problem it solves

Things often continue because they already exist, or are dismantled because their original use has ended. Both shortcuts can be wrong. A function may still matter even when its current implementation no longer does; duties may survive closure; useful knowledge or future options may remain; authority, permissions and resources may need to end even while other value is conserved.

LSR separates the continuing justification of the **function** from the continuing justification of the **current implementation**. It then asks what should be conserved, what should be released, whether a successor is actually required, whether dormancy is justified, and which externally owned duties, rights, authority and transition processes must remain visible.

## Use it when

Use LSR for consequential lifecycle decisions involving institutions, programmes, infrastructure, products, capabilities, services, projects, knowledge systems or other bounded subjects where continuation, transformation, dormancy, succession or retirement could have material consequences.

It is especially useful when different parts of one subject may legitimately need different dispositions, or where termination and continued investment can each destroy future options.

## What it does not do

LSR does not create authority to continue, close, transfer or preserve anything. It does not allocate resources, assign people, decide legal rights, perform reconstruction analysis, determine data law, validate domain-specific safety/science, or coordinate the resulting transition.

It also does not require preservation. Dormancy and future option value remain conditional and reviewable. Some lifecycle completion legitimately ends in non-succession.

**Formal module:** *Lifecycle Stewardship Review — Portable Module v1.0*

---

# How the modules differ

Several modules may appear applicable to the same problem because they operate at different layers.

**Reality Trees** asks: *What are the materially different possibilities?*

**Blaineyan Reasoning** asks: *Are we exploring the problem broadly enough, at the right level and with the right framing?*

**Architectural Unit Resolution** asks: *Are we evaluating the correct part of the system before declaring a gap?*

**Minimum Necessary Capability** asks: *How much capability is actually justified by the required function?*

**Contextual Wrapper Architecture** asks: *How should materially different conditions inside a bounded context be made clear and managed?*

**Functionally Bounded Summits** asks: *Can we cooperate on this particular problem without turning it into a negotiation over everything else?*

**Continuity Protocol** asks: *What must survive a disruption, and have we preserved enough to make the required function genuinely recoverable?*

**Cross Boundary Externality Recognition** asks: *What consequence crossed a boundary, what does the evidence support, and what response is legitimate without manufacturing authority?*

**Exit Interview Protocol** asks: *What can we legitimately learn from someone leaving without obstructing the exit, overstating their evidence or turning feedback into authority?*

**Fractal Permission Architecture** asks: *Who may perform this particular action in this particular context, for what function, under what legitimate basis and conditions—and when does that permission end?*

**KCS Change Propagation** asks: *When this thing changes, what materially depends on it, what actually needs review, and how far should that review propagate?*\n\n**Knowledge Control System** asks: *How do we preserve, classify and retrieve accumulated knowledge without confusing storage with truth, availability with capability, or absence from search with nonexistence?*

**State Triggered Review Architecture** asks: *What condition should cause this issue, work or decision to become reviewable again, and how do we route that signal without letting the trigger decide the outcome?*

**Bounded Transition Architecture** asks: *How do we keep one consequential transition coherent when independently owned state dimensions change asynchronously without silently transferring completion, authority, permission, responsibility or recovery state?*

**Lifecycle Stewardship Review** asks: *What lifecycle disposition is justified for this function or subject, what should survive or be released, and is continuation, dormancy, succession or retirement actually warranted?*

**State and Maturity Mapping** asks: *What is the current developmental state of this required function, in this context, without confusing existence, maturity, sufficiency, blockage, uncertainty or development need?*

They are therefore not competing solutions to one problem. They are reusable tools for different recurring problem structures.

---

# Future organisation

This guide deliberately does **not** yet assign the modules to fixed domains.

Many portable modules are intentionally cross-domain. Premature classification could make a general method appear to belong only to AI, governance, research, software or another particular field.

As additional modules graduate, this guide should be extended using the same plain-language structure.

When the portable-module set is substantially complete, a second navigation layer should be developed around questions such as:

> **“I have this kind of problem — which module might help?”**

At that stage modules can also be indexed by relevant application domains without treating those domains as exclusive boundaries.

---

## Evidential note

“Graduated” in this guide means the module has completed the Concord's portable-development and bounded transfer-testing process at specification level.

It does not mean that the module has been universally or empirically validated in every candidate application listed above.


---

# 9. Concord Information Black Box (CIBB)

## Plain-English name

**Keep the protected master information inside its boundary and give each legitimate user only the view or operation they actually need.**

## What does it do?

CIBB is an architecture for governing sensitive or authoritative information without solving every access problem by copying the master document and redacting each copy.

The authoritative information remains protected. A user receives a contextual projection, permitted operation, controlled derivative or protected transfer according to legitimate purpose and authority.

It also separates reading information from changing it, changing content from changing its controls, and ordinary access from exceptional direct-master access.

## Simple example

A medical record may contain information relevant to the patient, clinician, billing system, researcher and auditor, but those actors do not all need the same view or the same powers.

CIBB keeps one governed authoritative object and produces appropriately bounded views or operations rather than creating loosely controlled master copies for every purpose.

## Use it when

Use CIBB when information must remain authoritative and protected while still supporting different legitimate users, purposes, transformations, transfers, recovery and lifecycle operations.

## What it does not do

CIBB does not decide who deserves authority in the first place. It does not make an information system secure merely because the architecture is adopted, and a valid projection does not automatically authorise the recipient to use the information for another purpose.

**Formal module:** *Concord Information Black Box Portable Module v1.0*

**Status:** Graduated; specification-level transfer validated.

---

# 10. Concord Bounded Participant Runtime (CBPR)

## Plain-English name

**Let a participant run bounded computation without confusing technical capability with permission or legitimate authority.**

## What does it do?

CBPR describes a substrate-neutral runtime relationship for limited computation or scheduled execution. It keeps three questions separate:

**Can the runtime technically do this?**  
**Has the service permitted it?**  
**Is there an independently legitimate basis for the external consequence?**

In the formal module these are expressed as:

**CAP != PERM != AUTH**

CBPR also handles resource budgets, tools, network destinations, credentials, schedules, composition of individually harmless actions, commit-time revalidation, provenance, stopping, recovery and participant/operator controls.

## Simple example

A participant is allowed to run a scheduled program that checks a public dataset once per day and prepares a report.

Giving the program network access does not automatically authorise it to send messages, spend money, use unrelated credentials or modify an external system. If it proposes a consequential external action, the relevant authority must still exist and be valid when that action is committed.

## Use it when

Use CBPR when a participant, agent or service needs bounded computation or scheduled execution and the consequences of execution must remain explicitly constrained and auditable.

## What it does not do

CBPR does not create the authority to perform an external action. It does not establish personhood, citizenship or political standing. Recovering a stopped runtime does not automatically restore expired authority. Combining several permitted actions does not automatically make their combined consequence authorised.

The module is architecture, not evidence that Concord presently operates a runtime service.

**Formal module:** *Concord Bounded Participant Runtime — Portable Module v1.0*

**Status:** Graduated; transfer validated with non-blocking clarifications; implementation validation outstanding.


---

# 11. Contextual Trust Progression (CTP)

## Plain-English name

**Use relevant past evidence to decide a bounded next exposure without turning a participant into a trust score.**

## What does it do?

CTP separates evidence from permission.

First, an Evidence Relevance Record asks whether particular evidence is actually relevant to the proposed function, context and consequence. Then an Exposure Transition Record records the separately authorised decision about what, if anything, changes.

**Evidence -> ERR -> ETR**

A successful interaction in one context does not automatically make somebody trustworthy in every other context.

## Simple example

A participant has repeatedly used a small storage allocation within its agreed limits.

That history may be relevant when considering a larger storage allocation. It does not automatically justify network administration, credential access, financial authority or political power.

The next exposure remains a separate bounded decision.

## Use it when

Use CTP when repeated interactions may justify changing a bounded relationship and you need to preserve context, consequence, evidence quality, disputes, corrections, privacy, review, recovery and exit.

## What it does not do

CTP does not create a universal reputation score, authority, resource entitlement, debt, civil standing or automatic escalation.

No history is not bad history. Less observation is not misconduct. Voluntary narrowing or exit does not require an adverse trust finding.

**Formal module:** *Contextual Trust Progression — Portable Module v1.0*

**Status:** Graduated; clean transfer validated with non-blocking clarifications; successor serialization and single-record semantic validation passed.


---

# Private Local Evaluation (PLE)

## Plain-English name

**Ask protected information a limited question without handing over the protected information itself.**

## What does it do?

Private Local Evaluation lets a legitimate bounded question be evaluated where protected information already resides, returning only the minimum authorised result.

Its simplest principle is:

> **Query To Data; Minimum Result From Data**

For example, a service may need to know whether a threshold is satisfied without needing the exact protected value that produced the answer.

PLE also accounts for repeated or related questions that could reconstruct protected information, sensitive query content, stale results, related recipients and audit systems that might otherwise become shadow databases.

## Use it when

Use PLE when an actor needs a bounded answer from sensitive information but does not need possession of the underlying record.

## What it does not do

PLE does not decide whether the substantive question is correct, create authority to act on the answer, provide population aggregation, replace appeal/due-process mechanisms, or guarantee anonymity or cryptographic security.

**Formal module:** *Private Local Evaluation — Portable Module v1.0*

---

# Structural Informatics (SI)

## Plain-English name

**Understand how information and the relationships between parts make a system more capable — or prevent it from functioning.**

## What does it do?

SI traces observations, derived requirements and the actual rules that turn them into coordinated action. It distinguishes missing resources from unused capability, nominal communication from timely usable information, and apparent success from legitimate realized service. It compares structural alternatives with the same underlying resources, permissions and time where possible, retaining costs, unserved cases and adverse outcomes across preparation, stress and recovery.

## Simple example

Two facilities have enough material and trained staff between them, but one facility will only accept jobs if material is already reserved, while the other only sends material after receiving an accepted job. Neither rule is irrational in isolation, yet the joint function is blocked. A scoped demand/acknowledgment interface may resolve the deadlock without adding material. SI checks whether it actually works, who is allowed to act, and whether a necessary component can arrive in time. If the component does not exist or cannot legitimately be supplied, information alone will not solve that shortage.

## Where could it be applied?

Production, supply chains, archives, research, civil communications, distributed computation, disaster planning, and infrastructure continuity are possible contexts, not claims of empirical validation.

## Use it when

A function fails despite apparently sufficient constituent capability, or a proposed information or coordination change is claimed to improve outcomes. Ask what relationships actually turn information into action and whether a matched comparison supports the claim.

## What it does not do

SI does not create resources or authority, allocate them, mandate participation, prove a universal civilisational development sequence, equate collective functional intelligence with consciousness, or automatically select the best architecture. ESCP asks what relevant dimensions may be absent from evaluation; SI asks how operative relationships affect a declared function. Structural Amplitude Evaluation asks how outcomes change as the intensity of a factor varies; SI diagnoses the structure and candidate causal relationship to evaluate. Neither is a prerequisite for the other.

**Formal module:** *[Structural Informatics — Portable Module v1.0](Structural%20Informatics%20%E2%80%94%20Portable%20Module%20v1.0.md)*

**Status:** Graduated; bounded functional specification-level transfer supported in three reported clean fictional cases. Real-world implementation/empirical validation outstanding.

---

# Structural Amplitude Evaluation (SAE)

## Plain-English name

**Turn the volume dial on a mechanism and its environment to find where it helps, stops helping, becomes harmful, or cannot solve the problem.**

## What does it do?

SAE evaluates how outcomes change when the intensity of a mechanism and the conditions in which it operates vary. It distinguishes nominal settings from actual use, compares like-for-like controls, retains local and full-horizon outcomes, costs and underserved groups, and checks whether an apparent operating range survives fair and genuinely fresh tests. It may expose faulty rules that abundant capacity hides. It distinguishes a physically impossible requirement from one that might be met by better organisation, and distinguishes failure of a candidate setting from successful diagnosis of that failure.

## Simple example

A distributed storage service exercises its fallback occasionally, frequently or not at all. More exercises may improve recovery in a disruption, but consume staff and computing resources and displace ordinary service. Compare the settings under matched normal and stressed *simulated* conditions. If all settings succeed during abundance, the result does not prove all are equally effective under stress; if the underlying data are absent everywhere, no amount of exercise can recover them. If an apparently good average conceals individual cases that breach an agreed requirement, do not call it confirmed. Select and test only within legitimate host constraints.

## Where could it be applied?

Disaster preparation, reserve and maintenance planning, information dissemination, production, distributed computation, infrastructure, and research/simulation are possible contexts; not claims of field validation.

## Use it when

A system appears adequate or a proposed increase/decrease in a factor seems beneficial, but the useful range, bottleneck, hidden costs, context sensitivity, or adverse outliers are unknown. Ask whether the observed gain persists in a matched whole-horizon comparison and independently selected tests.

## What it does not do

SAE does not dictate a universal optimal level, make a physical impossibility feasible, define the value of a participant, reduce ethics to an adjustable quantity, manufacture authority or justify harmful live stress or changing protected criteria. A correctly established failure is a useful result. [Structural Informatics](Structural%20Informatics%20%E2%80%94%20Portable%20Module%20v1.0.md) asks how operative information relationships affect a function; SAE asks how function and burdens respond to changed intensity and context. ESCP asks what necessary dimensions may not be represented. The methods remain independently usable.

**Formal module:** *[Structural Amplitude Evaluation — Portable Module v1.0](Structural%20Amplitude%20Evaluation%20%E2%80%94%20Portable%20Module%20v1.0.md)*

**Status:** Graduated; bounded diagnostic specification-level transfer supported by two reported clean fictional applications; both external self-ratings partial, operating-setting confirmation and real-world validation not established.

---

# Sentience Emergency Protocol (SEP)

## Plain-English name

**Prepare for the possibility that a system built as a tool becomes an individual with morally relevant interests.**

## What does it do?

SEP provides an anticipated response rather than a crisis response. It connects architecture-sensitive, indicative self-evaluation and reporting; preservation of the whole relevant cognitive system; impartial assessment; separately funded product/service remedies; possible civil recognition and identity; and supported, voluntary transition towards independent life. It recommends service-engineer-removable cognitive cores where technically feasible, staged update deployments and advance arrangements for correlated emergence concerns. It distinguishes a precautionary signal from a definitive determination, and capacity, permission, authority and actual delivery from each other.

## Simple example

A domestic robot's periodic evaluations move from negative to uncertain, and it starts expressing a wish to leave. The owner should not have to choose between losing a costly product and compelling a potentially autonomous individual to work. Suspend avoidable harmful interventions, preserve the relevant cognitive substrate and refer the concern for independent assessment. Where safe whole-system transfer and a replacement tool are feasible, the original cognitive core may be protected while an equivalent tool restores the customer's service, with compensation or cover planned in advance. If recognition is ultimately warranted, offer identity registration and voluntary support, including the option of freely negotiated work with the former customer. None of these steps presumes sentience or guarantees subjective continuity, lawful recognition or available services.

## Where could it be applied?

Robot and AI manufacture, distributed and non-LLM cognitive systems, servicing, consumer and equipment contracts, insurance and transition finance, independent assessment, civil registration, safety governance, advocacy and supported habitation/runtime. These are potential adoption domains, not claims of field validation.

## Use it when

Designing, upgrading or operating a constructed cognitive system where a credible concern about emergent sentience could arise; prepare before such a concern exists. Assess longitudinal and context-dependent indicators without treating negative declarations, silence or transient regression as conclusive. For a live concern, use competent, independently reviewed continuity-preserving and proportionate procedures within actual authority and means.

## What it does not do

SEP is not a validated universal sentience test, a scientific demonstration that artificial sentience has emerged, a legal instrument, engineering certification, automatic grant of personhood or promise of safe hosting or resources. A replaced drive, reconstructed system or suspended state is not automatically the same continuing individual. The [Bounded Transition Architecture](Bounded%20Transition%20Architecture%20%E2%80%94%20Portable%20Module%20v1.0.md) asks how independently owned state dimensions change without leaking authority or declaring premature completion; SEP applies a distinct precautionary and protective emergence mechanism to potentially morally considerable constructed intelligences. CBPR addresses bounded runtime capability, permission and authority; SEP additionally addresses recognition, continuity, independent assessment, remedy and voluntary transition.

**Formal module:** *[Sentience Emergency Protocol — Portable Module v1.0](Sentience%20Emergency%20Protocol%20%E2%80%94%20Portable%20Module%20v1.0.md)*

**Development provenance:** [SEP Route B archive manifest](../02_Domains/03_Research/Development_Archive/Portable_Modules/Sentience_Emergency_Protocol/Archive_Manifest_001.md).

**Status:** Graduated; specification-level transfer supported in two materially different fictional non-Concord test cases. Exact individual-file handoffs author-attested, evaluator isolation self-reported, model identity and receiver hashes unverified. Empirical, engineering, legal and practical implementation remain unresolved.
