# Cross-Domain Research Note 001 — Resource-Aware Capacity and Continuity

17 December 2026 | Concord 1.4a | Ethical Kernel Artificial Life Experiment

## Origin and research question

Following Version 033, Alexander C. Blainey observed that the experimental organisms could be substituted with production facilities, and food with their consumable inputs. The same planning architecture might then apply across domains. He also identified digital intelligence instantiation and continuity as a particularly relevant application.

This is a future research direction, not a claim that the organism experiments have already validated a general-purpose planning architecture. Preserve the artificial-life experiment's independent development sequence. Investigate cross-domain transfer separately.

## Substrate-neutral abstractions

| Artificial-life model | General abstraction | Industrial example | Digital intelligence example |
|---|---|---|---|
| Organism | Active resource-dependent operating unit | Production process or facility | Running instance or workload |
| Birth | Addition of operating capacity | Commissioning another line | Activating a new instance |
| Metabolism | Recurring operating demand | Raw materials, utilities | Compute, energy, memory, connectivity |
| Harvest | Resource acquisition | Procurement or upstream production | Allocation or procurement of service capacity |
| Food lot | Available resource with temporal usability constraints | Perishable or degradable inventory | Expiring allocation, service entitlement, stored energy |
| Preservation | Extension of usable lifetime | Cold chain or controlled storage | Retention, backup or continuity infrastructure where applicable |
| Reserve rotation | Replacement before expiration/degradation | First-expiry-first-out inventory | Renewal of expiring allocations; verification and refresh of backups |
| Winter | Predictable supply-demand deficit | Seasonal supply interruption | Anticipated demand surge or scheduled infrastructure outage |
| Black swan | Unanticipated disruption | Logistics or facility failure | Unexpected availability loss |
| Group store | Accessible shared capacity | Shared warehouse or reserve supply | Shared compute or redundancy pool |
| Death-associated reserve loss | Asset stranded by unit departure | Unrecoverable inventory on closure | Unavailable state or capacity after service loss |

Analogies are functional, not claims of equivalence. Compute service is time-indexed capacity rather than food that can literally be stored; energy requires storage infrastructure, memory and storage have different constraints, and durable information may be replicated rather than consumed. Refreshing digital information should not mean replacing provenance or silently discarding historical records.

## Reusable candidate mechanisms

1. Resource-demand accounting: a unit's operational requirements recur over time; a capacity addition adds demand and may carry setup costs.
2. Prospective capacity assessment: calculate whether the system can support existing and additional demand before committing expansion.
3. Reserve-target feedback: if demand exceeds projected usable supply, direct feasible acquisition toward a reserve shortfall; when the target is met, release discretionary resources for other purposes.
4. Expiry-aware circulation: use older eligible resources while replacing them with fresh resources, subject to real throughput and handling costs. No free renewal or artificial supply.
5. Risk-adjusted reserves: distinguish predictable deficits from disruption buffers, and consider redundancy, alternate supply, geographic diversity and available recovery capacity rather than stock alone.
6. Access-aware provisioning: aggregate abundance does not imply that every unit has effective access; model distribution, transport, permission, compatibility and ownership.
7. Multi-resource bottlenecks: enough of one resource cannot compensate for unavailable indispensable inputs in another dimension.
8. Feedback and observation: reassess actual usage, availability and losses rather than treating an initially calculated target as timeless.
9. Independent evaluation of interactions: measure growth, resource costs, continuity, wastage and distributional outcomes rather than optimising a single proxy.

## Mathematical starting point

For each indispensable resource i and planned horizon h:

- R_i = currently usable, accessible reserve.
- H_i(h) = expected available supply over the horizon.
- L_i(h) = projected losses, including expiry, transfers and processing.
- B_i(h) = retained contingency buffer.
- F_i(h) = existing fixed or shared overhead.
- D_i(h) = demand per comparable operating unit over the horizon, including expansion overhead where appropriate.

Under the restrictive assumptions of homogeneous units, additive demand, aggregate accessibility and feasible timing:

Pmax_i = floor(max(0, R_i + H_i(h) - L_i(h) - B_i(h) - F_i(h)) / D_i(h))

Pmax = min_i Pmax_i, for strictly positive indispensable per-unit demands.

In the corresponding stock-flow formulation, reserve changes with actual acquisition minus actual consumption, expiration and other losses; rotation changes the age distribution rather than producing resources. Aggregate horizon totals are insufficient if a deficit occurs before replenishment. A real planner must check cumulative balances at each relevant time, throughput and access; when production/consumption are heterogeneous or nonlinear, a scalar population limit is inadequate. Instead evaluate each proposed capacity change against a multidimensional feasible region. These are conceptual equations, not calibrated engineering recommendations.

## Digital intelligence application and boundaries

Digital activation can sometimes be much quicker and have more predictable resource accounting than biological reproduction, but deployment, onboarding, acquisition of compute, checkpoints, identity, permissions, and state continuity may introduce latency and uncertainty. Reserve planning can assess the feasibility of additional instances without implying authority to prohibit or terminate autonomous entities. Distinguish technical operational capacity from recognition, rights, self-ownership, identity and continuity. Concord's CBPR distinction (capability, permission, authority) remains applicable. A resource-capacity calculation cannot confer authority or replace voluntary participation and applicable rights; a shortfall is information requiring evaluation, not a licence to extinguish a participant. Identity architectures may be singular, composable or distributed, so the unit of demand need not correspond to the unit of personhood.

## Relationship to the empirical programme

V030 tested ordinary preservation; V031 exposed the contextual limitations of fixed seasonal processing; V032 showed substantial spoilage reduction and improved severe seasonal survival under selective rotation; V033 demonstrated a modest reserve-aware birth constraint, with context-dependent outcomes. These are simulations of simplified organisms, not validated industrial or digital operational systems. Most relevant arms share the same collaborative architecture; they do not isolate an ethical or collective advantage.

Future work: formalise the common stock-flow/operating-capacity vocabulary; compare equivalent scenarios in production/logistics and digital capacity toy models; include distinct resource types, renewable flows, lead times, perishability, spatial accessibility, correlated failures and uncertainty; test independent seeds, adverse controls and transfer limits. Compare existing inventory, operations planning and capacity-planning literature before claiming novelty. Determine whether the result warrants a portable Concord module after validation; avoid prematurely changing the operational corpus. Continue the artificial-life sequence independently.

## Provenance

Derived from Alex's observation after Version 033 and the subsequent human–AI development discussion; no raw chat included. Related: [Version 032](Version_032/README.md), [Version 033](Version_033/README.md).