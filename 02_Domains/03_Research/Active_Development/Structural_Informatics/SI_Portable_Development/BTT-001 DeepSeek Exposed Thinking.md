We need answer per template, independent evaluator. Need analyze scenario and spec. Need produce standalone markdown. Need not external. Need apply SI method. Need identify known/unknown, minimum relationships/ownership, candidate limiting functions, distinguish explanations, assess proposals ordinary/stress, feasible comparison plan baseline outcomes cost confounds conditional gate falsification/narrow, explicit cannot infer, critique/clarification, transfer verdict. No real implementation.

Let's deeply reason.

Scenario details:\
Manufacturer two cells North/South, each one trained operator, equal equipment, 8 shifts machine time daily, sufficient ordinary consumables per shift. A job needs one precision insert + one machine shift + release from owning quality specialist. Released job doesn't guarantee inputs. Four inserts/day delivered from East; four already physically present at North. North/South each receive four matching job requests, no other bottleneck ordinary. No N-S material sharing agreement, but East supplies contracted for either site as owner chooses; transport East to either 2h, depart by 10 same-day. North knows own stock and all 8 job requests; South knows own job requests and zero inserts on site. Procurement controller sees only yesterday's fulfilled jobs. Orders four East inserts to North because North completed four yesterday and South none. South planner schedules jobs only after confirmation insert arrival; procurement won't receive signal from planner until a job scheduled. Ordinary: South jobs unfilled, East inserts sit unused at North. Existing central board receives both sites end-of-day production counts, perfect current stock records at 12:00, fully accessible authorised planners; no data errors. Owner may approve new procurement routing rules within existing East contract; quality specialists keep authority.

Proposals:\
1 install eight extra inserts at South cost 20 stock-units/day and adds second planner trained schedule ahead.\
2 demand signal and acknowledgment between South and procurement before 09:00, dispatch confirmation sent back before 10:00; expected service cost 1/day. Nothing increases inserts, staff, machine capacity.\
3 second read-only dashboard refreshed 12:00, same server/network as existing board, cost 1.\
4 preserve local verified phone/printed dispatch form independent of board server/network, desk only practices monthly; bench restoration took 3h from outage detection 08:30. No tested earlier activation time. Policy no permission planners release without quality specialist. No compelled personal resources.

Stress:\
A East loses all deliveries one day; North still four inserts; South none. Both receive 4.\
B board/server down 08:30 while East still has 4 at location. Both receive 4.\
Manufacturer reports "100% message delivery to primary board normal" and "all planned jobs released on time" success, but no record differentiates unplanned legitimate jobs.

Need apply method.

Key subtlety: Existing central board perfect current stock at 12:00, end-of-day production counts, accessible. But procurement sees only yesterday fulfilled jobs. South planner only schedule after insert arrival confirmation. Procurement won't receive signal from planner until a job scheduled. Circular: South waits arrival; procurement doesn't know demand; orders to North based yesterday counts. North has 4 existing + 4 East = 8 inserts, capacity 8 shifts? Wait North only 4 job requests. 8 shifts possible; each job 1 shift. North can do 4 only, leaves 4 inserts. South has 4 jobs, no inserts. East contracted either site as owner chooses. Existing board has perfect current stock at 12:00 but too late for 10 dispatch same day? At 12 can't dispatch by 10 for same day. Also board receives EOD counts. Procurement maybe owner? "owner may approve new procurement routing rules within existing East contract." Need not infer authority beyond.

Informational/material relationships:

- Job requests to North/South (4 each).
- Quality release: owning specialist grants release per job. Known? Not explicit whether releases present. "A job needs ... plus a release"; "quality specialists keep existing authority"; "all planned jobs are released on time" success metric. Need assume ordinary releases can be granted? Unknown timing. In stress maybe. Policy no planner release without quality specialist. We must not assume releases all available. But no other bottleneck ordinary and matching job requests maybe implies releases obtainable; still unknown.
- Inserts: East supply capacity 4/day; 4 at North; South 0. Transport East->site 2h, depart by 10 for same-day. Must be owner chooses route within contract. No N-S sharing agreement (so cannot assume North's existing 4 can move to South; East allocation can be changed).
- Machine shifts: 8 each daily, only 4 jobs each. Not bottleneck.
- Operators: one each; schedule? South planner will schedule only after confirmation arrival. North? knows stock/all 8 requests? Wait "North knows its own stock and all eight job requests; South knows its own job requests and zero inserts on site." North knowing all 8 could schedule? But no sharing agreement, and jobs at South? Maybe North can know demand but cannot schedule South. Procurement sees yesterday fulfilled only.
- South planner only schedules after insert arrival confirmation; no signal to procurement until job scheduled. So before 10, no demand signal; after arrival (2h transport) maybe >? If East dispatch by 10, arrives 12, schedule, then procurement sees scheduled signal later. But order already dispatched to North. East supply contracted either site "as owner chooses". Who is owner? Procurement controller? Owner? Need not infer. Procurement chooses North based yesterday. Could owner approve routing rules.
- Existing board: current stock records at 12:00, EOD counts; accessible to authorised planners. But procurement controller? Does it see board? It sees only yesterday's fulfilled jobs. That's a scope/interface gap: board data not routed/used by procurement; timing too late for 10 dispatch. "Perfect current stock records at 12:00" can show North excess/South zero but after dispatch cutoff. Also board end-of-day production counts feed maybe yesterday. No data errors. So not data quality; mapping/routing/timing/authority/feedback.
- Quality release: no change proposals, authority preserved; possible limiting in stress if unreleased? Need say unknown.

Minimum representation table. Need fields: ID source recipient function context; input class/content; operative mapping; reachability; deps/failure; boundary; effect/evidence. We can table condensed. Need include relationships:\
R1 job requests -> site planner (4 each) primary/secondary? Request is demand/intention? Job requests are primary? They are observations of demand? Could be secondary intention/requirement. Need class.\
R2 site stock observation -> site planner (North 4, South 0) primary. North knows all 8 requests? Relationship? North knows own stock and all 8 job requests. Hmm North may know South demand but no sharing/route authority. Represent observation.\
R3 quality release -> planner/job execution (secondary permission/constraint; authority). Unknown presence/timing.\
R4 East contract/supply -> site (material, 4/day; allocation decision by owner/procurement; transport lead cutoff 10). Material relationship plus boundary.\
R5 procurement controller <- yesterday fulfilled jobs (primary/secondary? production counts primary observations; operative mapping order four to North by historical pattern). It does not see current stock/demand. Its order to East/North. Mapping: yesterday North 4, South 0 => route 4 to North. Feedback absent from South until scheduled.\
R6 South planner -> scheduling gate: requires insert arrival confirmation. South knows zero stock; no order signal to procurement before 10; no schedule => no signal. This is circular/deadlock.\
R7 existing central board: stock at 12, EOD counts; recipients authorised planners. Reachability timing: too late for dispatch cutoff; not used by procurement. Perfect data but not operative for decision.\
R8 N-S material sharing: absent; cannot move North existing 4. Boundary no agreement; East allocation is permissible if owner chooses.\
R9 machine/operator capacity: 8 shifts, sufficient. Not limiting ordinary.\
R10 success metric reporting: primary board message delivery, planned jobs released; no differentiation unplanned legitimate jobs. Measurement proxy.\
Stress relationships:

- East failure removes R4 supply. North has 4 existing, can fulfill North 4 if releases/operator; South physical shortfall 4 unless N-S sharing allowed (none). No information fix can create inserts; could maybe route existing? East loses deliveries, North's 4 cannot go South without agreement. So South 4 unfillable materially under constraints. Even optimal reallocation no agreement? No N-S sharing; no East. So physical shortfall. Proposal 1 extra South inserts cost 20/day would solve physical in stress? But is it added resource. Proposal2 no. Proposal4 no. Board no.
- Board/server down 08:30 with East 4 available. Existing board unavailable; proposal3 same server/network fails common-mode. Proposal2 demand signal/ack? Does it depend on board? It says adds demand signal and acknowledgment between South and procurement before 09:00, dispatch confirmation before 10. Not explicitly independent of board. Could be via primary board? Need unknown. If it relies on board/server, fails in board outage. If independent channel, maybe works. Need clarify. Proposal4 independent local verified phone/printed dispatch form, but monthly practice, restoration 3h from outage detection 08:30 -> 11:30, after 10 cutoff; no earlier activation tested. So not timely in stress unless activation before 10? 3h means cannot dispatch by 10. Also policy quality release; no personal resources. It may preserve fallback but not same-day stress. Existing board down means procurement? Demand signal? Need route. Could East dispatch by 10 if manual independent form activated quickly; but tested 3h too late. No tested earlier activation. Also if procurement sees yesterday? Need demand signal. Proposal4 maybe dispatch form only, not demand signal? "preserves a local verified phone/printed dispatch form independent of the board server and network" likely fallback for dispatch, but not necessarily procurement demand. Need say unclear.

Proposal assessments:\
P1 extra 8 inserts at South + second planner. Cost 20 + staffing (unspecified). Ordinary: adds material and capacity/planning; South can do 4 without East? Eight extra inserts at South, plus second planner trained ahead. It may fill ordinary South jobs even if East routed North. But confounded: adds inserts and staff; not structural coordination. Cost high. Also does not fix procurement misallocation; East 4 still unused at North, plus 8 South may be overcapacity. Stress East loss: extra South inserts cover 4 South jobs; North existing cover North. It addresses physical shortfall but at cost/resource addition. Board outage: independent? If local stock/planner, maybe; but quality release and dispatch? South has local inserts, planner can schedule ahead? Need not depend board; but unknown. It doesn't solve East allocation in normal; merely masks. Also second planner could be trained schedule ahead but policy release by specialist remains; no permission change. Maybe if South planner requires confirmation insert arrival, extra on-site inserts means confirmation? It knows stock? South knows zero currently; after installation knows stock. Can schedule. But no demand signal to procurement; still East unused North. P1 is not minimal; adds resource/capability.\
P2 demand signal/ack South->procurement before 09, dispatch confirmation before 10, cost 1, no added inserts/staff/capacity. Ordinary: if owner can route East allocation to South based demand, East 4 can go South; North uses 4 existing; both 4 jobs filled. Need quality releases. It aligns rule. This is structural change: missing second-order requirement/demand signal and feedback. Need dispatch confirmation before 10. But there is a subtle issue: East has 4/day; North already has 4 physical; South needs 4. Procurement currently orders 4 to North. With signal, procurement can route all 4 East to South, North uses its 4. Fits exactly. No N-S sharing. Transport 2h, dispatch by 10, arrival 12; South planner schedules after confirmation arrival? Wait South planner schedules only after confirmation of insert arrival. If dispatch confirmation sent before 10, not arrival confirmation. It says "South planner will schedule jobs only after confirmation of insert arrival; procurement will not receive a signal from planner until a job is scheduled." Proposal2 adds demand signal and ack between South/procurement before 09, dispatch confirmation back before 10. Does that change South planner's gate? It still schedules only after confirmation of insert arrival. Arrival after 2h, e.g., 12, then schedule jobs. Is same-day machine shift possible after 12? 8 shifts possible daily, not specified shift times; one shift per job, maybe can schedule later. Need not infer. But "South planner will schedule jobs only after confirmation of insert arrival" remains. Proposal2 doesn't remove that gate. It gives demand before 09 and dispatch confirmation, but South scheduling occurs after arrival confirmation. The scenario says South jobs go unfilled ordinary because procurement sends to North; if proposal2 routes to South, arrival by 12 and then schedule. Could complete same day if shifts after arrival available. But not explicit. Need note uncertainty: whether arrival confirmation before shift and enough time. Proposal2 does not directly address South's scheduling gate; but if inserts arrive, gate satisfied. The key is East dispatch by 10. Need procurement know demand before 09. It can choose owner? "owner may approve new procurement routing rules within existing East contract" so authorized. But who "owner"? We can say conditional on legitimate owner approving and procurement using signal. Also acknowledgment before 09 and dispatch confirmation before 10. No added resource. Good.\
Stress East loss: P2 cannot create inserts; South unfilled; North can fill 4 from existing. It may avoid false? No. Physical shortfall.\
Stress board down: P2 may or may not work depending channel common-mode. Not specified. If signal/ack uses board server/network, fails; if independent, possible. Must be clarified. Cost 1. No tested activation independent.\
P3 dashboard cost 1 same server/network, refreshed 12. Ordinary: data already perfect at 12 on existing board; second read-only dashboard duplicates data, no new action mapping to procurement, too late for 10 cutoff. It adds attention/read-only display, no demand signal or routing. Likely no effect. Stress East loss: no; board down common-mode fails; can't add material. Not minimal. Also same server/network common-mode dependency. P3 is "more data volume/dashboard" not structural.\
P4 independent fallback dispatch form. Ordinary: no change if board works; could be redundant. Cost not stated; monthly practice low readiness; 3h restoration from 08:30 -> 11:30 misses 10. No tested earlier activation. Does not address procurement demand signal or routing; perhaps preserves dispatch communication only. Policy quality release preserved. Stress board down: independent channel may eventually restore but too late for same-day East dispatch; if demand already known and form pre-verified? But no tested earlier. Could maybe if activated before 08:30? No. Not enough. Stress East loss no material. It is a fallback alternative for communication availability, not supply. Need include as independent fallback, but not sufficient in current readiness.\
Unchanged baseline: ordinary fails South 4, leaves 4 at North; East supply underused. Stress East loss: North 4 fills North, South 0; board down: even if East supply, procurement lacks current demand/stock? Actually board down; procurement still yesterday counts; likely sends to North; South unfilled. If manual fallback too slow. Success metrics can misleading: "100% message delivery to primary board normal" may be true while South unfilled; "all planned jobs released on time" excludes unplanned jobs and doesn't differentiate legitimate unplanned. Need use realized filled jobs by site, inserts used/delivered, time, leftover, unmet demand, false/missed dispatch, recovery, quality releases, cost, adverse outliers, distribution. Baseline and comparator matched.

Candidate limiting functions:

- Ordinary: coordination/informational: missing demand/intention from South to procurement before allocation cutoff; missing feedback from planned/scheduled jobs; procurement mapping uses lagged output rather than current stock/demand; South scheduling admission gate waits arrival confirmation; circular no signal until schedule. Also physical? No, total inserts 4 East + 4 North = 8, jobs 8, capacity. Feasible upper bound: 8 jobs if route East 4 to South and North uses stock. No N-S sharing needed. So info/route failure, not physical.
- Existing board perfect stock at 12 not usable for 10 cutoff; timing/operative non-use. Not data quality.
- Access/authority: owner can approve new routing rules within East contract; quality specialist release unchanged. No permission for planner to release. Need not infer owner is procurement; but host says owner may approve. We can condition.
- Stress East loss: physical shortfall South (no inserts, no sharing agreement). Even perfect info cannot fill South 4. Information can at best allocate existing North to North and avoid misrouting? East none; no. So limiting is physical access/contract boundary; N-S sharing absent. If owner could approve N-S sharing? Brief says no agreement; owner may approve new procurement routing rules within existing East contract, not N-S sharing. So cannot assume.
- Stress board down: common-mode availability of board; but East 4 available. Need demand signal independent and timely; existing board down prevents stock data at 12? Board down 08:30; current stock records at 12 unavailable? It says board/server goes down at 08:30. Existing board unavailable. Procurement still lagged counts. South demand known locally. Need independent demand/ack before 09 and dispatch before 10. P2 unknown independence. P4 independent but 3h activation. So limiting function is timely independent communication/fallback readiness, not material. Could also quality release if independent? Unknown. If demand already known? South knows own 4 requests and zero inserts. It could call procurement before 09 if phone/form independent. But P2 is not specified independent. P4 only dispatch form and monthly practice, restoration 3h from 08:30. No earlier tested. So board-down stress likely unresolved under current evidence. Need not claim impossible; alternative if P2 independent and activation <1.5h could work. But evidence absent.

Minimum representation: Need table. Let's design compact but adequate. Fields maybe columns: ID/relationship/context; input class; operative mapping/decision; reachability/timing; dependencies/failure domain; boundary/authority; observed effect/evidence/unknown. We'll include 8-10 rows. Could be lengthy but desired 5. Need standalone.

Need distinguish observations vs hypotheses. Observations from brief: stock, capacities, rules, proposals, reported success metrics. Hypotheses: P2 would fix ordinary if adopted and independent; P1 masks; P3 no effect; P4 too slow. Mark.

Need "legitimate host constraints": no N-S sharing; East contract allocation as owner chooses; owner may approve routing rules; quality specialist authority; no planner release without specialist; no personal resources; policy; no actual changes. Also not infer authority to compel planners, etc.

Need "feasible comparison plan with baseline, observable outcomes, cost and confound accounting, conditional gate, falsification/narrow." Need propose bounded next test in model/tabletop? No actual trial needed. Since brief says no actual trial needed but require plan. Could be simulated or authorized host experiment? We can say tabletop/records simulation with matched scenarios, not implementation. Need include baseline unchanged, P2 vs P1/P3/P4? Could propose comparison plan. Need ensure cost/confound accounting. Maybe a 2x2: ordinary vs East-loss vs board-outage; unchanged, P2, P1, P3, P4. But P1 cost 20+staff, P2 1, P3 1, P4 unspecified + monthly practice. Need account P1 adds 8 inserts+second planner; P2 no capacity; P3 read-only dashboard; P4 independent fallback but readiness. Confounds: P1 changes material/staff, P2 changes communication/routing, P3 duplicates data same common mode, P4 adds independent channel/readiness. Need match jobs (4 each), stock (North 4, East 4, South 0), capacity 8 shifts, release availability, transport cutoff. For ordinary, measure filled jobs by site, inserts delivered/used/leftover, dispatch by 10, schedule time, unmet demand, cost. For East loss, same with East 0, North 4. For board outage, East 4, board down 08:30, measure independent signal/activation time and dispatch before 10. Need maybe full horizon day and recovery. Conditional gate: P2 can proceed only if (a) legitimate owner approves routing within East contract; (b) South demand/ack reaches procurement before 09 and dispatch confirmation before 10 without relying solely on board/server for board-outage branch; (c) quality releases available by needed time and South can schedule after arrival confirmation and complete same day; (d) no added inserts/staff/capacity; cost ≤1. If ordinary filled South increases from 0 to 4 while North remains 4, East 4 used, leftovers drop, without unaccounted resources. If not, narrow. For board outage, if P2 lacks independence or activation too late, hypothesis narrowed to normal-only; P4 must demonstrate activation before 10 (e.g., <=1.5h from 08:30? Actually 08:30 to 10:00 is 1.5h) and demand/ack path. Bench test showed 3h; no earlier. Need state threshold. Conditional gate for stress? Could say no claim of board-outage success unless independent path activation + demand signal + dispatch confirmation before 10; current evidence does not support. East loss gate physical: P2 cannot pass; only P1 with added inserts could. Falsification: if under matched ordinary P2 with approved rule still South unfilled or East unused/North excess; if procurement can't use signal; if release/scheduling prevents same-day; if benefit disappears when controlling staff/inserts; if board outage fails; if success metric only message delivery not realized jobs; if P1 gain attributable solely to extra inserts/staff. Narrow: P2 may only fix ordinary normal-board, not stress; P4 may only restore after cutoff; P3 no effect. Need mention null/adverse valid.

Spec critique: Need critique of Portable Specification v0.1. It provides useful grammar but ambiguities:

- "Capability gate" and "structural intelligence" definitions are abstract; no explicit decision rule for selecting "candidate limiting function" or priority when multiple coexisting failures (ordinary info vs stress physical vs board outage). Need clarity on how to combine contexts and trade-off costs.
- "Informatic skeleton" vs representation: need minimal sufficiency criteria; table fields may be too many; no explicit method for marking unknown/confidence/provenance; no schema. But spec says simplest adequate. Need critique that it doesn't prescribe how to distinguish "represented" vs "operative" beyond prose; needs interface/owner mapping.
- "Effect/evidence" requires observed actual action, but test brief provides no actual trial; method must accept hypothetical/tabletop and clearly mark unvalidated. Spec mentions hypothesis/observation distinction, but no template for counterfactual.
- Success metrics: spec warns proxy; but no explicit requirement to disaggregate unplanned legitimate jobs; need clarification.
- "Host owner" and authority: spec says no permissions granted but how to represent owner approval condition? Need explicit conditional authorization gate.
- "Physical/access/timing ceilings" vs info fix: spec says state physical insufficient; good.
- "Common-mode dependency" and fallback readiness: spec mentions common modes and independent fallback but no required activation-time/readiness metric. Need include.
- "Capability transitions" may imply sequence; spec says not ladder, but terminology can be misread. Need clarify no maturity ranking; our scenario shows local observation/direct sharing etc not strictly ordered.
- "Structural Meta-Information" boundary: ordinary message metadata vs SMI; in scenario dispatch confirmation is SMI? Need clarify when a message functions as SMI vs secondary info; the rule mapping demand to routing is SMI, message content is secondary/primary. Could be ambiguous.
- "No universal data schema" but required table fields; okay. Need maybe interface ambiguity: "owner" unspecified; "procurement controller" vs "owner" authority; "release" timing; "confirmation of insert arrival" vs "dispatch confirmation"; "same-day work" shifts. Need clarification.
- Fundamental problems? Not fundamental; transfer meaningful but partial. Need verdict: partial/functional? Let's decide. The method meaningfully transfers? It helps diagnose info/coordination vs resource; maps ordinary missing demand/feedback/timing; distinguishes P1 resource addition, P2 structural, P3 data duplication, P4 fallback readiness; stress physical/common-mode. It has partial transfer because spec abstract and some ambiguities, but core method works. "functional" maybe? Template options: no meaningful transfer / partial / functional / strong. Need choose. I think "partial" or "functional"? We must justify. The method is usable to diagnose and design comparison; not empirically validated; some ambiguity. "Functional" means meaningful and usable with caveats? "Partial" means some elements transfer but gaps. We can say partial-to-functional? Need one. The prompt asks state whether method meaningfully transfers. I'd say "partial" because the core diagnostic transfers, but specification lacks explicit rules for multiple stress contexts, authority/owner interfaces, fallback activation readiness, and success metric disaggregation; cannot claim strong. But maybe "functional" because it meaningfully structures. Need align with template: "Transfer verdict: no meaningful transfer / partial / functional / strong". Choose partial. Reasons: core grammar and diagnostic procedure transferred to identify bottleneck and compare, but v0.1 is abstract; no empirical validation; interface ambiguities. Good.

Need include "declared assumptions and limitations" in section 1. Declare: fiction; no external data; no implementation; assume quality releases can be obtained in ordinary unless stated? Better not assume, mark unknown. But for feasibility upper bound need condition. We can state assumption for comparator: releases and operator/machine availability as stated; any release timing unknown and treated as condition. Assume "owner" is legitimate authority described; not equate procurement controller. Assume transport 2h and dispatch by 10; arrival at 12. Assume daily shift scheduling can accommodate post-noon arrival? Unknown; don't assume. We can state if same-day work requires arrival before shift start, P2 may fail; need clarification. The brief says "eight shifts of possible machine time daily" not shift times; so unknown. Need explicit cannot infer.

Need maybe compute feasibility upper bound:\
Total inserts available ordinary = North 4 + East 4 = 8; total jobs 8; capacity each site 8 shifts >4; no other bottleneck. East contract allows either site. So physical upper bound 8 jobs if East routed South and North uses own stock. No N-S sharing needed. Thus ordinary shortfall is not physical; coordination/routing. But quality releases unknown; if absent, bound lower. If releases available, feasible. Need mention "released job does not guarantee available inputs" and South waits arrival. Good.\
Stress East loss: total inserts = North 4; jobs 8; no N-S agreement; East 0. Max feasible North 4 (if releases) and South 0; total 4. If N-S sharing were allowed, still total 4 so max 4; South could get some but no total gain. No info fix increases total. Actually total inserts 4, max 4 jobs. North has 4 inserts, can do 4 North. If allocate to South, North unfilled; total remains 4. No sharing anyway. So physical ceiling 4. Proposal1 adds 8 South -> total 12? In stress East 0, North 4 + South 8 =12 for 8 jobs; yes fills both. Cost 20. P2 no.\
Stress board down: total inserts 8 if East available. Physical feasible 8; but board unavailable. If independent demand/ack before 09 and dispatch by 10, could route East to South. Existing board down means stock records at 12 unavailable; but South knows zero, North knows stock and all 8? North knows all 8 requests; procurement sees yesterday. Need demand signal from South. If P2 independent, possible. If not, no. P4 too slow. Also if board down at 08:30, existing board might have stock records? It says board/server goes down at 08:30 while East still has 4. Perfect current stock records at 12 in ordinary; in outage not. Need demand signal. Good.

Need table maybe include "nominal vs effective":

- Nominal board link exists, perfect data at 12, but not effective for 10 cutoff and procurement doesn't see it.
- Nominal East supply exists, but routed North by lagged counts; not effective South.
- Nominal South planner exists, but admission gate after arrival and no demand signal; not effective before cutoff.
- Nominal quality release exists; unknown effective.
- Nominal N-S? no agreement; not executable.
- Success metrics nominal but ineffective due no unplanned differentiation.

Need include ownership constraints: East allocation owner chooses, owner may approve routing rules; no N-S sharing; quality specialist owns release; no personal resources; no planner release. Procurement controller's mapping is local rule rational? It orders based yesterday fulfilled; each local rule rational but joint idle. Good mention.

Need maybe "candidate limiting functions" with classification:

1. Missing/usable demand observation to procurement before allocation cutoff (secondary information: South intended jobs and zero stock).
2. Incorrect mapping/routing rule: historical fulfilled counts -> East allocation; ignores current stock/demand and owner allocation flexibility.
3. Missing feedback/ack from South planner to procurement before decision; circular wait (schedule requires arrival; procurement signal requires schedule).
4. Timing/latency of board: current stock at 12 > 10 cutoff; board not connected to procurement's decision. Not data error.
5. Common-mode availability in board outage; need independent fallback with tested activation readiness.
6. Physical supply in East-loss; no N-S sharing; info cannot fix.
7. Quality release/authority and scheduling after arrival confirmation: potential gate, unknown; policy preserves specialist authority.
8. Attention/cost? Dashboard may add attention but no mapping.
9. P1 adds resources and planner; confound.

Need "distinguish explanations":

- Data quality explanation: contradicted by perfect current stock at 12 and no data errors; not primary ordinary.
- Resource shortage: contradicted ordinary by total 8 inserts for 8 jobs and capacity; primary in East-loss.
- Authority/permission: no permission for planner release; but ordinary bottleneck can be solved within existing owner routing and specialist release; not need change release authority. Unknown if releases late.
- Technology/board capacity: board accessible and perfect; dashboard same server not needed; common-mode in outage.
- Procurement irrationality: local rule based yesterday counts; can be rational but misaligned; not blame.
- South planner stubbornness: waits arrival confirmation; local rule rational; no signal until schedule; coupled with procurement.
- P2 no capacity increase; if fails, could be physical/timing/release, not proof coordination absent. Need matched.

Need "legitimate host constraints": cannot assume N-S sharing; cannot compel personal resources; no planner release without specialist; owner approval needed for routing; East contract only; quality authority. Also no auto authority. Good.

Need "what cannot be inferred": actual quality release timings/availability; exact shift times and whether post-12 arrival permits same-day job; who the "owner" is and whether procurement controller is authorized to change routing; whether P2 channel independent of board/server; actual cost of P1 second planner; P4 cost and readiness beyond monthly practice; whether all eight requests are legitimate/released; whether unplanned legitimate jobs exist; actual counterfactual performance; real-world empirical validation; whether procurement could already access board (it "sees only yesterday's fulfilled jobs" so no); whether transport can depart before 10 after signal; whether South can schedule after arrival; whether North can process all 8? North only has 4 requests; but knows all 8; no sharing agreement. Good.

Need "bounded next test/response" plan. We can propose tabletop/record replay (not real changes) with scenarios and comparators. Need baseline, outcomes, cost, confound, gate, falsification. Include no actual trial. Maybe define a test matrix:\
Rows contexts: ordinary; East loss; board outage. Columns: B0 unchanged; P2 demand/ack; P3 dashboard; P4 independent fallback; P1 resource addition (only for confound). But P1 high cost; include as upper-bound resource comparator, not preferred. Use same 4+4 jobs, stock, capacity, release availability, transport cutoff. For each, record:

- filled jobs North/South (0-4), total
- East inserts dispatched to site, used, leftover; North stock used/left
- dispatch departure ≤10; arrival time; schedule start/completion; released jobs; unmet legitimate jobs
- messages/acks delivered but distinguish from action; false dispatch/missed demand
- outage restoration/activation time; board availability
- cost stock-units/day: B0 0, P2 1, P3 1, P4 TBD + practice, P1 20+staff. Confound: P1 adds 8 inserts+planner; P3 duplicates data same common mode; P4 independent channel with low readiness; P2 structural only if no capacity. Match release availability and shift schedule.
- Gate: before claiming P2, host owner approves routing rule; South demand signal reaches procurement before 09; dispatch confirmation before 10; no added inserts/staff/machine; quality releases by schedule; South completes 4 ordinary; North completes 4; East 4 used; no unaccounted resources. For board-outage branch, independent channel activation + signal before 09 and dispatch before 10 without board; current P4 3h fails threshold; P2 independence unknown. For East-loss branch, physical gate: no info-only proposal can fill South; only added material (P1) can, but not minimal.
- Falsification: P2 ordinary fails to increase South completed jobs or leaves East unused/North excess under matched resources; or benefit only when extra inserts/staff; or board-down channel not independent/timely; or releases/shift timing prevent; or success metrics only message delivery/planned jobs and unplanned legitimate jobs excluded; or P4 cannot activate before 10; or P3 no effect. Narrow: P2 normal-board ordinary only; P4 recovery after cutoff; P1 resource fix but confounded; board-down/East-loss unresolved.\
  Need mention "conditional gate" perhaps a decision: Do not adopt P2 as stress-capable until independent channel and activation time demonstrated; do not adopt P1 for ordinary coordination because cost/confound; P3 not warranted. Good.

Need response in template sections 1-6. Use Markdown. Need standalone record. No external. Good.

Need maybe mention "hashes"? Not necessary. Scope includes files. Could say read only supplied four files. No external data. Good.

Need be careful not to claim actual implementation. Use "would", "hypothesis". Good.

Need include "observations distinguished from hypotheses" explicitly. In section 2, after table, list O vs H. Good.

Let's craft with moderate detail. Desired oververbosity 5; but task complex, answer likely long. Need not too massive but cover all. We'll produce thorough.

Let's outline final:

# Independent evaluator response

1. Scope, assumptions, limitations

- Scope: BTT-001 fictional; apply SI v0.1; no external; no implementation.
- Assumptions: owner legitimate; East allocation can be changed if approved; quality release not assumed; shift timing unknown; P2 independence unknown; etc.

2. Applied method and representation

- Function/comparator: ordinary desired 8 jobs? Actually 4 each filled; stress same.
- Feasibility upper bound ordinary: 8 inserts total, 8 jobs, capacity; info/routing.
- Table relationships.\
  Let's create table columns: ID/relationship; input class/content; operative mapping; reachability/timing; deps/failure; boundary/authority; effect/evidence/unknown. Use 9 rows. Need not include all fields exactly but enough. Maybe table is wide; markdown okay.\
  Rows:\
  R1 Job requests -> site planners (4+4): secondary demand/intention; known to sites; North knows all 8; reachability local; no cross-site sharing; effect requests exist.\
  R2 Stock observations -> North/South planner: primary; North 4, South 0; South knows zero; board stock at 12; too late; effect.\
  R3 Quality release -> execution: secondary constraint/permission; unknown timing; quality specialist authority; no planner release; effect unknown.\
  R4 East supply/allocation -> site: material plus contract; 4/day; transport 2h; depart ≤10; owner chooses site; procurement currently orders North from yesterday; effect ordinary unused North.\
  R5 Procurement mapping: yesterday fulfilled counts -> order North; primary lagged; only yesterday; no current demand/stock; no feedback until schedule; mapping historical; effect orders 4 North.\
  R6 South planner admission: insert arrival confirmation -> schedule; gate; no signal to procurement until scheduled; circular; effect no schedule/no signal.\
  R7 Board: stock at 12/EOD counts -> authorised planners; primary/secondary; perfect but timing after cutoff; procurement doesn't see; no data errors; effect not operative for allocation.\
  R8 N-S sharing: absent; no agreement; material not movable; boundary; effect cannot use North stock for South.\
  R9 Capacity/operator: 8 shifts each, one operator, consumables; sufficient; not limiting ordinary.\
  R10 Reporting: message delivery + planned releases; proxy; no unplanned differentiation; effect misleading.\
  Maybe R11 P2/P3/P4 channels? Could include proposal relationships separately in assessment, not table.
- Nominal vs effective: board nominal data but not operative; East supply nominal but misrouted; South planner nominal but circular; quality release unknown; success metric nominal.

3. Findings/comparisons/uncertainties/constraints

- Limiting functions ordinary, stress, explanations, proposals P1-P4, constraints.\
  Could use table for proposals: Proposal; ordinary; East loss; board outage; cost/confound; conclusion. Nice. Need include.\
  Proposal table columns: Proposal, ordinary effect hypothesis, stress effects, cost/confound, assessment. Rows P0 baseline, P1, P2, P3, P4. This is good.\
  Need mention P2 conditional. P1 ordinary masks. P3 no. P4 fallback but slow. P0 baseline.
- Uncertainties and cannot infer.

4. Bounded next test

- test matrix and outcomes, costs, confounds, gate, falsification.

5. Spec critique

- list.

6. Transfer verdict partial.

Need maybe include "what is known/unknown" early. Good.

Let's ensure no overclaim "P2 would fill" use "can fill if conditions". "Expected service cost 1" from brief; P1 cost 20 stock-units/day plus second planner cost unspecified. P3 1. P4 cost not stated. Good.

Need "conditional gate" explicit: "Gate G: P2 may be accepted as ordinary-coordination improvement only if owner-approved routing exists, demand/ack before 09, dispatch confirmation before 10, quality releases and same-day shift availability, and matched run shows South completed +4 with no added inserts/staff/capacity and East used. Stress gate: board-outage requires independent channel activation and ack before 09 without board; current evidence fails (P4 3h; P2 independence unknown). East-loss gate is physical; information-only proposals excluded; P1 only with added material, not a structural test."

Need "confound accounting": P1 adds 8 inserts and second planner; any gain not attributable to SMI. P2 adds communication only; if cost 1 and no capacity. P3 duplicates same data/common mode. P4 adds independent channel but readiness practice monthly; cost unknown. Baseline 0. Need match jobs, stock, capacity, release, time. Good.

Need "success metrics": not message delivery/planned release alone; measure realized filled jobs by site and unplanned legitimate jobs. Mention manufacturer's reported success can be true and irrelevant. Need "no record differentiates unplanned legitimate jobs" means planned jobs released metric may exclude South unplanned? South jobs are requests maybe unplanned? It says all planned jobs released on time; no record differentiates unplanned legitimate jobs. So could hide unfilled legitimate requests. Use filled legitimate requests, not planned.

Need spec critique: maybe mention "Section 7 output object asks for 'matched evaluation plan/results' but template asks no actual trial; acceptable if plan only and marked unvalidated." Good.

Need "fundamental problems" — not fundamental; v0.1 candidate. Need "interface ambiguity" — owner vs procurement; dispatch confirmation vs arrival confirmation; P2 channel independence. Good.

Let's write final answer. Ensure section headings match template. Use "Observations (O)" and "Hypotheses (H)". Good. Need not mention hashes. Good.

Let's draft final in final.