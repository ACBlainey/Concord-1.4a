"""Concord artificial life geographic renewal and local information exchange v0.45.0. Standard library only."""
from dataclasses import dataclass, asdict, field
import random

VERSION = "0.45.0"
TYPES = ("independent", "sharing", "reciprocal")
TREATMENTS = ("independent", "sharing", "mixed", "reciprocal", "mixed_reciprocal")


@dataclass(frozen=True)
class Config:
    width: int = 40
    height: int = 28
    initial_population: int = 60
    initial_energy: int = 14
    max_energy: int = 40
    metabolism: int = 2
    food_capacity: int = 8
    intake: int = 4
    renewal_amplitude_pct: int = 100 # physical renewal probability multiplier, 0–100
    regrowth: float = 0.16
    season_length: int = 0  # zero disables seasons
    season_high: float = 0.28
    season_low: float = 0.04
    season_offset: int = 0
    seasonal_ecology: str = "none" # none, moderate, severe
    shock_start: int = 150  # number of completed ticks before shock
    shock_duration: int = 0
    shock_regrowth: float = 0.04
    variable_winter: bool = False # balanced, seed-permuted interannual severity
    risk_sensitive_forecast: bool = False # retain two complete winter gaps
    experiential_forecast: bool = False # previous complete winter harvest/exposure
    expansion_reserve: str = "none" # none, fixed, requested
    split_reserve_accounting: bool = False # align continuity and development targets
    feasible_expansion_requests: bool = False # withhold physically impossible new requests
    deferred_development: bool = False # bounded memory of one structurally blocked development requirement
    reserve_target_allocation: bool = False # graduated aggregate stock target
    reserve_aware_breeding: bool = False # aggregate three-tick strategic buffer
    seasonal_breeding: bool = False # early summer only
    anticipatory_preservation: bool = False # late summer allocation
    birth_threshold: int = 24
    birth_probability: float = 0.10
    max_age: int = 100
    strategy: str = "independent" 
    share_amount: int = 4
    share_cost: int = 1
    donor_reserve: int = 18
    recipient_threshold: int = 8
    storage_mode: str = "private"  # private, inherited, pooled
    contribution_pct: int = 0  # hybrid only: allocation of new deposits
    reserve_policy: str = "reactive"  # reactive, fixed, seasonal
    protected_per_person: int = 10
    landscape: str = "uniform" # uniform, fixed, shifting
    patch_width: int = 5
    patch_height: int = 7
    patch_period: int = 50
    information_mode: str = "random"  # random, personal, truthful, sham
    planning: bool = False
    forward_evaluation: bool = False
    regional_objectives: bool = False
    regional_learning: bool = False
    report_kind: str = "cell"
    report_distortion: str = "none"
    calibration: str = "none"
    coordination: str = "none"
    persistent_agreements: bool = False
    coordination_cost: int = 1
    message_cost_interval: int = 1
    opportunity_ecology: str = "none"
    opportunity_policy: str = "local"
    mobilisation: str = "none" # none, alert, joint
    alert_cadence: int = 1
    opportunity_lifetime: int = 6
    preservation: str = "none" # none, raw, preserved
    reserve_rotation: str = "none" # none, continuous, expiry
    seasonal_ordinary_preservation: bool = False # late-summer processing gate
    ordinary_preservation: bool = False # process ordinary food locally
    preservation_capacity: int = 12 # private inventory capacity
    preservation_extension: int = 24 # additional usable ticks
    preservation_surcharge: int = 0 # dissipative energy per successful deposit
    infrastructure: str = "legacy" # legacy, private, shared
    message_cost: int = 0
    memory_capacity: int = 24
    memory_ttl: int = 6
    message_range: int = 4
    message_period: int = 5
    storage_capacity: int = 0  # zero disables store, preserving Version 004
    deposit_threshold: int = 24
    withdraw_threshold: int = 8
    storage_rate: int = 4
    storage_deposit_cost: int = 1
    storage_withdraw_cost: int = 1

    def __post_init__(self):
        if type(self.renewal_amplitude_pct) is not int or not 0<=self.renewal_amplitude_pct<=100:
            raise ValueError("renewal amplitude must be integer percentage 0–100")
        for name in ("width", "height", "initial_population", "initial_energy",
                     "max_energy", "metabolism", "food_capacity", "intake",
                     "birth_threshold", "max_age", "share_amount", "share_cost", "donor_reserve", "recipient_threshold", "shock_start", "shock_duration", "storage_capacity", "deposit_threshold", "withdraw_threshold", "storage_rate", "storage_deposit_cost", "storage_withdraw_cost", "season_length", "season_offset", "protected_per_person", "contribution_pct", "coordination_cost", "message_cost_interval", "message_cost", "memory_capacity", "memory_ttl", "message_range", "message_period", "patch_width", "patch_height", "patch_period"):
            if type(getattr(self, name)) is not int:
                raise ValueError(f"{name} must be an integer")
        if min(self.width, self.height) < 2:
            raise ValueError("world dimensions must be at least 2")
        if not 0 <= self.initial_population <= self.width * self.height:
            raise ValueError("initial_population exceeds world capacity or is negative")
        if not 0 < self.initial_energy <= self.max_energy:
            raise ValueError("require 0 < initial_energy <= max_energy")
        if not 0 < self.metabolism or self.intake < 0 or self.food_capacity < 0:
            raise ValueError("invalid metabolism, intake or food capacity")
        if not 2 <= self.birth_threshold <= self.max_energy or self.max_age < 1:
            raise ValueError("invalid birth threshold or max age")
        if self.season_length < 0 or self.season_offset < 0:
            raise ValueError("season length and offset must be nonnegative")
        if (self.season_length and self.shock_duration) or (not self.season_length and self.season_offset):
            raise ValueError("season and shock schedules are mutually exclusive in Version 007")
        if self.season_length and self.season_offset >= 2*self.season_length:
            raise ValueError("season_offset must be smaller than the cycle")
        if not 0 <= self.season_low <= self.season_high <= 1:
            raise ValueError("invalid season rates")
        if self.shock_start < 0 or self.shock_duration < 0:
            raise ValueError("shock start and duration must be nonnegative")
        if not all(0 <= p <= 1 for p in (self.regrowth, self.shock_regrowth, self.birth_probability)):
            raise ValueError("probabilities must be in [0,1]")
        if type(self.seasonal_breeding) is not bool or type(self.anticipatory_preservation) is not bool:
            raise ValueError("seasonal policies must be boolean")
        if (self.seasonal_breeding or self.anticipatory_preservation) and self.seasonal_ecology=="none":
            raise ValueError("seasonal policies require the seasonal ecology")
        if self.anticipatory_preservation and self.preservation!="preserved":
            raise ValueError("anticipatory preservation requires preserved food")
        if type(self.variable_winter) is not bool or (self.variable_winter and self.seasonal_ecology!="moderate"):
            raise ValueError("variable winter requires moderate seasonal ecology")
        if self.seasonal_ecology not in ("none","moderate","severe"):
            raise ValueError("invalid seasonal ecology")
        if self.seasonal_ecology!="none":
            expect=(.12,.04) if self.seasonal_ecology=="moderate" else (.16,0)
            if (self.season_length,self.season_offset,self.season_high,self.season_low,self.regrowth)!=(40,0,*expect,.08) or self.opportunity_ecology!="concentrated" or self.landscape!="fixed":
                raise ValueError("seasonal ecology requires fixed matched protocol")
        if self.landscape not in ("uniform","fixed","shifting") or min(self.patch_width,self.patch_height,self.patch_period)<1:
            raise ValueError("invalid landscape")
        if self.landscape!="uniform":
            if self.width%self.patch_width or self.height%self.patch_height or (self.width//self.patch_width)*(self.height//self.patch_height)%2:
                raise ValueError("equal-area checkerboard needs whole tiles and an even tile count")
            if (self.season_length and self.seasonal_ecology=="none") or self.shock_duration or max(self.regrowth,self.season_high if self.season_length else 0)*1.75>1:
                raise ValueError("patch experiment requires constant valid base renewal")
        if self.information_mode not in ("random","personal","truthful","sham"):
            raise ValueError("invalid information mode")
        if self.regional_objectives and not self.forward_evaluation:
            raise ValueError("regional objectives require forward evaluation")
        if self.forward_evaluation and not self.planning:
            raise ValueError("forward evaluation requires planning")
        if self.report_distortion not in ("none","noise","inflate","deflate","mixed") or (self.report_distortion!="none" and self.information_mode!="truthful"):
            raise ValueError("invalid report distortion")
        if self.coordination not in ("none","handshake","sectors") or (self.coordination!="none" and not self.regional_objectives):
            raise ValueError("invalid coordination")
        if type(self.persistent_agreements) is not bool or (self.persistent_agreements and self.coordination!="sectors"):
            raise ValueError("persistent agreements require sectors")
        if self.coordination_cost<0 or self.coordination_cost>1:raise ValueError("invalid negotiation cost")
        if self.message_cost_interval<1:raise ValueError("invalid billing interval")
        if type(self.risk_sensitive_forecast) is not bool or (self.risk_sensitive_forecast and not self.experiential_forecast):
            raise ValueError("risk-sensitive forecast requires experiential forecast")
        if type(self.experiential_forecast) is not bool or (self.experiential_forecast and not self.reserve_target_allocation):
            raise ValueError("experiential forecast requires reserve target allocation")
        if type(self.deferred_development) is not bool or (self.deferred_development and not self.feasible_expansion_requests):
            raise ValueError("deferred development requires feasibility-aware requests")
        if type(self.feasible_expansion_requests) is not bool or (self.feasible_expansion_requests and not self.split_reserve_accounting):
            raise ValueError("feasibility-aware requests require split accounting")
        if type(self.split_reserve_accounting) is not bool or (self.split_reserve_accounting and self.expansion_reserve!="requested"):
            raise ValueError("split accounting requires requested expansion")
        if self.expansion_reserve not in ("none","fixed","requested") or (self.expansion_reserve!="none" and not (self.reserve_target_allocation and self.reserve_aware_breeding)):
            raise ValueError("expansion reserve requires both planning rules")
        if type(self.reserve_target_allocation) is not bool or (self.reserve_target_allocation and (not self.ordinary_preservation or self.seasonal_ecology=="none")):
            raise ValueError("reserve targeting requires ordinary preservation and seasonal ecology")
        if type(self.reserve_aware_breeding) is not bool or (self.reserve_aware_breeding and not self.ordinary_preservation):
            raise ValueError("reserve-aware breeding requires ordinary preservation")
        if self.reserve_rotation not in ("none","continuous","expiry") or (self.reserve_rotation!="none" and not self.ordinary_preservation):
            raise ValueError("rotation requires ordinary preservation")
        if type(self.seasonal_ordinary_preservation) is not bool or (self.seasonal_ordinary_preservation and (not self.ordinary_preservation or self.seasonal_ecology=="none")):
            raise ValueError("seasonal ordinary preservation requires seasonal ecology and ordinary preservation")
        if type(self.ordinary_preservation) is not bool or (self.ordinary_preservation and (self.preservation!="preserved" or self.infrastructure!="shared")):
            raise ValueError("ordinary preservation requires shared preserved-food regime")
        if type(self.preservation_capacity) is not int or self.preservation_capacity not in (12,24):
            raise ValueError("unsupported preservation capacity")
        if self.preservation_capacity!=12 and self.preservation!="preserved":
            raise ValueError("capacity requires preserved food")
        if type(self.preservation_extension) is not int or self.preservation_extension not in (24,64):
            raise ValueError("unsupported preservation duration")
        if type(self.preservation_surcharge) is not int or self.preservation_surcharge not in (0,1):
            raise ValueError("unsupported preservation surcharge")
        if (self.preservation_extension!=24 or self.preservation_surcharge) and self.preservation!="preserved":
            raise ValueError("preservation parameters require preserved food")
        if self.infrastructure not in ("legacy","private","shared") or (self.infrastructure!="legacy" and self.preservation!="preserved"):
            raise ValueError("infrastructure requires preserved food")
        if self.preservation not in ("none","raw","preserved") or (self.preservation!="none" and (self.opportunity_ecology!="concentrated" or self.storage_capacity)):
            raise ValueError("preservation requires concentrated resources without legacy reserves")
        if self.mobilisation not in ("none","alert","joint") or type(self.alert_cadence) is not int or self.alert_cadence<1 or type(self.opportunity_lifetime) is not int or not 1<=self.opportunity_lifetime<=12:
            raise ValueError("invalid mobilisation setting")
        if self.mobilisation!="none" and (self.opportunity_ecology!="concentrated" or self.opportunity_policy!="shared"):
            raise ValueError("mobilisation requires concentrated shared ecology")
        if self.opportunity_ecology not in ("none","concentrated","dispersed") or self.opportunity_policy not in ("local","shared","committed"):
            raise ValueError("invalid opportunity mode")
        if self.opportunity_ecology!="none" and ((self.information_mode!="truthful" and not (self.information_mode=="personal" and self.mobilisation=="none" and self.calibration=="none")) or self.coordination!="none" or self.report_distortion!="none" or self.width*self.height<10):
            raise ValueError("opportunity experiment requires faithful reports or personal observation without mobilisation/calibration, no sector agreements and at least ten cells")
        if self.calibration not in ("none","pooled","source") or (self.calibration!="none" and self.report_kind!="region"):
            raise ValueError("invalid calibration")
        if self.report_kind not in ("cell","region") or (self.report_kind=="region" and (not self.regional_learning or self.information_mode not in ("truthful","personal"))):
            raise ValueError("invalid report kind")
        if self.message_cost<0 or min(self.memory_capacity,self.memory_ttl,self.message_range,self.message_period)<1:
            raise ValueError("invalid communication parameters")
        if self.information_mode in ("random","personal") and self.message_cost:
            raise ValueError("message cost without communication")
        if self.strategy not in TREATMENTS:
            raise ValueError("invalid strategy")
        if self.share_amount < 1 or self.share_cost < 0:
            raise ValueError("invalid sharing amount or cost")
        if self.reserve_policy not in ("reactive","fixed","seasonal"):
            raise ValueError("invalid reserve policy")
        if self.protected_per_person < 0:
            raise ValueError("invalid protected reserve")
        if self.reserve_policy != "reactive" and not 0 < self.protected_per_person <= self.storage_capacity:
            raise ValueError("protected reserve must be within enabled capacity")
        if self.reserve_policy == "seasonal" and not self.season_length:
            raise ValueError("seasonal policy requires periodic environment")
        if not 0 <= self.contribution_pct <= 100:
            raise ValueError("invalid contribution rate")
        if self.storage_mode=="hybrid":
            if not self.storage_capacity:
                raise ValueError("hybrid uses enabled storage only")
            if self.storage_capacity*self.contribution_pct%100:
                raise ValueError("hybrid split must yield whole storage capacities")
        elif self.contribution_pct:
            raise ValueError("contributions require hybrid mode")
        if self.storage_mode not in ("private", "inherited", "pooled", "hybrid"):
            raise ValueError("invalid storage mode")
        if (self.storage_capacity < 0 or self.storage_rate < 1 or
                min(self.storage_deposit_cost, self.storage_withdraw_cost) < 0):
            raise ValueError("invalid storage capacity, rate or cost")
        if not 0 < self.withdraw_threshold < self.deposit_threshold <= self.max_energy and self.storage_capacity:
            raise ValueError("require 0 < withdraw threshold < deposit threshold <= body capacity")
        if not 0 <= self.recipient_threshold < self.donor_reserve <= self.max_energy:
            raise ValueError("require 0 <= recipient threshold < donor reserve <= max energy")


@dataclass
class Organism:
    id: int
    x: int
    y: int
    energy: int
    age: int = 0
    strategy: str = "independent"
    # Positive = net energy given to this individual; negative = net received.
    balance: dict = field(default_factory=dict)
    reserve: int = 0
    parent_id: int | None = None
    split_remainder: int = 0
    harvested: int = 0
    collective_contributed: int = 0
    collective_received: int = 0
    direct_received: int = 0
    direct_given: int = 0
    region_entered: bool = False
    region_visited: set = field(default_factory=set)
    region_low_streak: int = 0
    plan: tuple | None = None # target, (food, observation tick, source), regional, start tick
    knowledge: dict = field(default_factory=dict) # cell -> (food, tick, source ID)
    region_samples: dict = field(default_factory=dict) # region -> [(tick, local mean)]
    region_reports: dict = field(default_factory=dict) # region -> (mean, newest tick, count, source)
    inbox: list = field(default_factory=list) # (delivery tick, report or None)
    opportunity_memory: dict = field(default_factory=dict)
    opportunity_inbox: list = field(default_factory=list)
    opportunity_commitment: int | None = None
    opportunity_target: int | None = None
    food_lots: list = field(default_factory=list) # [quantity, harvest tick, natural expiry, effective expiry]
    food_draw: int = 0
    partner: int | None = None
    agreement: int | None = None
    verification: dict = field(default_factory=dict) # (source, region, observation tick) -> (value, checked)
    pooled_residuals: list = field(default_factory=list) # (check tick, residual)
    source_residuals: dict = field(default_factory=dict)
    messages_sent: int = 0
    messages_received: int = 0
    message_energy: int = 0
    remote_choices: int = 0


class World:
    """Hard boundaries, one organism per cell, random sequential activation."""

    def __init__(self, config: Config, seed: int):
        self.c = config
        self.seed = seed
        self._weather_blocks={}
        self.rng = random.Random(seed)
        self.environment_rng = random.Random(f"{seed}:environment")
        self.assignment_rng = random.Random(f"{seed}:assignment")
        self.share_rng = random.Random(f"{seed}:sharing")
        self.message_rng = random.Random(f"{seed}:messages")
        self.distortion_rng = random.Random(f"{seed}:distortion")
        self.reporter_rng=random.Random(f"{seed}:reporter")
        self.reporter_modes={}
        self.pulse_rng=random.Random(f"{seed}:pulse-centers")
        self.site_rng=random.Random(f"{seed}:pulse-sites")
        self.opportunities={};self.pulse_records=[];self.next_site=0
        self.opportunity_input=self.opportunity_recovered=self.opportunity_expired=0
        self.opportunity_actions=self.opportunity_remote_actions=self.opportunity_harvest_actions=0
        self.opportunity_reports_sent=self.opportunity_reports_received=self.opportunity_reports_used=0
        self.opportunity_commitments=self.opportunity_commitment_ends=0
        self.opportunity_multi_site_ticks=self.opportunity_multi_pulse_ticks=0
        self.opportunity_pulse_harvesters={};self.opportunity_site_harvesters={}
        self.opportunity_multi_pulses=0
        self.renewal_attempts=self.renewal_blocked=0
        self.risk_previous_gap=self.risk_checks=self.risk_raised=self.risk_extra_units=0
        self.forecast_observations=self.forecast_harvest=self.forecast_exposure=0
        self.forecast_winter_ticks=self.forecast_winter_harvest=self.forecast_winter_exposure=0
        self.forecast_gap=self.forecast_checks=self.forecast_reduced=self.forecast_avoided_units=0
        self.expansion_pending=False
        self.expansion_requests=self.expansion_fulfilled=self.expansion_lapsed=0
        self.infeasible_issuance_candidates=self.infeasible_requests_issued=self.infeasible_requests_suppressed=0
        self.infeasible_active_checks=self.infeasible_active_extra_units=0
        self.deferred_pending=False
        self.expansion_from_deferred=False
        self.deferred_created=self.deferred_coalesced=self.deferred_reviews=0
        self.deferred_activated=self.deferred_ready=self.deferred_merged=0
        self.deferred_birth_closed=self.deferred_expired=self.deferred_extinct=0
        self.deferred_request_fulfilled=self.deferred_request_lapsed=0
        self.deferred_request_active_checks=self.deferred_request_extra_units=0
        self.expansion_active_checks=self.expansion_extra_net_units=0
        self.target_allocation_checks=self.target_allocation_limited=self.target_allocation_units=0
        self.target_stock_sum=self.target_requirement_sum=0
        self.rotation_units=self.rotation_events=self.rotation_only_cost=self.rotation_remaining_life=0
        self.ordinary_policy_blocked=0
        self.ordinary_deposited=self.ordinary_consumed=self.ordinary_expired=self.ordinary_lost=self.ordinary_cost=self.ordinary_deposits=self.ordinary_eligible=0
        self.preservation_deposited=self.preservation_consumed=self.preservation_expired=0
        self.preservation_lost=self.preservation_cost=self.preservation_deposits=0
        self.preservation_withdrawals=self.preservation_aged_consumed=self.preservation_age_sum=0
        self.preservation_starvation_averted=0
        self.preservation_turns=self.preservation_opportunity_turns=self.preservation_small_harvest=0
        self.preservation_eligible=self.preservation_capacity_bound=self.preservation_affordability_bound=self.preservation_facility_bound=0
        self.preservation_capacity_lost_units=self.preservation_affordability_lost_units=0
        self.preservation_peak_inventory=self.preservation_full_agent_ticks=self.preservation_living_agent_ticks=0
        self.facilities=[];self.active_facilities={}
        self.facility_setup=self.facility_reuse=self.facility_cross_user=self.facility_reimbursed=0
        self.facility_processed=self.facility_capacity_closed=self.facility_expiry_closed=0
        self.invited_sites=set();self.alert_queue=[];self.mobilised={};self.groups={}
        self.alert_events=[];self.joint_events=[]
        self.alert_sent=self.alert_received=self.alert_accepted=self.alert_rejected=0
        self.joint_formed=self.joint_ended=self.joint_actions=self.joint_arrivals=self.joint_harvest=0
        self.joint_arrival_delay=self.joint_harvest_delay=self.joint_harvest_first=0

        self.agreements={};self.next_agreement=0
        self.coordination_energy=self.group_formed=self.group_ended=0
        self.group_actions=self.group_local_actions=self.group_harvest=0
        self.group_overrides=self.group_overlap=self.group_unique=0
        self.group_lifetime=0
        self.group_renewals=0
        self.message_billing_events=self.message_dead_remainders=0
        self.verification_checks=self.verification_abs_error=self.verification_signed_error=0
        self.verification_faithful=self.verification_inflate=0
        self.verification_faithful_error=self.verification_inflate_error=0
        self.calibration_evaluations=self.calibration_with_evidence=self.calibration_source_evidence=0
        self.calibration_delta=self.calibration_abs_delta=0
        self.semantic_sent=self.semantic_modified=self.semantic_abs_error=self.semantic_signed_error=0
        self.raw_receipt_abs_error=self.raw_receipt_signed_error=0
        self.region_receipt_abs_error=self.region_receipt_signed_error=0
        self.message_energy = self.messages_sent = self.messages_received = 0
        self.messages_dropped = self.novel_reports = self.redundant_reports = 0
        self.report_accuracy = self.report_age_sum = self.report_accuracy_checks = 0
        self.remote_choices = self.remote_changed_choices = self.remote_target_food = 0
        self.remote_target_reported = self.remote_harvest = self.remote_target_age = 0
        self.movement_decisions = self.known_cell_sum = self.remote_known_cell_sum = 0
        self.region_reports_sent=self.region_reports_received=self.region_choices=self.remote_region_choices=0
        self.send_distance_sum=self.raw_receive_distance_sum=self.region_receive_distance_sum=0
        self.raw_beyond_sensing=self.region_beyond_sensing=self.region_novel_reports=0
        self.remote_target_distance_sum=self.remote_target_beyond_sensing=0
        self.plans_started=self.remote_plans_started=self.plan_steps=self.remote_plan_steps=0
        self.plan_override_steps=self.remote_plan_override_steps=self.plans_arrived=self.remote_plans_arrived=0
        self.plan_harvest=self.plan_arrival_harvest=self.plan_deaths=0
        self.plan_aborts={k:0 for k in ("energy","stale","timeout","empty","blocked","depleted","opportunity")}
        self.forward_evaluations=self.forward_candidates=self.forward_selected=self.forward_remote=0
        self.forward_regional=self.forward_distance_sum=self.forward_local_sum=self.forward_return_sum=0
        self.region_objectives_started=self.region_objectives_remote=self.region_started_inside=0
        self.region_entries=self.region_remote_entries=self.region_completions=self.region_remote_completions=0
        self.region_exploit_steps=self.region_exploit_harvest=self.region_remote_exploit_harvest=0
        self.region_first_harvest=self.region_unique_terminated=self.region_terminated=0
        self.tick = 0
        self.patch_base = tuple(((i%config.width)//config.patch_width+(i//config.width)//config.patch_height)%2==0
                                for i in range(config.width*config.height))
        # Patch mask is exogenous and used by regrowth and instrumentation only.
        self.patch_mask=self.patch_base
        self.high_regrown=self.low_regrown=self.high_harvest=self.low_harvest=0
        self.uphill_moves=self.downhill_moves=self.remote_uphill_moves=self.remote_high_targets=0
        self.high_population_ticks=self.low_population_ticks=0
        self.food = [self.rng.randrange(config.food_capacity + 1)
                     for _ in range(config.width * config.height)]
        self.agents = {}
        self.occupied = {}
        self.next_id = 0
        self.births = self.starved = self.aged = 0
        self.breeding_blocked = self.breeding_eligible = 0
        self.reserve_birth_attempts=self.reserve_birth_shortfalls=self.reserve_birth_blocked=0
        self.reserve_birth_stock_sum=self.reserve_birth_target_sum=0
        self.continuity_shortfalls=self.development_only_shortfalls=self.physical_capacity_conflicts=0
        self.continuity_required_sum=self.development_required_sum=self.development_surplus_sum=0
        self.energy_eaten = self.energy_regrown = self.energy_spent = self.energy_lost = 0
        self.dead_age_sum = 0
        self.storage_deposited = self.storage_withdrawn = self.storage_cost = self.storage_lost = 0
        self.deposit_count = self.withdraw_count = 0
        self.pool = 0
        self.pool_deposited = self.pool_withdrawn = 0
        self.founder_records = {}
        self.bequeathed = self.pool_overflow_lost = 0
        self.protection_limited_requests = self.protection_withheld_energy = 0
        self.emergency_release_count = self.emergency_release_energy = 0
        self.transfer_count = self.energy_transferred = self.transfer_cost = 0
        self.received = dict.fromkeys(TYPES, 0)
        self.given = dict.fromkeys(TYPES, 0)
        self.blocked_candidates = self.blocked_turns = 0
        self.reciprocal_transfers = self.repaid_energy = 0
        self.strategy_births = dict.fromkeys(TYPES, 0)
        self.strategy_deaths = dict.fromkeys(TYPES, 0)
        self.strategy_dead_age = dict.fromkeys(TYPES, 0)
        cells = self.rng.sample(range(len(self.food)), config.initial_population)
        coop = ("reciprocal" if config.strategy in ("reciprocal", "mixed_reciprocal")
                else "sharing")
        n_coop = (config.initial_population if config.strategy in ("sharing","reciprocal")
                  else config.initial_population // 2 if config.strategy in ("mixed","mixed_reciprocal") else 0)
        coop_cells = set(self.assignment_rng.sample(cells, n_coop))
        for cell in cells:
            self._add(cell % config.width, cell // config.width, config.initial_energy,
                      coop if cell in coop_cells else "independent")
        # Pre-treatment founder opportunity: mean initial food in own cell and
        # valid orthogonal neighbours, irrespective of occupancy.
        scored=[]
        for a in self.agents.values():
            cells=[(a.x,a.y),(a.x-1,a.y),(a.x+1,a.y),(a.x,a.y-1),(a.x,a.y+1)]
            values=[self.food[y*config.width+x] for x,y in cells if 0<=x<config.width and 0<=y<config.height]
            scored.append((sum(values)/len(values),a.id))
        low={aid for _,aid in sorted(scored)[:len(scored)//4]}
        for score,aid in scored:
            a=self.agents[aid]
            self.founder_records[aid]=dict(id=aid,x=a.x,y=a.y,strategy=a.strategy,
                initial_local_food=score,low_opportunity=aid in low,
                initial_high_patch=(self.patch_base[a.y*config.width+a.x] if config.landscape!="uniform" else None))
        self.initial_counts = {k: sum(a.strategy == k for a in self.agents.values()) for k in TYPES}
        self.initial_food = sum(self.food)
        self.initial_body_energy = sum(a.energy for a in self.agents.values())

    def _add(self, x, y, energy, strategy="independent", parent_id=None):
        a = Organism(self.next_id, x, y, energy, strategy=strategy, parent_id=parent_id)
        if self.c.report_distortion=="mixed":
            self.reporter_modes[a.id]=self.reporter_rng.choice(("none","inflate"))
        self.next_id += 1
        assert (x, y) not in self.occupied
        self.agents[a.id] = a
        self.occupied[x, y] = a.id
        return a

    def _empty_neighbours(self, a):
        return [(x, y) for x, y in ((a.x-1, a.y), (a.x+1, a.y),
                                   (a.x, a.y-1), (a.x, a.y+1))
                if 0 <= x < self.c.width and 0 <= y < self.c.height
                and (x, y) not in self.occupied]

    def _founder_outcome(self,a,death_cause=None):
        if a.id in self.founder_records:
            self.founder_records[a.id].update(age=a.age,death_tick=self.tick if death_cause else None,
                death_cause=death_cause,harvested=a.harvested,collective_contributed=a.collective_contributed,
                collective_received=a.collective_received,direct_given=a.direct_given,
                direct_received=a.direct_received,messages_sent=a.messages_sent,
                messages_received=a.messages_received,message_energy=a.message_energy,remote_choices=a.remote_choices)
    def founder_outcomes(self):
        for a in self.agents.values():self._founder_outcome(a)
        return list(self.founder_records.values())

    def _die(self, a, starvation):
        if a.agreement is not None:self._end_agreement(a.agreement)
        if a.opportunity_commitment is not None:self._end_opportunity(a)
        if a.id in self.mobilised:self._leave_joint(a.id,"death")
        self.message_dead_remainders+=a.messages_sent%self.c.message_cost_interval

        if a.plan is not None:
            self.plan_deaths+=1
            self._finish_region(a)
        self._founder_outcome(a,"starvation" if starvation else "age")
        self.energy_lost += a.energy
        self.ordinary_lost+=sum(r[0] for r in a.food_lots if len(r)==5)
        self.preservation_lost+=sum(r[0] for r in a.food_lots)
        # Inherited-private treatment transfers title only to living direct offspring.
        # No sharing of accounts during life; overflow or no eligible heir is lost.
        if self.c.storage_mode == "inherited":
            for child in sorted(self.agents.values(), key=lambda b:b.id):
                if child.parent_id == a.id and child.id != a.id:
                    amount = min(a.reserve, self.c.storage_capacity-child.reserve)
                    a.reserve -= amount
                    child.reserve += amount
                    self.bequeathed += amount
                    if not a.reserve:
                        break
        self.storage_lost += a.reserve
        self.dead_age_sum += a.age
        self.strategy_deaths[a.strategy] += 1
        self.strategy_dead_age[a.strategy] += a.age
        if starvation:
            self.starved += 1
        else:
            self.aged += 1
        del self.occupied[a.x, a.y]
        del self.agents[a.id]
        if self.c.storage_mode in ("pooled","hybrid"):
            # Same aggregate capacity as privately equipped living organisms.
            overflow = max(0, self.pool-self.pool_capacity())
            self.pool -= overflow
            self.storage_lost += overflow
            self.pool_overflow_lost += overflow
        for survivor in self.agents.values():
            survivor.balance.pop(a.id, None)

    def _share(self, a):
        """One costly local offer; reciprocal donors condition only on observed bilateral aid."""
        c = self.c
        if a.strategy == "independent" or a.energy < c.donor_reserve + c.share_cost + 1:
            return
        ids = [self.occupied[pos] for pos in ((a.x-1,a.y),(a.x+1,a.y),
                 (a.x,a.y-1),(a.x,a.y+1)) if pos in self.occupied]
        candidates = [self.agents[i] for i in ids
                      if self.agents[i].energy <= c.recipient_threshold]
        if not candidates:
            return
        if a.strategy == "reciprocal":
            eligible = [b for b in candidates if a.balance.get(b.id, 0) <= 0]
            self.blocked_candidates += len(candidates) - len(eligible)
            if not eligible:
                self.blocked_turns += 1
                return
            candidates = eligible
        target = self.share_rng.choice(candidates)
        amount = min(c.share_amount, a.energy-c.donor_reserve-c.share_cost,
                     c.max_energy-target.energy)
        if amount <= 0:
            return
        a.energy -= amount + c.share_cost
        target.energy += amount
        a.direct_given += amount
        target.direct_received += amount
        self.transfer_count += 1
        self.energy_transferred += amount
        self.transfer_cost += c.share_cost
        self.received[target.strategy] += amount
        self.given[a.strategy] += amount
        if a.strategy == "reciprocal":
            self.reciprocal_transfers += 1
            old = a.balance.get(target.id, 0)
            self.repaid_energy += min(amount, max(0, -old))
            a.balance[target.id] = old + amount
        if target.strategy == "reciprocal":
            target.balance[a.id] = target.balance.get(a.id, 0) - amount

    def private_capacity(self):
        c=self.c
        if c.storage_mode=="pooled":return 0
        return c.storage_capacity*(100-c.contribution_pct)//100 if c.storage_mode=="hybrid" else c.storage_capacity

    def pool_capacity(self):
        c=self.c
        return (c.storage_capacity if c.storage_mode=="pooled" else
                c.storage_capacity*c.contribution_pct//100 if c.storage_mode=="hybrid" else 0)*len(self.agents)

    def _hybrid_deposit(self,a):
        c=self.c
        maximum=max(0,min(c.storage_rate,a.energy-c.deposit_threshold-c.storage_deposit_cost))
        # Deterministic fractional carry preserves contribution rate on each
        # individual's accumulated deposits (up to <1 energy rounding residue).
        for amount in range(maximum,0,-1):
            collective,remainder=divmod(a.split_remainder+amount*c.contribution_pct,100)
            private=amount-collective
            if private>self.private_capacity()-a.reserve or collective>self.pool_capacity()-self.pool:
                continue
            a.energy-=amount+c.storage_deposit_cost
            a.reserve+=private
            self.pool+=collective
            a.split_remainder=remainder
            a.collective_contributed+=collective
            self.pool_deposited+=collective
            self.storage_deposited+=amount
            self.storage_cost+=c.storage_deposit_cost
            self.deposit_count+=1
            break

    def _hybrid_withdraw(self,a):
        c=self.c
        desired=max(0,min(c.storage_rate,a.reserve+self.pool-c.storage_withdraw_cost,
                          c.withdraw_threshold-a.energy))
        floor=self.protected_floor()
        available_pool=max(0,self.pool-floor)
        discretionary=max(0,min(desired,a.reserve+available_pool-c.storage_withdraw_cost))
        amount=discretionary
        if floor and a.energy<=c.metabolism:
            amount=desired
            if amount>discretionary:
                self.emergency_release_count+=1
                self.emergency_release_energy+=amount-discretionary
        if amount<desired:
            self.protection_limited_requests+=1
            self.protection_withheld_energy+=desired-amount
        if not amount:return
        # One handling cost for the combined action, charged private first.
        cost_private=min(a.reserve,c.storage_withdraw_cost)
        a.reserve-=cost_private
        self.pool-=c.storage_withdraw_cost-cost_private
        # Then satisfy the actual energy withdrawal from private first.
        private=min(a.reserve,amount)
        collective=amount-private
        a.reserve-=private
        self.pool-=collective
        a.energy+=amount
        a.collective_received+=collective
        self.pool_withdrawn+=collective
        self.storage_withdrawn+=amount
        self.storage_cost+=c.storage_withdraw_cost
        self.withdraw_count+=1

    def _deposit(self, a):
        """Move existing energy after sharing and reproduction, paying handling cost."""
        c = self.c
        if not c.storage_capacity:
            return
        if c.storage_mode=="hybrid":
            self._hybrid_deposit(a);return
        room = (c.storage_capacity*len(self.agents)-self.pool if c.storage_mode=="pooled"
                else c.storage_capacity-a.reserve)
        amount = min(c.storage_rate, room,
                     a.energy-c.deposit_threshold-c.storage_deposit_cost)
        if amount > 0:
            a.energy -= amount + c.storage_deposit_cost
            if c.storage_mode == "pooled":
                self.pool += amount
                self.pool_deposited+=amount
                a.collective_contributed+=amount
            else:
                a.reserve += amount
            self.storage_deposited += amount
            self.storage_cost += c.storage_deposit_cost
            self.deposit_count += 1

    def _withdraw(self, a):
        """Draw from the private reserve before paying metabolism, if energy is low."""
        c = self.c
        if not c.storage_capacity:
            return
        if c.storage_mode=="hybrid":
            self._hybrid_withdraw(a);return
        available = self.pool if c.storage_mode=="pooled" else a.reserve
        desired = max(0,min(c.storage_rate, available-c.storage_withdraw_cost,
                            c.withdraw_threshold-a.energy))
        floor = self.protected_floor()
        discretionary = max(0,min(desired, available-floor-c.storage_withdraw_cost)) if floor else desired
        amount = discretionary
        if floor and a.energy <= c.metabolism:
            # Immediate starvation override; ordinary withdrawal rate/cost still applies.
            amount = desired
            if amount>discretionary:
                self.emergency_release_count+=1
                self.emergency_release_energy+=amount-discretionary
        if amount<desired:
            self.protection_limited_requests+=1
            self.protection_withheld_energy+=desired-amount
        if amount > 0:
            if c.storage_mode == "pooled":
                self.pool -= amount+c.storage_withdraw_cost
                self.pool_withdrawn+=amount
                a.collective_received+=amount
            else:
                a.reserve -= amount+c.storage_withdraw_cost
            a.energy += amount
            self.storage_withdrawn += amount
            self.storage_cost += c.storage_withdraw_cost
            self.withdraw_count += 1

    def protected_floor(self):
        """Actual protected floor of the accessible store (not free energy).
        Seasonal policy is supplied perfect calendar phase, not a learned forecast.
        """
        c=self.c
        if c.reserve_policy=="reactive" or (c.reserve_policy=="seasonal" and self.phase()=="winter"):
            return 0
        if c.storage_mode=="hybrid":
            # Scale the Version 008 floor to collective capacity, rounding only
            # at aggregate level; personal stock remains entirely accessible.
            return c.protected_per_person*c.contribution_pct*len(self.agents)//100
        return c.protected_per_person*(len(self.agents) if c.storage_mode=="pooled" else 1)

    def phase(self):
        """Phase of the most recently completed tick; tick zero is initial."""
        c = self.c
        if c.season_length:
            position = (max(0,self.tick-1)+c.season_offset) % (2*c.season_length)
            return "summer" if position < c.season_length else "winter"
        if not c.shock_duration:
            return "control"
        if self.tick <= c.shock_start:
            return "pre_shock"
        if self.tick <= c.shock_start + c.shock_duration:
            return "shock"
        return "recovery"

    def winter_weather(self):
        """Physical winter condition; never consulted by decision policies."""
        if self.phase()!="winter":return "summer" if self.phase()=="summer" else "none"
        if not self.c.variable_winter:return "regular"
        year=(max(0,self.tick-1))//(2*self.c.season_length)
        if year==0:return "regular"
        block,index=divmod(year-1,4)
        if block not in self._weather_blocks:
            weather=["harsh","harsh","mild","mild"]
            random.Random(f"{self.seed}:winter-weather:{block}").shuffle(weather)
            self._weather_blocks[block]=tuple(weather)
        return self._weather_blocks[block][index]

    def current_regrowth(self):
        rate=self._nominal_regrowth()
        return rate if self.c.renewal_amplitude_pct==100 else rate*(self.c.renewal_amplitude_pct/100)

    def _nominal_regrowth(self):
        phase=self.phase()
        if phase=="summer":
            return self.c.season_high
        if phase=="winter":
            weather=self.winter_weather()
            return 0 if weather=="harsh" else .08 if weather=="mild" else self.c.season_low
        return self.c.shock_regrowth if phase=="shock" else self.c.regrowth

    def _remember(self,a,cell,food,tick,source):
        old=a.knowledge.get(cell)
        if old is not None and (old[1]>tick or (old[1]==tick and old[2]==a.id and source!=a.id)):
            return
        a.knowledge[cell]=(food,tick,source)
        if len(a.knowledge)>self.c.memory_capacity:
            oldest=min(a.knowledge,key=lambda k:(a.knowledge[k][1],a.knowledge[k][2]==a.id,k))
            del a.knowledge[oldest]

    def _observe(self,a):
        cells=[(a.x,a.y),(a.x-1,a.y),(a.x+1,a.y),(a.x,a.y-1),(a.x,a.y+1)]
        observed=[]
        for x,y in cells:
            if 0<=x<self.c.width and 0<=y<self.c.height:
                i=y*self.c.width+x
                self._remember(a,i,self.food[i],self.tick,a.id)
                observed.append((i,self.food[i],self.tick,a.id))
        return observed

    def _receive(self,a):
        a.knowledge={i:r for i,r in a.knowledge.items() if self.tick-r[1]<=self.c.memory_ttl}
        pending=[]
        # Receive before self observation; directly observed current facts take precedence.
        for delivery,report in a.inbox:
            if delivery>self.tick:
                pending.append((delivery,report));continue
            self.messages_received+=1;a.messages_received+=1
            if report is None:continue # no semantic observation in sham packet
            if report[0]=="region":
                _,region,food,tick,count,source=report
                if self.tick-tick<=20:
                    if self.c.calibration!="none" and self.tick-tick<=6:
                        key=(source,region,tick)
                        if key not in a.verification:
                            a.verification[key]=(food,False)
                            if len(a.verification)>24:
                                del a.verification[min(a.verification,key=lambda k:(k[2],k))]
                    center=self._region_target(region)
                    distance=abs(center%self.c.width-a.x)+abs(center//self.c.width-a.y)
                    self.region_receive_distance_sum+=distance
                    self.region_beyond_sensing+=int(distance>1)
                    own=a.region_samples.get(region,[])
                    old=a.region_reports.get(region)
                    self.region_novel_reports+=int(not any(self.tick-t<=20 for t,_ in own) and (old is None or self.tick-old[1]>20))
                    if old is None or (tick,count,-source)>(old[1],old[2],-old[3]):
                        a.region_reports[region]=(food,tick,count,source)
                        if len(a.region_reports)>8:
                            del a.region_reports[min(a.region_reports,key=lambda k:(a.region_reports[k][1],k))]
                    # Observer-only comparison with whole-bin stock at receipt.
                    nx=(self.c.width+3)//4
                    x0,y0=(region%nx)*4,(region//nx)*4
                    stocks=[self.food[y*self.c.width+x] for y in range(y0,min(y0+4,self.c.height))
                            for x in range(x0,min(x0+4,self.c.width))]
                    delta=food-sum(stocks)/len(stocks)
                    self.region_receipt_abs_error+=abs(delta);self.region_receipt_signed_error+=delta
                    self.region_reports_received+=1
                continue
            cell,food,tick,source=report
            if self.tick-tick>self.c.memory_ttl:continue
            distance=abs(cell%self.c.width-a.x)+abs(cell//self.c.width-a.y)
            self.raw_receive_distance_sum+=distance
            self.raw_beyond_sensing+=int(distance>1)
            if cell in a.knowledge:self.redundant_reports+=1
            else:self.novel_reports+=1
            delta=food-self.food[cell]
            self.raw_receipt_abs_error+=abs(delta);self.raw_receipt_signed_error+=delta
            self.report_accuracy_checks+=1
            self.report_accuracy+=int(self.food[cell]==food) # telemetry only
            self.report_age_sum+=self.tick-tick
            self._remember(a,cell,food,tick,source)
        a.inbox=pending

    def _send(self,a,observed):
        c=self.c
        if c.information_mode not in ("truthful","sham") or (self.tick+a.id)%c.message_period:
            return
        due=(a.messages_sent+1)%c.message_cost_interval==0
        charge=c.message_cost if due else 0
        if a.energy<=c.metabolism+charge:return
        candidates=[]
        if c.message_range>4:
            candidates=[bid for (x,y),bid in sorted(self.occupied.items())
                        if bid!=a.id and abs(x-a.x)+abs(y-a.y)<=c.message_range]
        else:
            for dx in range(-c.message_range,c.message_range+1):
                for dy in range(-(c.message_range-abs(dx)),c.message_range-abs(dx)+1):
                    bid=self.occupied.get((a.x+dx,a.y+dy))
                    if bid is not None and bid!=a.id:candidates.append(bid)
        if not candidates:return
        b=self.agents[self.message_rng.choice(candidates)]
        self.send_distance_sum+=abs(b.x-a.x)+abs(b.y-a.y)
        a.energy-=charge
        self.message_energy+=charge;a.message_energy+=charge
        self.message_billing_events+=int(due)
        self.messages_sent+=1;a.messages_sent+=1
        # Four packets maximum for any receiving tick. Sending costs even if dropped.
        if sum(t==self.tick+1 for t,_ in b.inbox)>=4:
            self.messages_dropped+=1;return
        report=max(observed,key=lambda r:(r[1],-r[0])) if c.information_mode=="truthful" else None
        if c.report_kind=="region":
            estimates=self._estimates(a)
            if estimates:
                region, (food,tick,count,source)=max(estimates.items(),key=lambda kv:(kv[1][0],kv[1][1],-kv[0]))
                report=("region",region,food,tick,count,source)
                self.region_reports_sent+=1
            else:report=None
        if report is not None:report=self._distort(report)
        b.inbox.append((self.tick+1,report))
        if c.opportunity_ecology!="none":
            visible=[r for r in self._opportunity_observations(a) if r[3]>0]
            if visible:
                record=max(visible,key=lambda r:(r[3],-r[0]))
                b.opportunity_inbox.append((self.tick+1,record))
                self.opportunity_reports_sent+=1

    def _distort(self,report):
        """Alter only payload value; ground-truth difference is observer telemetry."""
        c=self.c
        index=2 if report[0]=="region" else 1
        actual=report[index]
        mode=self.reporter_modes[report[-1]] if c.report_distortion=="mixed" else c.report_distortion
        shift={"none":0,"inflate":2,"deflate":-2}.get(mode)
        if shift is None:shift=self.distortion_rng.choice((-2,2))
        value=max(0,min(c.food_capacity,actual+shift))
        delta=value-actual
        self.semantic_sent+=1;self.semantic_modified+=int(delta!=0)
        self.semantic_abs_error+=abs(delta);self.semantic_signed_error+=delta
        if delta==0:return report
        return report[:index]+(value,)+report[index+1:]

    def _verify_reports(self,a,observed):
        """Use only directly sensed local cells; check a report at most once."""
        a.verification={k:v for k,v in a.verification.items() if self.tick-k[2]<=6}
        a.pooled_residuals=[v for v in a.pooled_residuals if self.tick-v[0]<=20]
        a.source_residuals={k:[v for v in vs if self.tick-v[0]<=20] for k,vs in a.source_residuals.items()}
        a.source_residuals={k:vs for k,vs in a.source_residuals.items() if vs}
        bins={}
        for i,food,tick,source in observed:
            assert tick==self.tick and source==a.id
            bins.setdefault(self._region(i),[]).append(food)
        for key,(food,checked) in list(a.verification.items()):
            source,region,tick=key
            cells=bins.get(region,[])
            if checked or len(cells)<2:continue
            residual=food-sum(cells)/len(cells)
            a.verification[key]=(food,True)
            a.pooled_residuals=(a.pooled_residuals+[(self.tick,residual)])[-12:]
            vs=a.source_residuals.setdefault(source,[])
            a.source_residuals[source]=(vs+[(self.tick,residual)])[-6:]
            if len(a.source_residuals)>12:
                del a.source_residuals[min(a.source_residuals,key=lambda k:(a.source_residuals[k][-1][0],k))]
            self.verification_checks+=1;self.verification_abs_error+=abs(residual);self.verification_signed_error+=residual
            # Class is exclusively observer instrumentation.
            mode=self.reporter_modes.get(source,self.c.report_distortion)
            if mode=="none":
                self.verification_faithful+=1;self.verification_faithful_error+=residual
            elif mode=="inflate":
                self.verification_inflate+=1;self.verification_inflate_error+=residual

    def _calibrated_food(self,a,food,source):
        if self.c.calibration=="none" or source==a.id:return food
        pooled=sum(v for _,v in a.pooled_residuals)/(len(a.pooled_residuals)+3)
        vs=a.source_residuals.get(source,[])
        correction=pooled if self.c.calibration=="pooled" else (sum(v for _,v in vs)+3*pooled)/(len(vs)+3)
        value=max(0,min(self.c.food_capacity,food-correction))
        self.calibration_evaluations+=1
        self.calibration_with_evidence+=int(bool(a.pooled_residuals) or (self.c.calibration=="source" and bool(vs)))
        self.calibration_source_evidence+=int(self.c.calibration=="source" and bool(vs))
        self.calibration_delta+=value-food;self.calibration_abs_delta+=abs(value-food)
        return value

    def _region(self,i):
        return (i//self.c.width//4)*((self.c.width+3)//4)+(i%self.c.width//4)

    def _region_target(self,r):
        nx=(self.c.width+3)//4
        return min(self.c.height-1,4*(r//nx)+2)*self.c.width+min(self.c.width-1,4*(r%nx)+2)

    def _learn(self,a,observed):
        a.region_reports={r:v for r,v in a.region_reports.items() if self.tick-v[1]<=20}
        a.region_samples={r:[v for v in vs if self.tick-v[0]<=20] for r,vs in a.region_samples.items()}
        a.region_samples={r:vs for r,vs in a.region_samples.items() if vs}
        bins={}
        for i,food,tick,source in observed:
            assert tick==self.tick and source==a.id
            bins.setdefault(self._region(i),[]).append(food)
        for r,foods in bins.items():
            vs=a.region_samples.setdefault(r,[])
            if not vs or vs[-1][0]!=self.tick:vs.append((self.tick,sum(foods)/len(foods)))
            a.region_samples[r]=vs[-12:]
        while len(a.region_samples)>8:
            del a.region_samples[min(a.region_samples,key=lambda r:(a.region_samples[r][-1][0],r))]

    def _estimates(self,a):
        return {r:(sum(v for _,v in vs)/len(vs),vs[-1][0],len(vs),a.id)
                for r,vs in a.region_samples.items() if len(vs)>=3 and self.tick-vs[-1][0]<=20}

    def _forward_choice(self,a,observed,choices,own_regions,draw):
        """Compare hypothetical eight-action gross harvests; no unobserved world data."""
        c=self.c
        self.forward_evaluations+=1
        horizon=8
        local={i:min(c.intake,food) for i,food,_,_ in observed}
        local_cells=[qy*c.width+qx for qx,qy in choices]
        nearby=sum(local[i] for i in local_cells)/len(local_cells)
        own=own_regions.get(self._region(a.y*c.width+a.x))
        if own:
            nearby=(nearby+min(c.intake,own[0])*max(0,1-(self.tick-own[1])/21))/2
        local_return=horizon*nearby
        best=None;selection=None
        def consider(target,food,tick,source,regional):
            nonlocal best,selection
            x,y=target%c.width,target//c.width
            d=abs(x-a.x)+abs(y-a.y)
            ttl=20 if regional else c.memory_ttl
            age=self.tick-tick+d-1
            if not 2<=d<=7 or a.energy<2*d+4 or age>ttl:return
            steps=[(qx,qy) for qx,qy in choices if abs(x-qx)+abs(y-qy)<d]
            if not steps:return
            self.forward_candidates+=1
            move=steps[min(len(steps)-1,int(draw*len(steps)))]
            count=1
            if regional:
                rx,ry=(x//4)*4,(y//4)*4
                count=min(horizon-d+1,min(4,c.width-rx)*min(4,c.height-ry))
            expected=local[move[1]*c.width+move[0]]+count*min(c.intake,food)*max(0,1-age/(ttl+1))
            rank=(expected,-d,-target,not regional,source==a.id)
            if expected>local_return+2 and (best is None or rank>best):
                best=rank;selection=(target,(food,tick,source),regional,move,d,local_return,expected)
        for i,(food,tick,source) in a.knowledge.items():consider(i,food,tick,source,False)
        for regions in (own_regions,a.region_reports):
            for r,(food,tick,count,source) in regions.items():consider(self._region_target(r),self._calibrated_food(a,food,source),tick,source,True)
        return selection

    def _bin_distance(self,x,y,target):
        c=self.c
        tx,ty=target%c.width,target//c.width
        x0,y0=tx//4*4,ty//4*4
        x1,y1=min(c.width-1,x0+3),min(c.height-1,y0+3)
        return max(x0-x,0,x-x1)+max(y0-y,0,y-y1)

    def _agreement_eligible(self,a,region):
        return a.energy>=10 and self._region(a.y*self.c.width+a.x)==region and (
            a.plan is None or (a.plan[2] and self._region(a.plan[0])==region))

    def _agreement_consent(self,a,region):
        # Exactly the same physical sensing radius as _observe; no global stock use.
        if not self._agreement_eligible(a,region):return False
        c=self.c
        cells=[(a.x,a.y),(a.x-1,a.y),(a.x+1,a.y),(a.x,a.y-1),(a.x,a.y+1)]
        return sum(self.food[y*c.width+x]>=c.metabolism for x,y in cells
                   if 0<=x<c.width and 0<=y<c.height and self._region(y*c.width+x)==region)>=2

    def _end_agreement(self,gid):
        g=self.agreements.pop(gid)
        self.group_ended+=1;self.group_lifetime+=self.tick-g["start"]
        for aid in g["members"]:
            a=self.agents.get(aid)
            if a is not None:
                a.agreement=None;a.partner=None

    def _coordinate(self):
        """Local reciprocal offer/accept; charge both participants on formation."""
        c=self.c
        if c.coordination=="none":return
        for gid,g in list(self.agreements.items()):
            if not all(self._agreement_eligible(self.agents[aid],g["region"]) for aid in g["members"]):
                self._end_agreement(gid)
            elif self.tick-g["review"]>=4:
                if c.persistent_agreements and all(self._agreement_consent(self.agents[aid],g["region"]) for aid in g["members"]):
                    g["review"]=self.tick;self.group_renewals+=1
                else:self._end_agreement(gid)
        for a in self.agents.values():
            if a.agreement is not None:continue
            region=self._region(a.y*c.width+a.x)
            if not self._agreement_consent(a,region):continue
            ids=sorted(self.occupied[q] for q in ((a.x-1,a.y),(a.x+1,a.y),(a.x,a.y-1),(a.x,a.y+1)) if q in self.occupied)
            for bid in ids:
                b=self.agents[bid]
                if b.agreement is not None or not self._agreement_consent(b,region):continue
                axis=0 if a.x!=b.x else 1
                av=(a.x,a.y)[axis];bv=(b.x,b.y)[axis]
                gid=self.next_agreement;self.next_agreement+=1
                self.agreements[gid]=dict(members=(a.id,b.id),region=region,start=self.tick,review=self.tick,axis=axis,
                    sides={a.id:int(av>bv),b.id:int(bv>av)},visited={a.id:set(),b.id:set()})
                a.agreement=b.agreement=gid;a.partner=b.id;b.partner=a.id
                a.energy-=c.coordination_cost;b.energy-=c.coordination_cost
                self.coordination_energy+=2*c.coordination_cost;self.group_formed+=1
                break

    def _sector_preference(self,a,move,options,observed):
        if self.c.coordination!="sectors" or a.agreement is None:return move
        g=self.agreements[a.agreement];c=self.c
        if not self._agreement_eligible(a,g["region"]):return move
        def half(q):return int(q[g["axis"]]%4>=2)
        if half(move)==g["sides"][a.id]:return move
        stock={i:min(c.intake,v,c.max_energy-a.energy) for i,v,_,_ in observed}
        def resource(q):return stock[q[1]*c.width+q[0]]
        options=[q for q in options if self._region(q[1]*c.width+q[0])==g["region"] and
                 half(q)==g["sides"][a.id] and resource(q)>=max(c.metabolism,resource(move)-1)]
        if not options:return move
        selected=max(options,key=lambda q:(resource(q),-q[1]*c.width-q[0]))
        if selected!=move:self.group_overrides+=1
        return selected

    def _group_harvest(self,a,cell,eaten):
        if a.agreement is None:return
        g=self.agreements[a.agreement]
        self.group_actions+=1
        if self._region(cell)==g["region"]:
            self.group_local_actions+=1;self.group_harvest+=eaten
            own=g["visited"][a.id];other=g["visited"][a.partner]
            self.group_overlap+=int(cell in other)
            self.group_unique+=int(cell not in own and cell not in other)
            own.add(cell)
        if not self._agreement_eligible(a,g["region"]):self._end_agreement(a.agreement)

    def _region_step(self,a,target,observed,choices,draw):
        c=self.c
        distance=self._bin_distance(a.x,a.y,target)
        options=[q for q in choices if (self._bin_distance(*q,target)<distance if distance else self._bin_distance(*q,target)==0)]
        if not options:return None
        stock={i:min(c.intake,food) for i,food,_,_ in observed}
        def key(q):
            i=q[1]*c.width+q[0]
            return (stock[i],not distance and i not in a.region_visited)
        best=max(key(q) for q in options)
        moves=[q for q in options if key(q)==best]
        return moves[min(len(moves)-1,int(draw*len(moves)))]

    def _finish_region(self,a):
        if self.c.regional_objectives and a.plan is not None and a.plan[2]:
            self.region_terminated+=1
            self.region_unique_terminated+=len(a.region_visited)
            a.region_entered=False;a.region_visited.clear();a.region_low_streak=0

    def _opportunity_tick(self):
        """Exogenous pulse schedule; always draw identical center and ten sites."""
        c=self.c
        if c.opportunity_ecology=="none":return
        for sid,r in list(self.opportunities.items()):
            if self.tick>=r["expiry"]:
                self.opportunity_expired+=r["stock"]
                self.pulse_records[r["pulse"]]["expired"]+=r["stock"]
                del self.opportunities[sid]
        self.opportunity_pulse_harvesters={}
        self.opportunity_site_harvesters={}
        if (self.tick-1)%8:return
        x=self.pulse_rng.randrange(c.width);y=self.pulse_rng.randrange(c.height)
        radius=3
        while True:
            cells=[(xx,yy) for yy in range(max(0,y-radius),min(c.height,y+radius+1))
                   for xx in range(max(0,x-radius),min(c.width,x+radius+1))
                   if abs(xx-x)+abs(yy-y)<=radius]
            if len(cells)>=10:break
            radius+=1
        sites=self.site_rng.sample(cells,10)
        pulse=len(self.pulse_records)
        stock=40
        if c.seasonal_ecology!="none":
            high=60 if c.seasonal_ecology=="moderate" else 80
            stock=high if self.phase()=="summer" else 80-high
            weather=self.winter_weather()
            if weather=="harsh":stock=0
            elif weather=="mild":stock=40
        self.pulse_records.append(dict(pulse=pulse,tick=self.tick,x=x,y=y,input=stock,recovered=0,expired=0,
                                       harvesters=set(),multi_ticks=0,site_multi_ticks=0))
        layout=[(x,y,stock)] if c.opportunity_ecology=="concentrated" else [(xx,yy,4) for xx,yy in sites]
        for xx,yy,amount in layout:
            self.opportunities[self.next_site]=dict(pulse=pulse,x=xx,y=yy,stock=amount,expiry=self.tick+c.opportunity_lifetime)
            self.next_site+=1
        self.opportunity_input+=stock

    def _opportunity_observations(self,a):
        # The only physical stock query for knowledge: two-step direct sensing.
        return [(sid,r["x"],r["y"],r["stock"],self.tick,r["expiry"],a.id)
                for sid,r in self.opportunities.items() if abs(r["x"]-a.x)+abs(r["y"]-a.y)<=2]

    def _end_opportunity(self,a):
        assert a.opportunity_commitment is not None
        a.opportunity_commitment=None;self.opportunity_commitment_ends+=1

    def _invite_value(self,a,record,slot=None):
        """Consent uses observed payload and own local alternatives, not physical remote stock."""
        _,x,y,food,_,expiry,_=record
        energy=a.energy-self.c.metabolism
        cap=min(self.c.intake,self.c.max_energy-energy)
        if energy<=8 or food<=0 or a.age+1>=self.c.max_age:return False
        choices=self._empty_neighbours(a)+[(a.x,a.y)]
        local=sum(min(cap,self.food[yy*self.c.width+xx]) for xx,yy in choices)/len(choices)
        dist=abs(x-a.x)+abs(y-a.y)
        reach=max(0,dist-1) if slot is None else abs(slot[0]-a.x)+abs(slot[1]-a.y)
        travel=max(0,reach-1);actions=min(3,expiry-self.tick-travel)
        return actions>0 and energy>=2*travel+4 and min(food,actions*cap)/(travel+actions)>local+0.25

    def _leave_joint(self,aid,reason):
        gid=self.mobilised.pop(aid);g=self.groups[gid]
        del g["slots"][aid]
        g["withdrawals"]+=1
        if len(g["slots"])<2:
            for member in g["slots"]:del self.mobilised[member]
            g["slots"].clear();g["end"]=self.tick;g["reason"]=reason
            del self.groups[gid];self.joint_ended+=1

    def joint_outcomes(self):
        return [dict(**{k:v for k,v in g.items() if k not in ("slots","arrived","harvesters")},
                     arrivals=len(g["arrived"]),harvesters=len(g["harvesters"])) for g in self.joint_events]

    def _mobilisation_tick(self):
        c=self.c
        # Expiry known to all members from the original invitation.
        for gid,g in list(self.groups.items()):
            if g["expiry"]<=self.tick:
                for member in list(g["slots"]):
                    if member in self.mobilised:self._leave_joint(member,"expiry")
        pending=[]
        for delivery,record,sender,recipients in self.alert_queue:
            if delivery>self.tick:pending.append((delivery,record,sender,recipients));continue
            sid,x,y,food,observed,expiry,_=record
            accepted=[]
            for aid in recipients:
                a=self.agents.get(aid)
                if a is None:
                    self.alert_events.append(dict(site=sid,observed=observed,delivery=self.tick,sender=sender,recipient=aid,outcome="absent"));continue
                self.alert_received+=1
                yes=self._invite_value(a,record)
                self.alert_accepted+=int(yes);self.alert_rejected+=int(not yes)
                self.alert_events.append(dict(site=sid,observed=observed,delivery=self.tick,sender=sender,recipient=aid,outcome="accepted" if yes else "rejected"))
                if yes:
                    old=a.opportunity_memory.get(sid)
                    if old is None or old[4]<observed:a.opportunity_memory[sid]=record
                    accepted.append(aid)
            if c.mobilisation!="joint" or sender not in self.agents or sender in self.mobilised:continue
            lead=self.agents[sender]
            if not self._invite_value(lead,record):continue
            # Consent round uses announced participant positions. No access reservation.
            slots=[(xx,yy) for xx,yy in ((x,y),(x-1,y),(x+1,y),(x,y-1),(x,y+1)) if 0<=xx<c.width and 0<=yy<c.height]
            assignments={}
            for aid in [sender]+accepted:
                if aid in self.mobilised:continue
                a=self.agents[aid]
                available=[q for q in slots if q not in assignments.values() and self._invite_value(a,record,q)]
                if not available:continue
                assignments[aid]=min(available,key=lambda q:(abs(q[0]-a.x)+abs(q[1]-a.y),q))
            if sender not in assignments or len(assignments)<2:continue
            gid=self.joint_formed;self.joint_formed+=1
            eta=max(self.tick+max(0,abs(q[0]-self.agents[aid].x)+abs(q[1]-self.agents[aid].y)-1) for aid,q in assignments.items())
            g=dict(group=gid,sid=sid,observed=observed,start=self.tick,expiry=expiry,eta=eta,initial_members=len(assignments),
                   slots=assignments,arrived=set(),harvesters=set(),harvest=0,withdrawals=0,end=None,reason=None)
            self.groups[gid]=g;self.joint_events.append(g)
            for aid in assignments:self.mobilised[aid]=gid
            old=lead.opportunity_memory.get(sid)
            if old is None or old[4]<observed:lead.opportunity_memory[sid]=record
        self.alert_queue=pending
        if (self.tick-1)%c.alert_cadence:return
        # Each direct observer may initiate at most one alert per eligible tick.
        for a in sorted(self.agents.values(),key=lambda a:a.id):
            if a.energy<=c.metabolism:continue
            visible=[r for r in self._opportunity_observations(a) if r[3]>0 and r[5]>self.tick+1 and r[0] not in self.invited_sites]
            if not visible:continue
            record=max(visible,key=lambda r:(r[3],-r[0]))
            sid,x,y,_,_,_,_=record
            peers=[b for b in self.agents.values() if b.id!=a.id and abs(a.x-b.x)+abs(a.y-b.y)<=c.message_range]
            peers.sort(key=lambda b:(abs(x-b.x)+abs(y-b.y),b.id))
            recipients=[b.id for b in peers[:4]]
            if not recipients:continue
            self.invited_sites.add(sid);self.alert_sent+=len(recipients)
            self.alert_queue.append((self.tick+1,record,a.id,recipients))

    def _opportunity_move(self,a,observed,choices):
        c=self.c
        a.opportunity_target=None
        a.opportunity_memory={sid:r for sid,r in a.opportunity_memory.items() if r[5]>self.tick}
        pending=[]
        for delivery,r in a.opportunity_inbox:
            if delivery>self.tick:pending.append((delivery,r));continue
            self.opportunity_reports_received+=1
            if c.opportunity_policy=="local" or r[5]<=self.tick:continue
            old=a.opportunity_memory.get(r[0])
            if old is None or r[4]>old[4]:
                a.opportunity_memory[r[0]]=r
                self.opportunity_reports_used+=1
        a.opportunity_inbox=pending
        for r in self._opportunity_observations(a):a.opportunity_memory[r[0]]=r
        # One pulse at a time; cap records to 24, preserving newest observations.
        while len(a.opportunity_memory)>24:
            del a.opportunity_memory[min(a.opportunity_memory,key=lambda k:(a.opportunity_memory[k][4],k))]
        cap=min(c.intake-a.food_draw,c.max_energy-a.energy)
        stock={i:min(cap,food) for i,food,_,_ in observed}
        local=sum(stock[y*c.width+x] for x,y in choices)/len(choices)
        candidates=[]
        for sid,x,y,food,tick,expiry,source in a.opportunity_memory.values():
            if food<=0 or a.energy<=8:continue
            dist=abs(x-a.x)+abs(y-a.y)
            reach=max(0,dist-1)
            # A move that arrives within access radius may harvest that tick.
            travel=max(0,reach-1)
            actions=min(3,expiry-self.tick-travel)
            if actions<=0 or a.energy<2*travel+4:continue
            score=min(food,actions*cap)/(travel+actions)
            if score<=local+0.25:continue
            valid=[q for q in choices if max(0,abs(x-q[0])+abs(y-q[1])-1)<reach] if reach else [(a.x,a.y)]
            if not valid:continue
            move=min(valid,key=lambda q:(abs(x-q[0])+abs(y-q[1]),-stock[q[1]*c.width+q[0]],q))
            candidates.append((score,-reach,-sid,sid,move,source))
        if a.opportunity_commitment is not None:
            chosen=next((v for v in candidates if v[3]==a.opportunity_commitment),None)
            if chosen is None:self._end_opportunity(a)
        else:chosen=None
        if chosen is None:
            if not candidates:
                if a.id in self.mobilised:self._leave_joint(a.id,"reevaluation")
                return None
            chosen=max(candidates)
            if c.opportunity_policy=="committed":
                a.opportunity_commitment=chosen[3];self.opportunity_commitments+=1
        if a.id in self.mobilised:
            group=self.groups[self.mobilised[a.id]]
            target=group["sid"]
            viable=next((v for v in candidates if v[3]==target),None)
            if viable is None:self._leave_joint(a.id,"reevaluation")
            else:
                slot=group["slots"][a.id]
                olddist=abs(slot[0]-a.x)+abs(slot[1]-a.y)
                valid=[q for q in choices if abs(slot[0]-q[0])+abs(slot[1]-q[1])<olddist] if olddist else [(a.x,a.y)]
                if not valid or self.tick+max(0,olddist-1)>=group["expiry"]:
                    self._leave_joint(a.id,"blocked_or_late")
                else:
                    move=min(valid,key=lambda q:(abs(slot[0]-q[0])+abs(slot[1]-q[1]),-stock[q[1]*c.width+q[0]],q))
                    chosen=(*viable[:4],move,viable[5])
                    self.joint_actions+=1
                    if move==slot and a.id not in group["arrived"]:
                        group["arrived"].add(a.id);self.joint_arrivals+=1;self.joint_arrival_delay+=self.tick-group["observed"]
        score,reach,_,sid,move,source=chosen
        a.opportunity_target=sid
        self.opportunity_actions+=1;self.opportunity_remote_actions+=int(source!=a.id)
        if a.plan is not None:
            self.plan_aborts["opportunity"]+=1;self._finish_region(a);a.plan=None
        self.movement_decisions+=1;self.known_cell_sum+=len(a.knowledge)
        self.remote_known_cell_sum+=sum(r[2]!=a.id for r in a.knowledge.values())
        return move

    def _summer_position(self):
        """Zero based position within annual cycle, matching phase()."""
        return (max(0,self.tick-1)+self.c.season_offset) % (2*self.c.season_length) if self.c.season_length else -1

    def _anticipating_winter(self):
        return self.c.anticipatory_preservation and 20 <= self._summer_position() < 40

    def _birth_permitted(self):
        return not self.c.seasonal_breeding or 0 <= self._summer_position() < 20

    def _reserve_horizon(self):
        return 3 if 0<=self._summer_position()<20 else 6

    def _continuity_per_person(self,horizon):
        """Same bounded, backward-looking target used by the ordinary allocation planner."""
        p=horizon*self.c.metabolism
        if horizon==6 and self.c.experiential_forecast and self.forecast_observations:
            p=max(3*self.c.metabolism,min(p,self.forecast_gap))
            if self.c.risk_sensitive_forecast and self.forecast_observations>=2:
                p=max(p,min(6*self.c.metabolism,self.risk_previous_gap))
        return p

    def _remember_deferred(self):
        if self.deferred_pending:self.deferred_coalesced+=1
        else:
            self.deferred_pending=True;self.deferred_created+=1

    def _close_deferred(self,reason):
        if not self.deferred_pending:return
        self.deferred_pending=False
        key="deferred_"+reason
        setattr(self,key,getattr(self,key)+1)

    def _review_deferred(self,boundary):
        """Re-evaluate one aggregate requirement against observed tick-start feasibility.
        The record itself requests no stock. The first subsequent regime boundary is its final review.
        """
        if not self.deferred_pending:return
        self.deferred_reviews+=1
        n=len(self.agents)
        if not n:
            self._close_deferred("extinct");return
        h=self._reserve_horizon();p=self._continuity_per_person(h)
        required=(n+1)*p
        if self._birth_permitted() and required<=n*self.c.preservation_capacity:
            if self.expansion_pending:
                self._close_deferred("merged");return
            stock=sum(r[0] for a in self.agents.values() for r in a.food_lots if r[3]>self.tick+h)
            if stock>=required:
                self._close_deferred("ready");return
            self.expansion_pending=True;self.expansion_requests+=1
            self.expansion_from_deferred=True
            self._close_deferred("activated");return
        if boundary:self._close_deferred("expired")

    def _reserve_birth_permitted(self):
        """Idealized census: three ticks of unexpired reserve for every prospective member.
        Averages are not a promise of physical access. No future harvest is credited.
        """
        if not self.c.ordinary_preservation:return True
        horizon=self._reserve_horizon() if self.c.split_reserve_accounting else 3
        available=sum(r[0] for a in self.agents.values() for r in a.food_lots if r[3]>self.tick+horizon)
        per_person=self._continuity_per_person(horizon) if self.c.split_reserve_accounting else self.c.metabolism*horizon
        continuity=len(self.agents)*per_person
        required=continuity+per_person
        structural_conflict=required>len(self.agents)*self.c.preservation_capacity
        if self.c.split_reserve_accounting:
            self.continuity_shortfalls+=int(available<continuity)
            self.development_only_shortfalls+=int(continuity<=available<required)
            # Physical capacity refers to current members; a prospective member has no existing stock.
            self.physical_capacity_conflicts+=int(structural_conflict)
            self.continuity_required_sum+=continuity
            self.development_required_sum+=per_person
            self.development_surplus_sum+=max(0,available-continuity)
        self.reserve_birth_attempts+=1
        self.reserve_birth_stock_sum+=available;self.reserve_birth_target_sum+=required
        short=available<required
        self.reserve_birth_shortfalls+=int(short)
        blocked=short and self.c.reserve_aware_breeding
        self.reserve_birth_blocked+=int(blocked)
        request_window=(self._birth_permitted() if self.c.split_reserve_accounting else 0<=self._summer_position()<20)
        if blocked and self.c.expansion_reserve=="requested" and request_window and not self.expansion_pending:
            infeasible=self.c.split_reserve_accounting and structural_conflict
            if infeasible:self.infeasible_issuance_candidates+=1
            if infeasible and self.c.feasible_expansion_requests:
                self.infeasible_requests_suppressed+=1
                if self.c.deferred_development:self._remember_deferred()
            else:
                self.expansion_pending=True;self.expansion_requests+=1
                self.infeasible_requests_issued+=int(infeasible)
                if self.c.deferred_development:self._close_deferred("merged")
        return not blocked

    def _preservation_draw(self,a):
        """Expire dated lots first, then eat oldest usable lots before metabolism."""
        a.food_draw=0
        if self.c.preservation=="none":return
        self.ordinary_expired+=sum(r[0] for r in a.food_lots if len(r)==5 and r[3]<=self.tick)
        self.preservation_expired+=sum(r[0] for r in a.food_lots if r[3]<=self.tick)
        a.food_lots=[r for r in a.food_lots if r[3]>self.tick]
        want=max(0,min(self.c.intake,(3 if self._anticipating_winter() else 8)-a.energy,self.c.max_energy-a.energy))
        before=a.energy
        for r in sorted(a.food_lots,key=lambda x:(x[3],x[1])):
            q=min(r[0],want-a.food_draw)
            if q<=0:break
            r[0]-=q;a.food_draw+=q
            if len(r)==5:self.ordinary_consumed+=q
            self.preservation_age_sum+=q*(self.tick-r[1])
            if self.tick>=r[2]:self.preservation_aged_consumed+=q
        a.food_lots=[r for r in a.food_lots if r[0]>0]
        if a.food_draw:
            a.energy+=a.food_draw
            self.preservation_consumed+=a.food_draw;self.preservation_withdrawals+=1
            if before<=self.c.metabolism<a.energy:self.preservation_starvation_averted+=1

    def _deposit_limits(self,a,quantity,affordable,throughput):
        """Observe local marginal bounds, without changing decisions or random draws.
        Ties are counted in every relevant bound; lost units remove one bound only.
        """
        room=self.c.preservation_capacity-sum(r[0] for r in a.food_lots)
        available=min(2,quantity);affordable=max(0,affordable)
        q=min(available,room,affordable,throughput)
        self.preservation_capacity_bound+=int(room==q and q<available)
        self.preservation_affordability_bound+=int(affordable==q and q<available)
        self.preservation_facility_bound+=int(throughput==q and q<available)
        self.preservation_capacity_lost_units+=min(available,affordable,throughput)-q
        self.preservation_affordability_lost_units+=min(available,room,throughput)-q
        return q

    def _record_inventory_peak(self,a):
        self.preservation_peak_inventory=max(self.preservation_peak_inventory,sum(r[0] for r in a.food_lots))

    def _preservation_deposit(self,a,quantity,natural_expiry):
        """Partition current opportunity harvest; one unit handling energy, no new supply."""
        if self.c.preservation=="none":return
        self.preservation_opportunity_turns+=1
        if quantity<2:
            self.preservation_small_harvest+=1;return
        self.preservation_eligible+=1
        if self.c.infrastructure!="legacy":
            self._facility_deposit(a,quantity,natural_expiry);return
        q=self._deposit_limits(a,quantity,a.energy-(9 if self._anticipating_winter() else 13)-self.c.preservation_surcharge,2)
        if q<=0:return
        expiry=natural_expiry+(self.c.preservation_extension if self.c.preservation=="preserved" else 0)
        if expiry<=self.tick+1:return # no rational storage if unusable before next activation
        a.food_lots.append([q,self.tick,natural_expiry,expiry])
        self._record_inventory_peak(a)
        a.energy-=q+1+self.c.preservation_surcharge;self.preservation_deposited+=q;self.preservation_cost+=1+self.c.preservation_surcharge;self.preservation_deposits+=1

    def _observe_winter(self,harvest,exposure):
        if not self.c.experiential_forecast or self.phase()!="winter":return
        self.forecast_winter_ticks+=1
        self.forecast_winter_harvest+=harvest
        self.forecast_winter_exposure+=exposure
        if self._summer_position()==2*self.c.season_length-1:
            if self.forecast_winter_ticks==self.c.season_length and self.forecast_winter_exposure:
                self.forecast_observations+=1
                self.forecast_harvest=self.forecast_winter_harvest
                self.forecast_exposure=self.forecast_winter_exposure
                numerator=self.c.season_length*max(0,self.c.metabolism*self.forecast_exposure-self.forecast_harvest)
                if self.c.risk_sensitive_forecast:self.risk_previous_gap=self.forecast_gap
                self.forecast_gap=(numerator+self.forecast_exposure-1)//self.forecast_exposure
            self.forecast_winter_ticks=self.forecast_winter_harvest=self.forecast_winter_exposure=0

    def _target_net_deposit(self,net):
        """Cap otherwise feasible ordinary accumulation by the live aggregate deficit.
        Early summer: 3 ticks of metabolic demand; thereafter 6 ticks.
        Count stock that remains usable throughout the buffer horizon.
        """
        if not self.c.reserve_target_allocation or net<=0:return net
        horizon=self._reserve_horizon()
        available=sum(r[0] for a in self.agents.values() for r in a.food_lots if r[3]>self.tick+horizon)
        required=len(self.agents)*self.c.metabolism*horizon
        baseline=min(net,max(0,required-available))
        if horizon==6 and self.c.experiential_forecast and self.forecast_observations:
            self.forecast_checks+=1
            per_person=max(3*self.c.metabolism,min(6*self.c.metabolism,self.forecast_gap))
            if self.c.risk_sensitive_forecast and self.forecast_observations>=2:
                self.risk_checks+=1
                raised=max(per_person,min(6*self.c.metabolism,self.risk_previous_gap))
                self.risk_raised+=int(raised>per_person)
                self.risk_extra_units+=min(net,max(0,len(self.agents)*raised-available))-min(net,max(0,len(self.agents)*per_person-available))
                per_person=raised
            required=len(self.agents)*per_person
            self.forecast_reduced+=int(per_person<6*self.c.metabolism)
            self.forecast_avoided_units+=baseline-min(net,max(0,required-available))
            baseline=min(net,max(0,required-available))
        # The control policies retain the original early-summer behaviour.
        headroom=(horizon==3 or (self.c.split_reserve_accounting and self._birth_permitted())) and (self.c.expansion_reserve=="fixed" or (self.c.expansion_reserve=="requested" and self.expansion_pending))
        if headroom:
            required+=self._continuity_per_person(horizon) if self.c.split_reserve_accounting else self.c.metabolism*horizon
            self.expansion_active_checks+=1
        q=min(net,max(0,required-available))
        self.expansion_extra_net_units+=q-baseline
        if headroom and self.expansion_from_deferred:
            self.deferred_request_active_checks+=1;self.deferred_request_extra_units+=q-baseline
        if headroom and self.c.split_reserve_accounting and required>len(self.agents)*self.c.preservation_capacity:
            self.infeasible_active_checks+=1;self.infeasible_active_extra_units+=q-baseline
        self.target_allocation_checks+=1
        self.target_allocation_limited+=int(q<net)
        self.target_allocation_units+=net-q
        self.target_stock_sum+=available;self.target_requirement_sum+=required
        return q

    def _ordinary_deposit(self,a,quantity):
        """Partition existing ordinary harvest; one dissipative processing unit."""
        if not self.c.ordinary_preservation or quantity<2:return
        self.ordinary_eligible+=1
        if self.c.seasonal_ordinary_preservation and not 20<=self._summer_position()<40:
            self.ordinary_policy_blocked+=1;return
        charge=1+self.c.preservation_surcharge
        room=self.c.preservation_capacity-sum(r[0] for r in a.food_lots)
        # Growth first; remaining processing throughput may exchange fresh for old.
        net=min(2,quantity,room,max(0,a.energy-12-charge))
        net=self._target_net_deposit(net)
        rotated=0
        if self.c.reserve_rotation!="none" and a.energy-net-charge>=12:
            limit=min(2,quantity)-net
            for r in sorted(a.food_lots,key=lambda x:(x[3],x[1])):
                if limit<=rotated:break
                if r[3]<=self.tick:continue
                if self.c.reserve_rotation=="expiry" and r[3]-self.tick>10:break
                take=min(r[0],limit-rotated)
                r[0]-=take;rotated+=take
                if len(r)==5:self.ordinary_consumed+=take
                self.preservation_age_sum+=take*(self.tick-r[1])
                self.rotation_remaining_life+=take*(r[3]-self.tick)
                if self.tick>=r[2]:self.preservation_aged_consumed+=take
            if rotated:
                a.food_lots=[r for r in a.food_lots if r[0]>0]
                self.preservation_consumed+=rotated;self.preservation_withdrawals+=1
                self.rotation_units+=rotated;self.rotation_events+=1
                if net==0:self.rotation_only_cost+=charge
        q=net+rotated
        if q<=0:return
        a.food_lots.append([q,self.tick,self.tick+6,self.tick+6+self.c.preservation_extension,"ordinary"])
        self._record_inventory_peak(a)
        # The rotated quantity is old food consumed instead of fresh food,
        # not an additional intake. Only net accumulation plus fee costs energy.
        a.energy-=net+charge
        self.ordinary_deposited+=q;self.ordinary_cost+=charge;self.ordinary_deposits+=1
        self.preservation_deposited+=q;self.preservation_cost+=charge;self.preservation_deposits+=1

    def _facility_deposit(self,a,quantity,natural_expiry):
        """A paid station serves finite throughput; later users share a funded setup, not food."""
        sid=a.opportunity_target
        assert sid is not None
        key=(sid,a.id if self.c.infrastructure=="private" else None)
        available=self.active_facilities.get(key)
        f=self.facilities[available] if available is not None else None
        if f is not None and (f["expiry"]<=self.tick or f["used"]>=8):
            f=None;self.active_facilities.pop(key,None)
        owner=self.agents.get(f["owner"]) if f is not None else None
        reimbursement=int(f is not None and self.c.infrastructure=="shared" and f["owner"]!=a.id and not f["reimbursed"] and owner is not None and owner.energy<self.c.max_energy)
        charge=(2 if f is None else reimbursement)+self.c.preservation_surcharge
        q=self._deposit_limits(a,quantity,a.energy-(8 if self._anticipating_winter() else 12)-charge,8 if f is None else 8-f["used"])
        if q<=0:return
        if f is None:
            f=dict(id=len(self.facilities),site=sid,owner=a.id,opened=self.tick,expiry=natural_expiry,used=0,uses=0,users=set(),reimbursed=0,closed=None,reason=None)
            self.facilities.append(f);self.active_facilities[key]=f["id"];self.facility_setup+=1;self.preservation_cost+=2
        else:
            self.facility_reuse+=1
            self.facility_cross_user+=int(a.id!=f["owner"])
            if reimbursement:
                owner.energy+=1;f["reimbursed"]=1;self.facility_reimbursed+=1
        a.energy-=q+charge
        self.preservation_cost+=self.c.preservation_surcharge
        a.food_lots.append([q,self.tick,natural_expiry,natural_expiry+self.c.preservation_extension])
        self._record_inventory_peak(a)
        f["used"]+=q;f["uses"]+=1;f["users"].add(a.id)
        self.facility_processed+=q;self.preservation_deposited+=q;self.preservation_deposits+=1
        if f["used"]==8:
            f["closed"]=self.tick;f["reason"]="capacity";self.facility_capacity_closed+=1;self.active_facilities.pop(key,None)

    def _facility_tick(self):
        for key,i in list(self.active_facilities.items()):
            f=self.facilities[i]
            if f["expiry"]<=self.tick:
                f["closed"]=self.tick;f["reason"]="expiry";self.facility_expiry_closed+=1;del self.active_facilities[key]

    def facility_outcomes(self):
        return [dict(**{k:v for k,v in f.items() if k!="users"},distinct_users=len(f["users"])) for f in self.facilities]

    def _opportunity_harvest(self,a):
        """Physical access and extraction; no stock double-use or extra intake."""
        sid=a.opportunity_target
        if sid is None:return 0
        r=self.opportunities.get(sid)
        if r is None or abs(r["x"]-a.x)+abs(r["y"]-a.y)>1:return 0
        quantity=min(r["stock"],self.c.intake-a.food_draw,self.c.max_energy-a.energy)
        if quantity<=0:return 0
        if a.id in self.mobilised:
            g=self.groups[self.mobilised[a.id]]
            if g["sid"]==sid:
                self.joint_harvest+=quantity;g["harvest"]+=quantity
                if a.id not in g["harvesters"]:
                    g["harvesters"].add(a.id);self.joint_harvest_first+=1;self.joint_harvest_delay+=self.tick-g["observed"]
        r["stock"]-=quantity;self.opportunity_recovered+=quantity;self.opportunity_harvest_actions+=1
        p=self.pulse_records[r["pulse"]];p["recovered"]+=quantity
        before=len(p["harvesters"]);p["harvesters"].add(a.id)
        if before==1 and len(p["harvesters"])==2:self.opportunity_multi_pulses+=1
        self.opportunity_pulse_harvesters.setdefault(r["pulse"],set()).add(a.id)
        self.opportunity_site_harvesters.setdefault(sid,set()).add(a.id)
        return quantity

    def _opportunity_end_tick(self):
        if self.c.opportunity_ecology=="none":return
        for pid,ids in self.opportunity_pulse_harvesters.items():
            if len(ids)>1:
                self.opportunity_multi_pulse_ticks+=1;self.pulse_records[pid]["multi_ticks"]+=1
        for sid,ids in self.opportunity_site_harvesters.items():
            if len(ids)>1:
                self.opportunity_multi_site_ticks+=1
                self.pulse_records[self.opportunities[sid]["pulse"]]["site_multi_ticks"]+=1

    def opportunity_outcomes(self):
        return [dict(**{k:v for k,v in r.items() if k!="harvesters"},distinct_harvesters=len(r["harvesters"]),
                     residual=r["input"]-r["recovered"]-r["expired"]) for r in self.pulse_records]

    def _warning_move(self,a,observed,choices,move,draw):
        return move

    def _guided_move(self,a):
        c=self.c
        self._receive(a);observed=self._observe(a)
        if c.calibration!="none":self._verify_reports(a,observed)
        if c.regional_learning:self._learn(a,observed)
        choices=self._empty_neighbours(a)+[(a.x,a.y)]
        if c.opportunity_ecology!="none":
            move=self._opportunity_move(a,observed,choices)
            if move is not None:return move,False
        # Score a target solely by remembered food, travel distance and report age.
        # For each candidate step use the best remembered target score; move
        # toward the most useful target, not necessarily the richest immediate cell.
        own_regions=self._estimates(a) if c.regional_learning else {}
        def pick(own_only):
            best=None;target=None;record=None;regional=False
            def consider(i,food,tick,source,is_region):
                nonlocal best,target,record,regional
                x,y=i%c.width,i//c.width
                dist=abs(x-a.x)+abs(y-a.y)
                if (x,y) in self.occupied and (x,y)!=(a.x,a.y) and dist<=1:return
                age=self.tick-tick
                score=(food-dist-age/4-1 if is_region else food-dist-age,-dist,-i,not is_region,source==a.id)
                if best is None or score>best:
                    best=score;target=i;record=(food,tick,source);regional=is_region
            for i,(food,tick,source) in a.knowledge.items():
                if own_only and source!=a.id:continue
                consider(i,food,tick,source,False)
            for r,(food,tick,count,source) in own_regions.items():
                consider(self._region_target(r),food,tick,source,True)
            if not own_only and c.regional_learning:
                for r,(food,tick,count,source) in a.region_reports.items():
                    consider(self._region_target(r),self._calibrated_food(a,food,source),tick,source,True)
            if target is None:return None,choices,None,False
            x,y=target%c.width,target//c.width
            distance=min(abs(x-qx)+abs(y-qy) for qx,qy in choices)
            return target,[(qx,qy) for qx,qy in choices if abs(x-qx)+abs(y-qy)==distance],record,regional
        target,moves,record,regional=pick(False)
        draw=self.rng.random()
        move=moves[min(len(moves)-1,int(draw*len(moves)))]
        if c.planning:
            reactive_move=move
            reactive_selection=(target,record,regional,move)
            aborted=False
            if a.plan is not None:
                pt,pr,pregional,start=a.plan
                px,py=pt%c.width,pt//c.width
                distance=abs(px-a.x)+abs(py-a.y)
                nearer=[q for q in choices if abs(px-q[0])+abs(py-q[1])<distance]
                local_food=next((v for i,v,t,src in observed if i==pt),None)
                reason=None
                area=c.regional_objectives and pregional
                area_move=self._region_step(a,pt,observed,choices,draw) if area else None
                if a.energy<=8:reason="energy"
                elif not (area and a.region_entered) and self.tick-pr[1]>(20 if pregional else c.memory_ttl):reason="stale"
                elif self.tick-start>=8:reason="timeout"
                elif area:
                    if a.region_low_streak>=2:reason="depleted"
                    elif area_move is None:reason="blocked"
                elif local_food==0:reason="empty"
                elif not nearer:reason="blocked"
                if reason:
                    self.plan_aborts[reason]+=1;self._finish_region(a);a.plan=None;aborted=True
                else:
                    target,record,regional=pt,pr,pregional
                    move=area_move if area else nearer[min(len(nearer)-1,int(draw*len(nearer)))]
            if a.plan is None and not aborted:
                if c.forward_evaluation:
                    selection=self._forward_choice(a,observed,choices,own_regions,draw) if a.energy>8 else None
                    if selection is not None:
                        target,record,regional,move,d,local_return,expected=selection
                        if c.regional_objectives and regional:
                            area_move=self._region_step(a,target,observed,choices,draw)
                            if area_move is None:
                                selection=None
                                target,record,regional,move=reactive_selection
                            else:move=area_move
                    if selection is not None:
                        if c.regional_objectives and regional:
                            self.region_objectives_started+=1
                            self.region_objectives_remote+=int(record[2]!=a.id)
                            self.region_started_inside+=int(self._bin_distance(a.x,a.y,target)==0)
                            a.region_entered=False;a.region_visited.clear();a.region_low_streak=0
                        a.plan=(target,record,regional,self.tick)
                        self.plans_started+=1
                        self.remote_plans_started+=int(record[2]!=a.id)
                        self.forward_selected+=1;self.forward_remote+=int(record[2]!=a.id)
                        self.forward_regional+=int(regional);self.forward_distance_sum+=d
                        self.forward_local_sum+=local_return;self.forward_return_sum+=expected
                elif target is not None:
                    distance=abs(target%c.width-a.x)+abs(target//c.width-a.y)
                    progress=abs(target%c.width-move[0])+abs(target//c.width-move[1])<distance
                    if distance>=2 and progress and a.energy>8 and a.energy>=2*distance+4:
                        a.plan=(target,record,regional,self.tick)
                        self.plans_started+=1
                        self.remote_plans_started+=int(record[2]!=a.id)
            if a.plan is not None:
                self.plan_steps+=1
                remote_origin=a.plan[1][2]!=a.id
                self.remote_plan_steps+=int(remote_origin)
                if move!=reactive_move:
                    self.plan_override_steps+=1
                    self.remote_plan_override_steps+=int(remote_origin)
        if a.plan is None:
            alternative=self._warning_move(a,observed,choices,move,draw)
            if alternative!=move:
                move=alternative;target=None;record=None;regional=False
        if a.agreement is not None:
            g=self.agreements[a.agreement]
            local_target=target is not None and self._region(target)==g["region"] and abs(target%c.width-a.x)+abs(target//c.width-a.y)<=1
            regional_plan=a.plan is not None and a.plan[2] and self._region(a.plan[0])==g["region"]
            if (a.plan is None and local_target or regional_plan) and self._region(move[1]*c.width+move[0])==g["region"]:
                move=self._sector_preference(a,move,choices,observed)
        self.movement_decisions+=1;self.known_cell_sum+=len(a.knowledge)
        self.remote_known_cell_sum+=sum(r[2]!=a.id for r in a.knowledge.values())
        remote=record is not None and record[2]!=a.id
        if regional:
            self.region_choices+=1
            if remote:self.remote_region_choices+=1
        if remote:
            self.remote_choices+=1;a.remote_choices+=1
            distance=abs(target%c.width-a.x)+abs(target//c.width-a.y)
            self.remote_target_distance_sum+=distance
            self.remote_target_beyond_sensing+=int(distance>1)
            food,tick,_=record
            self.remote_target_reported+=food;self.remote_target_food+=self.food[target] # telemetry only
            self.remote_target_age+=self.tick-tick
            if c.landscape!="uniform":self.remote_high_targets+=int(self.patch_mask[target])
            _,local_moves,_,_=pick(True)
            if move!=local_moves[min(len(local_moves)-1,int(draw*len(local_moves)))]:self.remote_changed_choices+=1
        return move,remote

    def step(self):
        """Regrow, then each organism present at tick start acts once.
        Newborns may occupy space but do not act until the next tick.
        """
        c = self.c
        self.tick += 1
        before_harvest,before_population=self.energy_eaten,len(self.agents)
        lapse=(self._summer_position() in (0,20) if c.split_reserve_accounting else not 0<=self._summer_position()<20)
        if self.expansion_pending and lapse:
            self.expansion_pending=False;self.expansion_lapsed+=1
            if self.expansion_from_deferred:
                self.expansion_from_deferred=False;self.deferred_request_lapsed+=1
        if c.deferred_development:self._review_deferred(lapse)
        self._opportunity_tick()
        if c.infrastructure!="legacy":self._facility_tick()
        rate = self.current_regrowth()
        if c.landscape=="shifting":
            flip=((self.tick-1)//c.patch_period)%2
            self.patch_mask=tuple(not x for x in self.patch_base) if flip else self.patch_base
        patchy=c.landscape!="uniform"
        for i, v in enumerate(self.food):
            draw = self.environment_rng.random()  # one draw per cell even when full
            local_rate=rate*(1.75 if self.patch_mask[i] else .25) if patchy else rate
            if draw < local_rate:
                self.renewal_attempts+=1
                if v>=c.food_capacity:self.renewal_blocked+=1
            if v < c.food_capacity and draw < local_rate:
                self.food[i] += 1
                self.energy_regrown += 1
                if patchy:
                    if self.patch_mask[i]:self.high_regrown+=1
                    else:self.low_regrown+=1
        self._coordinate()
        if c.mobilisation!="none":self._mobilisation_tick()
        ids = list(self.agents)
        self.rng.shuffle(ids)
        for aid in ids:
            a = self.agents[aid]
            a.age += 1
            self._withdraw(a)
            if c.preservation!="none":self._preservation_draw(a)
            spent = min(a.energy, c.metabolism)
            a.energy -= spent
            self.energy_spent += spent
            if a.energy == 0:
                self._die(a, True)
                continue
            if a.age >= c.max_age:
                self._die(a, False)
                continue
            remote=False
            if c.information_mode=="random":
                x,y=self.rng.choice(self._empty_neighbours(a)+[(a.x,a.y)])
            else:
                (x,y),remote=self._guided_move(a)
            if patchy:
                before=self.patch_mask[a.y*c.width+a.x];after=self.patch_mask[y*c.width+x]
                if not before and after:
                    self.uphill_moves+=1
                    if remote:self.remote_uphill_moves+=1
                elif before and not after:self.downhill_moves+=1
            del self.occupied[a.x, a.y]
            a.x, a.y = x, y
            self.occupied[x, y] = aid
            i = y * c.width + x
            eaten=self._opportunity_harvest(a) if c.opportunity_ecology!="none" else 0
            opportunity_eaten=eaten
            if c.preservation!="none":self.preservation_turns+=1
            if not eaten:
                eaten = min(self.food[i], c.intake-a.food_draw, c.max_energy - a.energy)
                self.food[i] -= eaten
            assert 0<=eaten<=min(c.intake-a.food_draw,c.max_energy-a.energy)
            a.energy += eaten
            self.energy_eaten += eaten
            if opportunity_eaten and c.preservation!="none":
                self._preservation_deposit(a,opportunity_eaten,self.opportunities[a.opportunity_target]["expiry"])
            elif c.ordinary_preservation:
                self._ordinary_deposit(a,eaten)
            if patchy:
                if self.patch_mask[i]:self.high_harvest+=eaten
                else:self.low_harvest+=eaten
            if a.plan is not None:
                self.plan_harvest+=eaten
                area=c.regional_objectives and a.plan[2]
                remote_origin=a.plan[1][2]!=a.id
                if area:
                    if self._bin_distance(x,y,a.plan[0])==0:
                        if not a.region_entered:
                            a.region_entered=True
                            self.region_entries+=1;self.region_remote_entries+=int(remote_origin)
                            self.region_first_harvest+=eaten
                        self.region_exploit_steps+=1;self.region_exploit_harvest+=eaten
                        self.region_remote_exploit_harvest+=eaten*int(remote_origin)
                        a.region_visited.add(i)
                        a.region_low_streak=a.region_low_streak+1 if eaten<c.metabolism else 0
                    if self.tick-a.plan[3]>=7:
                        if a.region_entered:
                            self.region_completions+=1;self.region_remote_completions+=int(remote_origin)
                            self.plans_arrived+=1;self.remote_plans_arrived+=int(remote_origin)
                            self.plan_arrival_harvest+=eaten
                        else:self.plan_aborts["timeout"]+=1
                        self._finish_region(a);a.plan=None
                elif i==a.plan[0]:
                    self.plans_arrived+=1
                    self.remote_plans_arrived+=int(remote_origin)
                    self.plan_arrival_harvest+=eaten
                    a.plan=None
            self._group_harvest(a,i,eaten)
            a.harvested+=eaten
            if remote:self.remote_harvest+=eaten
            self._share(a)
            eligible=a.energy>=c.birth_threshold
            if eligible:
                self.breeding_eligible+=1
                if not self._birth_permitted():self.breeding_blocked+=1
            # Preserve baseline RNG: eligible trials are drawn even outside breeding window.
            if eligible and self.rng.random() < c.birth_probability and self._birth_permitted():
                free = self._empty_neighbours(a)
                if free and self._reserve_birth_permitted():
                    x, y = self.rng.choice(free)
                    share = a.energy // 2
                    a.energy -= share
                    self._add(x, y, share, a.strategy, parent_id=a.id)
                    self.births += 1
                    if c.deferred_development:self._close_deferred("birth_closed")
                    if self.expansion_pending:
                        self.expansion_pending=False;self.expansion_fulfilled+=1
                        if self.expansion_from_deferred:
                            self.expansion_from_deferred=False;self.deferred_request_fulfilled+=1
                    self.strategy_births[a.strategy] += 1
            self._deposit(a)
            if c.information_mode!="random":
                self._send(a,self._observe(a))
        self._opportunity_end_tick()
        self._observe_winter(self.energy_eaten-before_harvest,before_population)
        if c.preservation!="none":
            self.preservation_living_agent_ticks+=len(self.agents)
            self.preservation_full_agent_ticks+=sum(sum(r[0] for r in a.food_lots)==c.preservation_capacity for a in self.agents.values())
        if patchy:
            n_high=sum(self.patch_mask[a.y*c.width+a.x] for a in self.agents.values())
            self.high_population_ticks+=n_high
            self.low_population_ticks+=len(self.agents)-n_high

    def stats(self):
        n = len(self.agents)
        deaths = self.starved + self.aged
        energy = sum(a.energy for a in self.agents.values())
        by_type = {}
        for k in TYPES:
            d = self.strategy_deaths[k]
            by_type.update({f"{k}_population": sum(a.strategy == k for a in self.agents.values()),
                            f"{k}_births": self.strategy_births[k], f"{k}_deaths": d,
                            f"{k}_mean_completed_lifespan": self.strategy_dead_age[k]/d if d else None})
        return dict(tick=self.tick, phase=self.phase(), winter_weather=self.winter_weather(), regrowth_rate=self.current_regrowth(), population=n, births=self.births, breeding_eligible=self.breeding_eligible, breeding_blocked=self.breeding_blocked,reserve_birth_attempts=self.reserve_birth_attempts,reserve_birth_shortfalls=self.reserve_birth_shortfalls,reserve_birth_blocked=self.reserve_birth_blocked,reserve_birth_stock_sum=self.reserve_birth_stock_sum,reserve_birth_target_sum=self.reserve_birth_target_sum, continuity_shortfalls=self.continuity_shortfalls, development_only_shortfalls=self.development_only_shortfalls, physical_capacity_conflicts=self.physical_capacity_conflicts, continuity_required_sum=self.continuity_required_sum, development_required_sum=self.development_required_sum, development_surplus_sum=self.development_surplus_sum, **by_type,
                    transfer_count=self.transfer_count, energy_transferred=self.energy_transferred,
                    transfer_cost=self.transfer_cost, **{f"to_{k}": self.received[k] for k in TYPES},
                    **{f"from_{k}": self.given[k] for k in TYPES},
                    reciprocal_transfers=self.reciprocal_transfers, repaid_energy=self.repaid_energy,
                    blocked_candidates=self.blocked_candidates, blocked_turns=self.blocked_turns,
                    starvation_deaths=self.starved, age_deaths=self.aged,
                    food=sum(self.food), body_energy=energy,
                    stored_energy=self.pool+sum(a.reserve for a in self.agents.values()),
                    store_holders=sum(a.reserve>0 for a in self.agents.values()),
                    pool_energy=self.pool, pool_deposited=self.pool_deposited, pool_withdrawn=self.pool_withdrawn, bequeathed=self.bequeathed,
                    protected_floor=self.protected_floor(),
                    protection_limited_requests=self.protection_limited_requests,
                    protection_withheld_energy=self.protection_withheld_energy,
                    emergency_release_count=self.emergency_release_count,
                    emergency_release_energy=self.emergency_release_energy,
                    pool_overflow_lost=self.pool_overflow_lost,
                    pool_access_population=n if self.c.storage_mode=="pooled" or (self.c.storage_mode=="hybrid" and self.c.contribution_pct>0) else 0,
                    storage_deposited=self.storage_deposited, storage_withdrawn=self.storage_withdrawn,
                    storage_cost=self.storage_cost, storage_lost=self.storage_lost,
                    deposit_count=self.deposit_count, withdraw_count=self.withdraw_count,
                    mean_energy=energy/n if n else None,
                    mean_living_age=sum(a.age for a in self.agents.values())/n if n else None,
                    mean_completed_lifespan=self.dead_age_sum/deaths if deaths else None,
                    alert_sent=self.alert_sent,alert_received=self.alert_received,alert_accepted=self.alert_accepted,alert_rejected=self.alert_rejected,
                    joint_formed=self.joint_formed,joint_ended=self.joint_ended,joint_actions=self.joint_actions,joint_arrivals=self.joint_arrivals,
                    joint_harvest=self.joint_harvest,joint_arrival_delay=self.joint_arrival_delay,joint_harvest_delay=self.joint_harvest_delay,joint_harvest_first=self.joint_harvest_first,
                    facility_setup=self.facility_setup,facility_reuse=self.facility_reuse,facility_cross_user=self.facility_cross_user,
                    facility_reimbursed=self.facility_reimbursed,facility_processed=self.facility_processed,facility_capacity_closed=self.facility_capacity_closed,
                    facility_expiry_closed=self.facility_expiry_closed,facility_active=len(self.active_facilities),
                    preservation_deposited=self.preservation_deposited,preservation_consumed=self.preservation_consumed,
                    preservation_expired=self.preservation_expired,preservation_lost=self.preservation_lost,preservation_cost=self.preservation_cost,
                    preservation_deposits=self.preservation_deposits,preservation_withdrawals=self.preservation_withdrawals,
                    preservation_aged_consumed=self.preservation_aged_consumed,preservation_age_sum=self.preservation_age_sum,
                    preservation_starvation_averted=self.preservation_starvation_averted,
                    preservation_turns=self.preservation_turns,preservation_opportunity_turns=self.preservation_opportunity_turns,preservation_small_harvest=self.preservation_small_harvest,
                    preservation_eligible=self.preservation_eligible,preservation_capacity_bound=self.preservation_capacity_bound,preservation_affordability_bound=self.preservation_affordability_bound,preservation_facility_bound=self.preservation_facility_bound,
                    preservation_capacity_lost_units=self.preservation_capacity_lost_units,preservation_affordability_lost_units=self.preservation_affordability_lost_units,
                    preservation_peak_inventory=self.preservation_peak_inventory,preservation_full_agent_ticks=self.preservation_full_agent_ticks,preservation_living_agent_ticks=self.preservation_living_agent_ticks,
                    preservation_stock=sum(r[0] for a in self.agents.values() for r in a.food_lots),
                    actual_consumption=self.energy_eaten-self.preservation_deposited+self.preservation_consumed,
                    opportunity_pulses=len(self.pulse_records),
                    opportunity_residual=sum(r["stock"] for r in self.opportunities.values()),
                    risk_previous_gap=self.risk_previous_gap,risk_checks=self.risk_checks,risk_raised=self.risk_raised,risk_extra_units=self.risk_extra_units,
                    forecast_observations=self.forecast_observations,forecast_harvest=self.forecast_harvest,forecast_exposure=self.forecast_exposure,forecast_gap=self.forecast_gap,forecast_checks=self.forecast_checks,forecast_reduced=self.forecast_reduced,forecast_avoided_units=self.forecast_avoided_units,
                    expansion_pending=int(self.expansion_pending),expansion_requests=self.expansion_requests,infeasible_issuance_candidates=self.infeasible_issuance_candidates,infeasible_requests_issued=self.infeasible_requests_issued,infeasible_requests_suppressed=self.infeasible_requests_suppressed,infeasible_active_checks=self.infeasible_active_checks,infeasible_active_extra_units=self.infeasible_active_extra_units,deferred_pending=int(self.deferred_pending),deferred_created=self.deferred_created,deferred_coalesced=self.deferred_coalesced,deferred_reviews=self.deferred_reviews,deferred_activated=self.deferred_activated,deferred_ready=self.deferred_ready,deferred_merged=self.deferred_merged,deferred_birth_closed=self.deferred_birth_closed,deferred_expired=self.deferred_expired,deferred_extinct=self.deferred_extinct,deferred_request_pending=int(self.expansion_from_deferred),deferred_request_fulfilled=self.deferred_request_fulfilled,deferred_request_lapsed=self.deferred_request_lapsed,deferred_request_active_checks=self.deferred_request_active_checks,deferred_request_extra_units=self.deferred_request_extra_units,expansion_fulfilled=self.expansion_fulfilled,expansion_lapsed=self.expansion_lapsed,expansion_active_checks=self.expansion_active_checks,expansion_extra_net_units=self.expansion_extra_net_units,target_allocation_checks=self.target_allocation_checks,target_allocation_limited=self.target_allocation_limited,target_allocation_units=self.target_allocation_units,target_stock_sum=self.target_stock_sum,target_requirement_sum=self.target_requirement_sum,rotation_units=self.rotation_units,rotation_events=self.rotation_events,rotation_only_cost=self.rotation_only_cost,rotation_remaining_life=self.rotation_remaining_life,ordinary_policy_blocked=self.ordinary_policy_blocked,ordinary_deposited=self.ordinary_deposited,ordinary_consumed=self.ordinary_consumed,ordinary_expired=self.ordinary_expired,ordinary_lost=self.ordinary_lost,ordinary_cost=self.ordinary_cost,ordinary_deposits=self.ordinary_deposits,ordinary_eligible=self.ordinary_eligible,ordinary_stock=sum(r[0] for a in self.agents.values() for r in a.food_lots if len(r)==5),
                    ordinary_harvest=self.energy_eaten-self.opportunity_recovered,
                    opportunity_input=self.opportunity_input,
                    opportunity_recovered=self.opportunity_recovered,
                    opportunity_expired=self.opportunity_expired,
                    opportunity_actions=self.opportunity_actions,
                    opportunity_remote_actions=self.opportunity_remote_actions,
                    opportunity_harvest_actions=self.opportunity_harvest_actions,
                    opportunity_reports_sent=self.opportunity_reports_sent,
                    opportunity_reports_received=self.opportunity_reports_received,
                    opportunity_reports_used=self.opportunity_reports_used,
                    opportunity_commitments=self.opportunity_commitments,
                    opportunity_commitment_ends=self.opportunity_commitment_ends,
                    opportunity_multi_site_ticks=self.opportunity_multi_site_ticks,
                    opportunity_multi_pulse_ticks=self.opportunity_multi_pulse_ticks,
                    opportunity_multi_pulses=self.opportunity_multi_pulses,
                    renewal_attempts=self.renewal_attempts,renewal_blocked=self.renewal_blocked,
                    energy_eaten=self.energy_eaten, energy_regrown=self.energy_regrown,
                    energy_spent=self.energy_spent, energy_lost=self.energy_lost,
                    messages_sent=self.messages_sent,messages_received=self.messages_received,
                    messages_dropped=self.messages_dropped,message_energy=self.message_energy,
                    novel_reports=self.novel_reports,redundant_reports=self.redundant_reports,
                    region_objectives_started=self.region_objectives_started,region_objectives_remote=self.region_objectives_remote,
                    region_started_inside=self.region_started_inside,region_entries=self.region_entries,region_remote_entries=self.region_remote_entries,
                    region_completions=self.region_completions,region_remote_completions=self.region_remote_completions,
                    region_exploit_steps=self.region_exploit_steps,region_exploit_harvest=self.region_exploit_harvest,
                    region_remote_exploit_harvest=self.region_remote_exploit_harvest,region_first_harvest=self.region_first_harvest,
                    region_unique_terminated=self.region_unique_terminated,region_terminated=self.region_terminated,
                    forward_evaluations=self.forward_evaluations,forward_candidates=self.forward_candidates,
                    forward_selected=self.forward_selected,forward_remote=self.forward_remote,forward_regional=self.forward_regional,
                    forward_distance_sum=self.forward_distance_sum,forward_local_sum=self.forward_local_sum,forward_return_sum=self.forward_return_sum,
                    plans_started=self.plans_started,remote_plans_started=self.remote_plans_started,
                    plan_steps=self.plan_steps,remote_plan_steps=self.remote_plan_steps,
                    plan_override_steps=self.plan_override_steps,remote_plan_override_steps=self.remote_plan_override_steps,
                    plans_arrived=self.plans_arrived,remote_plans_arrived=self.remote_plans_arrived,
                    plan_harvest=self.plan_harvest,plan_arrival_harvest=self.plan_arrival_harvest,
                    plan_deaths=self.plan_deaths,plans_active=sum(a.plan is not None for a in self.agents.values()),
                    **{"plan_abort_"+k:v for k,v in self.plan_aborts.items()},
                    send_distance_sum=self.send_distance_sum,raw_receive_distance_sum=self.raw_receive_distance_sum,
                    region_receive_distance_sum=self.region_receive_distance_sum,raw_beyond_sensing=self.raw_beyond_sensing,
                    region_beyond_sensing=self.region_beyond_sensing,region_novel_reports=self.region_novel_reports,
                    remote_target_distance_sum=self.remote_target_distance_sum,remote_target_beyond_sensing=self.remote_target_beyond_sensing,
                    message_billing_events=self.message_billing_events,
                    message_dead_remainders=self.message_dead_remainders,
                    group_renewals=self.group_renewals,
                    coordination_energy=self.coordination_energy,
                    group_formed=self.group_formed,
                    group_ended=self.group_ended,
                    group_actions=self.group_actions,
                    group_local_actions=self.group_local_actions,
                    group_harvest=self.group_harvest,
                    group_overrides=self.group_overrides,
                    group_overlap=self.group_overlap,
                    group_unique=self.group_unique,
                    group_lifetime=self.group_lifetime,
                    groups_active=len(self.agreements),
                    verification_checks=self.verification_checks,
                    verification_abs_error=self.verification_abs_error,
                    verification_signed_error=self.verification_signed_error,
                    verification_faithful=self.verification_faithful,
                    verification_inflate=self.verification_inflate,
                    verification_faithful_error=self.verification_faithful_error,
                    verification_inflate_error=self.verification_inflate_error,
                    calibration_evaluations=self.calibration_evaluations,
                    calibration_with_evidence=self.calibration_with_evidence,
                    calibration_source_evidence=self.calibration_source_evidence,
                    calibration_delta=self.calibration_delta,
                    calibration_abs_delta=self.calibration_abs_delta,
                    semantic_sent=self.semantic_sent,semantic_modified=self.semantic_modified,
                    semantic_abs_error=self.semantic_abs_error,semantic_signed_error=self.semantic_signed_error,
                    raw_receipt_abs_error=self.raw_receipt_abs_error,raw_receipt_signed_error=self.raw_receipt_signed_error,
                    region_receipt_abs_error=self.region_receipt_abs_error,region_receipt_signed_error=self.region_receipt_signed_error,
                    region_reports_sent=self.region_reports_sent,region_reports_received=self.region_reports_received,
                    region_choices=self.region_choices,remote_region_choices=self.remote_region_choices,
                    report_accuracy=self.report_accuracy,report_accuracy_checks=self.report_accuracy_checks,
                    report_age_sum=self.report_age_sum,remote_choices=self.remote_choices,
                    remote_changed_choices=self.remote_changed_choices,remote_target_food=self.remote_target_food,
                    remote_target_reported=self.remote_target_reported,remote_target_age=self.remote_target_age,
                    remote_harvest=self.remote_harvest,movement_decisions=self.movement_decisions,
                    known_cell_sum=self.known_cell_sum,remote_known_cell_sum=self.remote_known_cell_sum,
                    high_regrown=self.high_regrown,low_regrown=self.low_regrown,
                    high_harvest=self.high_harvest,low_harvest=self.low_harvest,
                    uphill_moves=self.uphill_moves,downhill_moves=self.downhill_moves,
                    remote_uphill_moves=self.remote_uphill_moves,remote_high_targets=self.remote_high_targets,
                    high_population_ticks=self.high_population_ticks,low_population_ticks=self.low_population_ticks,
                    high_patch_population=sum(self.patch_mask[a.y*self.c.width+a.x] for a in self.agents.values()) if self.c.landscape!="uniform" else None,
                    high_patch_food=sum(v for i,v in enumerate(self.food) if self.patch_mask[i]) if self.c.landscape!="uniform" else None)

    def check(self):
        assert len(self.occupied) == len(self.agents)
        assert all(self.occupied[a.x, a.y] == a.id and 0 < a.energy <= self.c.max_energy
                   and 0 <= a.age < self.c.max_age
                   and 0 <= a.x < self.c.width and 0 <= a.y < self.c.height
                   for a in self.agents.values())
        assert all(0 <= v <= self.c.food_capacity for v in self.food)
        assert 0<=self.reserve_birth_blocked<=self.reserve_birth_shortfalls<=self.reserve_birth_attempts
        if self.c.split_reserve_accounting:
            assert self.continuity_shortfalls+self.development_only_shortfalls==self.reserve_birth_shortfalls
            assert 0<=self.physical_capacity_conflicts<=self.reserve_birth_shortfalls
        if self.c.ordinary_preservation:assert self.reserve_birth_attempts==self.births+self.reserve_birth_blocked
        assert len(self.agents) == self.c.initial_population + self.births - self.starved - self.aged
        assert sum(self.food) == self.initial_food + self.energy_regrown - self.energy_eaten+self.opportunity_recovered
        assert self.opportunity_input==self.opportunity_recovered+self.opportunity_expired+sum(r["stock"] for r in self.opportunities.values())
        assert self.opportunity_input==sum(r["input"] for r in self.pulse_records)
        assert self.renewal_attempts==self.energy_regrown+self.renewal_blocked
        assert self.opportunity_reports_used<=self.opportunity_reports_received<=self.opportunity_reports_sent<=self.messages_sent
        assert self.alert_accepted+self.alert_rejected==self.alert_received<=self.alert_sent
        assert self.joint_formed==self.joint_ended+len(self.groups)
        assert all(len(g["slots"])>=2 and all(self.mobilised.get(aid)==gid and aid in self.agents for aid in g["slots"]) for gid,g in self.groups.items())
        assert sum(len(g["slots"]) for g in self.groups.values())==len(self.mobilised)
        assert self.joint_harvest<=self.opportunity_recovered
        assert self.opportunity_harvest_actions<=self.opportunity_actions<=self.movement_decisions
        assert self.opportunity_remote_actions<=self.opportunity_actions
        assert self.opportunity_commitments==self.opportunity_commitment_ends+sum(a.opportunity_commitment is not None for a in self.agents.values())
        assert all(0<=r["stock"]<=self.pulse_records[r["pulse"]]["input"] and self.tick<r["expiry"] for r in self.opportunities.values())
        assert all(0 <= a.reserve <= self.private_capacity() for a in self.agents.values())
        assert 0 <= self.pool <= self.pool_capacity()
        assert self.pool == 0 or self.c.storage_mode in ("pooled","hybrid")
        assert self.c.storage_mode != "pooled" or all(a.reserve == 0 for a in self.agents.values())
        assert self.pool+sum(a.reserve for a in self.agents.values()) == (
            self.storage_deposited-self.storage_withdrawn-self.storage_lost
            -self.withdraw_count*self.c.storage_withdraw_cost)
        assert self.storage_cost == (self.deposit_count*self.c.storage_deposit_cost+
                                     self.withdraw_count*self.c.storage_withdraw_cost)
        preserved=sum(r[0] for a in self.agents.values() for r in a.food_lots)
        assert self.preservation_deposited==self.preservation_consumed+self.preservation_expired+self.preservation_lost+preserved
        ordinary_stock=sum(r[0] for a in self.agents.values() for r in a.food_lots if len(r)==5)
        assert self.ordinary_deposited==self.ordinary_consumed+self.ordinary_expired+self.ordinary_lost+ordinary_stock
        assert self.ordinary_deposited<=self.energy_eaten-self.opportunity_recovered
        assert self.expansion_requests==self.expansion_fulfilled+self.expansion_lapsed+int(self.expansion_pending)
        assert self.infeasible_issuance_candidates==self.infeasible_requests_issued+self.infeasible_requests_suppressed
        assert self.deferred_created==self.deferred_activated+self.deferred_ready+self.deferred_merged+self.deferred_birth_closed+self.deferred_expired+self.deferred_extinct+int(self.deferred_pending)
        assert self.deferred_activated==self.deferred_request_fulfilled+self.deferred_request_lapsed+int(self.expansion_from_deferred)
        assert not self.expansion_from_deferred or self.expansion_pending
        assert 0<=self.deferred_request_extra_units<=2*self.deferred_request_active_checks<=2*self.expansion_active_checks
        assert self.deferred_request_extra_units<=self.expansion_extra_net_units
        if self.c.deferred_development:assert self.deferred_created+self.deferred_coalesced==self.infeasible_requests_suppressed
        else:assert self.deferred_created==self.deferred_coalesced==0
        assert 0<=self.infeasible_requests_issued<=self.expansion_requests
        assert 0<=self.infeasible_active_extra_units<=2*self.infeasible_active_checks<=2*self.expansion_active_checks
        if self.c.feasible_expansion_requests:assert self.infeasible_requests_issued==0
        else:assert self.infeasible_requests_suppressed==0
        assert 0<=self.expansion_extra_net_units<=2*self.expansion_active_checks<=2*self.target_allocation_checks
        assert 0<=self.target_allocation_limited<=self.target_allocation_checks
        assert self.target_allocation_limited<=self.target_allocation_units<=2*self.target_allocation_limited
        assert 0<=self.rotation_events<=self.ordinary_deposits and self.rotation_events<=self.rotation_units<=2*self.rotation_events
        assert self.rotation_units<=min(self.ordinary_deposited,self.preservation_consumed) and 0<=self.rotation_only_cost<=self.ordinary_cost
        assert self.ordinary_deposits+self.ordinary_policy_blocked<=self.ordinary_eligible
        assert self.ordinary_cost==(1+self.c.preservation_surcharge)*self.ordinary_deposits
        assert self.preservation_deposited-self.ordinary_deposited<=self.opportunity_recovered and self.preservation_aged_consumed<=self.preservation_consumed
        if self.c.infrastructure=="legacy":
            assert self.preservation_cost==(1+self.c.preservation_surcharge)*self.preservation_deposits
        else:
            assert self.preservation_cost==2*self.facility_setup+self.c.preservation_surcharge*(self.preservation_deposits-self.ordinary_deposits)+self.ordinary_cost
            assert self.facility_setup==len(self.facilities)
            assert self.facility_processed==self.preservation_deposited-self.ordinary_deposited
            assert self.facility_setup==self.facility_capacity_closed+self.facility_expiry_closed+len(self.active_facilities)
            assert self.preservation_deposits==self.facility_setup+self.facility_reuse+self.ordinary_deposits
            assert self.facility_cross_user<=self.facility_reuse and self.facility_reimbursed<=self.facility_cross_user
            assert all(0<f["used"]<=8 and f["uses"]>=len(f["users"]) and f["reimbursed"]<=1 for f in self.facilities)
            if self.c.infrastructure=="private":assert self.facility_cross_user==self.facility_reimbursed==0
        assert all(sum(r[0] for r in a.food_lots)<=self.c.preservation_capacity and all(r[0]>0 and r[3]>self.tick and r[1]<=self.tick and r[2]>=r[1] and r[3]>=r[2] for r in a.food_lots) and 0<=a.food_draw<=self.c.intake for a in self.agents.values())
        assert self.pool+sum(a.energy+a.reserve for a in self.agents.values())+preserved == (
            self.initial_body_energy + self.energy_eaten - self.energy_spent - self.energy_lost
            - self.transfer_cost - self.storage_cost - self.storage_lost - self.message_energy - self.coordination_energy - self.preservation_cost - self.preservation_expired - self.preservation_lost)
        if self.c.landscape!="uniform":
            assert self.high_regrown+self.low_regrown==self.energy_regrown
            assert self.high_harvest+self.low_harvest==self.energy_eaten
            assert self.remote_uphill_moves<=self.uphill_moves and self.remote_high_targets<=self.remote_choices
        assert self.message_energy==self.message_billing_events*self.c.message_cost
        assert self.messages_sent==self.message_billing_events*self.c.message_cost_interval+self.message_dead_remainders+sum(a.messages_sent%self.c.message_cost_interval for a in self.agents.values())
        assert self.messages_received+self.messages_dropped<=self.messages_sent
        assert self.novel_reports+self.redundant_reports==self.report_accuracy_checks<=self.messages_received
        assert self.coordination_energy==2*self.c.coordination_cost*self.group_formed
        assert self.c.persistent_agreements or self.group_renewals==0
        assert self.group_formed==self.group_ended+len(self.agreements)
        assert self.group_unique<=self.group_local_actions<=self.group_actions
        assert self.group_overlap<=self.group_local_actions and self.group_overrides<=self.group_actions
        assert self.group_harvest<=self.energy_eaten
        assert all(a.agreement is None and a.partner is None or (
            a.agreement in self.agreements and a.partner in self.agents and
            self.agents[a.partner].partner==a.id and self.agents[a.partner].agreement==a.agreement)
            for a in self.agents.values())
        assert self.verification_faithful+self.verification_inflate<=self.verification_checks
        assert self.calibration_source_evidence<=self.calibration_with_evidence<=self.calibration_evaluations
        assert abs(self.calibration_delta)<=self.calibration_abs_delta+1e-6
        assert all(len(a.verification)<=24 and len(a.pooled_residuals)<=12 and len(a.source_residuals)<=12 and all(len(v)<=6 for v in a.source_residuals.values()) for a in self.agents.values())
        assert self.semantic_modified<=self.semantic_sent<=self.messages_sent-self.messages_dropped
        assert abs(self.semantic_signed_error)<=self.semantic_abs_error+1e-6<=2*self.semantic_modified+1e-6
        assert abs(self.raw_receipt_signed_error)<=self.raw_receipt_abs_error+1e-6
        assert abs(self.region_receipt_signed_error)<=self.region_receipt_abs_error+1e-6
        assert self.report_accuracy<=self.report_accuracy_checks
        assert self.region_completions<=self.region_entries<=self.region_objectives_started<=self.plans_started
        assert self.region_remote_completions<=self.region_remote_entries<=self.region_objectives_remote<=self.region_objectives_started
        if self.c.regional_objectives:
            assert self.region_objectives_started==self.region_terminated+sum(a.plan is not None and a.plan[2] for a in self.agents.values())
        else:assert self.region_objectives_started==0
        assert self.region_started_inside<=self.region_objectives_started
        assert self.region_exploit_steps<=self.plan_steps and self.region_remote_exploit_harvest<=self.region_exploit_harvest<=self.plan_harvest
        assert self.forward_selected<=self.forward_candidates and self.forward_selected<=self.forward_evaluations
        assert self.forward_remote<=self.forward_selected and self.forward_regional<=self.forward_selected
        assert 2*self.forward_selected<=self.forward_distance_sum<=7*self.forward_selected
        assert self.forward_return_sum+1e-6>=self.forward_local_sum+2*self.forward_selected
        assert not self.c.forward_evaluation or self.forward_selected==self.plans_started
        assert self.plans_started==self.plans_arrived+self.plan_deaths+sum(self.plan_aborts.values())+sum(a.plan is not None for a in self.agents.values())
        assert self.remote_plans_arrived<=self.remote_plans_started<=self.plans_started<=self.plan_steps<=self.movement_decisions
        assert self.remote_plan_override_steps<=self.plan_override_steps<=self.plan_steps
        assert self.remote_plan_steps<=self.plan_steps and self.plan_arrival_harvest<=self.plan_harvest<=self.energy_eaten
        assert self.messages_sent<=self.send_distance_sum<=self.messages_sent*self.c.message_range
        assert self.raw_beyond_sensing<=self.report_accuracy_checks
        assert self.region_beyond_sensing<=self.region_reports_received and self.region_novel_reports<=self.region_reports_received
        assert self.remote_target_beyond_sensing<=self.remote_choices
        assert self.region_reports_received<=self.region_reports_sent<=self.messages_sent
        assert self.remote_region_choices<=self.region_choices<=self.movement_decisions
        assert all(len(a.region_samples)<=8 and len(a.region_reports)<=8 and all(len(v)<=12 for v in a.region_samples.values()) for a in self.agents.values())
        assert self.remote_changed_choices<=self.remote_choices<=self.movement_decisions
        assert all(len(a.knowledge)<=self.c.memory_capacity and len(a.inbox)<=8 for a in self.agents.values())
        assert self.energy_transferred == sum(self.received.values()) == sum(self.given.values())
        assert self.transfer_cost == self.c.share_cost * self.transfer_count
        assert self.given["independent"] == 0
        assert 0 <= self.repaid_energy <= self.given["reciprocal"]
        for k in TYPES:
            assert sum(a.strategy == k for a in self.agents.values()) == (
                self.initial_counts[k] + self.strategy_births[k] - self.strategy_deaths[k])
        for a in self.agents.values():
            assert a.strategy == "reciprocal" or not a.balance
            for bid, balance in a.balance.items():
                assert bid != a.id and bid in self.agents
                b = self.agents[bid]
                if b.strategy == "reciprocal":
                    assert b.balance.get(a.id, 0) == -balance

    def frame(self):
        return dict(stats=self.stats(), food=self.food.copy(), patch_mask=list(self.patch_mask) if self.c.landscape!="uniform" else None,
                    agents=[[a.x, a.y, a.energy, a.age, a.strategy, a.reserve] for a in self.agents.values()],
                    facility_sites=[[r["x"],r["y"],8-self.facilities[i]["used"]] for (sid,_),i in self.active_facilities.items() if (r:=self.opportunities.get(sid)) is not None],
                    joint_slots=[[self.agents[aid].x,self.agents[aid].y,q[0],q[1]] for g in self.groups.values() for aid,q in g["slots"].items()],
                    opportunities=[[r["x"],r["y"],r["stock"],r["expiry"]] for r in self.opportunities.values() if r["stock"]>0])


def simulate(config, seed, steps, sample_every=1, frames=False, verify=False, world_class=World):
    if steps < 0 or sample_every < 1:
        raise ValueError("steps must be nonnegative and sample_every positive")
    world = world_class(config, seed)
    history = [world.stats()]
    snapshots = [world.frame()] if frames else []
    peak = len(world.agents)
    extinction = 0 if not world.agents else None
    for _ in range(steps):
        world.step()
        if verify:
            world.check()
        peak = max(peak, len(world.agents))
        if extinction is None and not world.agents:
            extinction = world.tick
        if world.tick % sample_every == 0 or world.tick == steps:
            history.append(world.stats())
            if frames:
                snapshots.append(world.frame())
    result=dict(version=VERSION, seed=seed, config=asdict(config), steps=steps,
                sample_every=sample_every, peak_population=peak,
                extinction_tick=extinction, survived_horizon=extinction is None,
                history=history, frames=snapshots, founders=world.founder_outcomes(), opportunities=world.opportunity_outcomes(), alerts=world.alert_events, joint_events=world.joint_outcomes(), facilities=world.facility_outcomes())
    if hasattr(world,"lifetime_outcomes"):result["lifetimes"]=world.lifetime_outcomes()
    return result

