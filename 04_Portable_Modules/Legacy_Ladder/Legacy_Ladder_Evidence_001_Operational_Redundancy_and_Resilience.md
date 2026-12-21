# Legacy Ladder — Evidence Example 001

## Operational obsolescence, resilience redundancy and the UK digital telephone transition

**Concord Framework | Alexander C. Blainey | 21 December 2026**

**Evidence classification:** controlled computational experiment, with a separately sourced real-world application. The simulation findings are observations of an artificial system, not field measurements of the UK telecommunications network.

**Licence:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

### 1. Origin and purpose

The [Legacy Ladder portable module](The%20Legacy%20Ladder-%20Knowledge%20and%20Technological%20Continuity.md) identifies technological continuity as preservation of a usable chain of knowledge, skill, tools, infrastructure and dependencies. Sections 18–22 address redundancy, selective preservation, keystone rungs and the highest surviving recovery point. It does not propose retaining every historical technology indefinitely.

During the Ethical Kernel Artificial Life Experiment, successive communication mechanisms were evaluated, including person-to-person exchange, shared message boards, adaptive information retrieval and a simpler periodic fallback. The development unexpectedly exposed a distinction between a mechanism whose normal operational contribution is redundant and one whose contingency contribution may still matter.

A.C. Blainey recognised the Legacy Ladder implication during review of V059: a successor may supersede an earlier system, yet the loss of the earlier capability can cause regression to a substantially lower surviving rung if the successor later becomes unavailable. V060 was designed to test the limited, measurable form of that hypothesis. Blainey subsequently identified the UK's migration from traditional analogue landlines to digital telephony as a real-world application of this continuity question.

### 2. Controlled evidence

#### V059 — Normal operational redundancy

In V059, receiver-local information sufficiency was evaluated using maximum accepted observation age. A 20-tick elapsed-time fallback and a purely demand-triggered policy were compared at a 21-tick freshness threshold.

Across 160 matched runs, all 37,513 recorded rows in the summary and history comparisons were identical after excluding policy identity and the four fields that attributed requests/replies to the fallback or stale-information trigger. The 20-tick timer was nevertheless classified as responsible for 6.66–7.84% of queries across the eight experimental contexts.

Thus, observing a mechanism operating does not establish its independent contribution. In the tested normal condition, removing it made no substantive difference to recorded actions or outcomes. This is stronger evidence than merely similar average results; it is bounded counterfactual equivalence for the observed model runs.

#### V060 — Failure of the successor mechanism

The same adaptive retrieval controller was then deliberately disabled for 40 or 80 simulation ticks. The shared publication board, power-free communication model, other ecological functions and first-query trigger remained operational; the older elapsed-time mechanism could independently resume retrieval when available. Four preparedness conditions were compared against an unaffected matched control:

- **Lost:** earlier periodic capability unavailable during the outage.
- **Archived:** restoration after 25 ticks, modelling reconstruction latency.
- **Dormant:** activation after 5 ticks.
- **Hot standby:** earlier timer available throughout.

Restoration delays were chosen experimental parameters, not real engineering times or measured reconstruction costs. All other model conditions were matched. V060 included 1,440 newly executed observations, 80 exact healthy V059 reference reproductions, two seed sets, two geographic scales, two resource-renewal conditions and two mutual-aid conditions. All 301 automated tests and recorded pre-outage matching checks passed.

| Legacy condition | 40-tick outage coverage | 80-tick outage coverage |
|---|---:|---:|
| Unaffected control | 68.36% | 59.64% |
| Lost | 34.37% | 25.40% |
| Archived | 38.94% | 33.24% |
| Dormant | 47.48% | 39.47% |
| Hot standby | 47.64% | 39.59% |

Coverage is the percentage of eligible organism-ticks in which an organism held at least one valid remote regional report, averaged across eight matched contexts. It is not a measure of total communication availability, report truth, or knowledge sufficient for every decision.

The 80-tick outage provides a particularly clear result. In the lost condition, coverage fell to **zero in both of the final 20-tick outage windows, in every one of the eight contexts**, despite surviving eligible organisms. All retained legacy tiers preserved nonzero coverage. Dormant activation achieved almost the same average coverage as immediate availability. Fresh matched seed-cluster intervals for outage coverage improvement over lost excluded zero in all four fresh contexts for each retained tier at both outage durations.

There was no comparably reliable improvement in physical population survival or mature lifespan. Local foraging, resource sharing and other capabilities remained. A failure of a measured information capability is not equivalent to collapse of an entire civilisation. When the adaptive controller was restored, the measured information capability recovered. Persistent or destructive infrastructure failure was not modelled. No upkeep or reconstruction cost was priced.

**The demonstrated result is conditional:** a legacy mechanism with no independently measurable ordinary operational utility in V059 contributed materially to maintaining information capability during the specific controller failure in V060. The evidence does not establish universal superiority of older technology, independence from all failure modes or an economically optimal retention tier.

### 3. The continuity principle

The distinction is between **operational redundancy** and **resilience redundancy**.

> The operational obsolescence of a capability does not establish its obsolescence as a continuity or recovery mechanism.

While the advanced path works, a superseded path may have negligible independent marginal utility. Under a failure that disables the advanced path but leaves the older path functional, its marginal utility can become substantial.

The model also separates archive/reconstruction, dormant executable capability and immediate availability. Their relative value depends on the surviving buffer of usable capability, duration of the failure, reactivation time and the dependencies that remain intact. An archive is not assumed to be an executable recovery system. The V060 delays act only as explicit proxies for differing preparedness, consistent with the module's distinction between knowledge records and working lineages.

A useful accompanying planning measure is the **maximum tolerable legacy reactivation time**: the greatest activation delay compatible with a specified minimum capability, for a specified disruption and service requirement. This must be established by tests, not assumed to be the same for all technologies. Other important quantities are regression depth, integrated capability deficit, recovery time and the cost of retaining each tier.

### 4. Contemporary application — United Kingdom landline migration

As at 21 December 2026, the UK is approaching the retirement of its traditional public switched telephone networks (PSTNs) in favour of digital voice services such as Voice over Internet Protocol (VoIP). In a November 2026 letter, the Minister for Creative Industries, Media and Online described Openreach's target of 31 January 2027 and later 2027 closures for Virgin Media O2 and KCOM [3]. These are network-specific migration timescales, not a claim that every copper connection will disappear on that date.

A material dependency change is documented explicitly by both Ofcom and the government's Telecare National Action Plan [1, 2]. A basic corded handset on a functioning traditional exchange-powered line can operate without electricity at the customer's premises. A digital voice installation generally requires powered customer equipment, such as a broadband router and, where fitted, an optical network terminal or other access equipment. A local power outage can therefore disable both home broadband and digital voice if adequate backup power is absent.

The Legacy Ladder concern is **common-mode dependency**, not that every UK telecommunications service has become a single literal network or a single point of failure. The fixed network has multiple operators and architectures, mobile networks provide alternative paths, and batteries and other resilience provisions may preserve essential services. Their effective independence must be established against the particular hazard. For example, two communication paths that depend on the same premises supply, access infrastructure or exhausted battery can fail together. Battery backup at one location cannot by itself ensure upstream connectivity.

Ofcom's published consumer guidance explains that providers must offer eligible landline-dependent customers a free solution that enables emergency access during a power cut for at least one hour, with some providers offering longer-duration alternatives [4]. The government's telecare plan identifies particular compatibility and power-resilience concerns for legacy alarm systems [2]. These safeguards are important; one hour is a minimum protection requirement for eligible emergency-call access, not evidence that all communication services are guaranteed throughout an extended regional outage.

There are also substantial reasons for modernisation. UK government guidance identifies ageing PSTN equipment, limited replacement parts and deteriorating maintainability [5]. The November ministerial letter explicitly warns that analogue lines are not guaranteed to survive power cuts or physical damage and describes resilience benefits from modern digital infrastructure [3]. A corded analogue handset's power advantage is not a guarantee of the wider network's availability; cordless handsets, exchange backup endurance and line damage matter. Nor is retained copper necessarily a retained exchange-powered PSTN.

The research therefore does **not** prescribe indefinite retention of the national PSTN or conclude that the transition reduces overall national resilience. It identifies a testable planning question: when the old full-scale system is withdrawn, does the successor or an independent alternative retain sufficient essential communication functionality across the duration and shared dependencies of credible failures? A safe and maintainable substitute may satisfy the Legacy Ladder objective better than the historical implementation itself.

### 5. Application to legacy planning

Before withdrawing a capability that supports essential services, evaluate:

1. **Function and dependencies:** identify the capabilities provided by old and new implementations under healthy conditions and specified degraded states. Map shared power, network, equipment, staffing and supply dependencies.
2. **Independent recovery points:** determine what earlier or alternative paths actually remain usable when the advanced service fails. Do not count two routes sharing the failed resource as independent.
3. **Retention depth:** distinguish documentation and skills, reconstruction resources, maintained dormant capability, and active standby. Include whether recovery resources themselves survive the disruption.
4. **Time:** measure time to detection, activation, restoration and acceptable end-to-end service. Compare each with the service's tolerable outage and available residual capacity.
5. **Costs and material utility:** balance operation, preservation, security and reconstruction costs against consequence and duration of loss. Test where maintaining the older implementation, a limited recovery seed or a functionally independent modern alternative is justified.
6. **Verification:** exercise degraded-mode transitions and end-to-end recovery with realistic failure combinations, including isolated failures and prolonged shared-dependency failures. Document limitations, capacity and actual outcomes, not solely availability claims.

This is directly relevant to the portable module's Sections 18 (Redundancy), 19 (Manufacturing Seed Banks), 20 (Selective Preservation), 21 (Keystone Rungs) and 22 (Civilisational Recovery Question). The module's existing twelve levels describe continuity of knowledge and capability; the four experimental states illustrate operational preparedness within that framework and do not replace those levels.

### 6. Further research

The next artificial-life experiment should disable the shared message-board service, comparing a backup that still depends on that service with an earlier directly communicating system. V060 cannot answer that common-dependency counterfactual. Follow-on tests should vary outage severity, reconstruction time, operational costs, capacity and the degree to which other activities depend on the lost information capability.

For the telephone case, empirical validation would require actual outage exercises or reliability data: service availability with differing failure durations, backup endurance, end-to-end connectivity, geographic variations and service-specific needs. Simulation ticks and reported coverage values cannot be transferred numerically to UK telecommunications.

### Source record

**Concord research — exact version references**

- [V059 — Periodic fallback amplitude, complete research record](https://github.com/ACBlainey/Concord-1.4a/tree/d27e2cdfc22fbfdca27707036c10ce06c92cbe22/02_Domains/03_Research/Active_Development/Ethical_Kernel_Artificial_Life_Experiment/Version_059). Protocol, endpoint equivalence, raw bundled histories and validation logs.
- [V060 — Legacy Ladder under retrieval-controller failure, complete research record](https://github.com/ACBlainey/Concord-1.4a/tree/abd43081be447db660e02cc1b7ddd1da2011d993/02_Domains/03_Research/Active_Development/Ethical_Kernel_Artificial_Life_Experiment/Version_060). Protocol, matched runs, phase trajectories, outcomes, paired intervals, source and validation logs.

**UK telecommunications — official sources consulted 21 December 2026**

1. Ofcom, [Open letter: Ability of customers to contact the emergency services during a power cut](https://www.ofcom.org.uk/siteassets/resources/documents/phones-telecoms-and-internet/information-for-industry/telecoms-regulation/open-letter-999-programme.pdf?v=329993), pp. 1–2. Contrasts exchange-powered corded phones with premises-power-dependent VoIP.
2. UK Government, [Telecare National Action Plan: protecting telecare users through the digital phone switchover](https://www.gov.uk/government/publications/telecare-national-action-plan-protecting-telecare-users-throughout-the-digital-phone-switchover/telecare-national-action-plan-protecting-telecare-users-through-the-digital-phone-switchover), section on resilience in a power cut.
3. UK Government, [Telecoms Minister Ian Murray writes to telecoms bosses](https://www.gov.uk/government/publications/telecoms-minister-ian-murray-writes-to-telecoms-bosses), November 2026. Migration schedule, safeguards, modernisation rationale and explicit acknowledgement that neither analogue nor digital technology guarantees outage survival.
4. Ofcom, [Your landline is going digital: what you need to know](https://www.ofcom.org.uk/phones-and-broadband/landline-phones/future-of-landline-calls), updated 26 August 2026. Emergency-call access and backup arrangements.
5. UK Government, [Moving landlines to digital technologies](https://www.gov.uk/guidance/moving-landlines-to-digital-technologies). Rationale for migration and legacy maintenance difficulties.

**Provenance note:** This companion records Blainey's Legacy Ladder interpretation of V059–V060 and the UK application subsequently identified by him, with AI-assisted synthesis and official-source verification. The original portable module's conceptual definition and twelve-level structure are unchanged. The empirical claim is limited to the reproducible computational observations; the real-world case illustrates a documented dependency shift and motivates real-world testing.
