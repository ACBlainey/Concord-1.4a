"""V051 recipient-addressed admission history and passive coverage observer."""
from observe import ObservedWorld
from conditional import ConditionalWorld, reason, remember

class CoverageMixin:
    def __init__(self, config, seed):
        self.region_pairs=set()
        self.opportunity_pairs=set()
        self.region_recipients=set()
        self.opportunity_recipients=set()
        self.valid_region_receipts=0
        self.valid_opportunity_receipts=0
        self.coverage_population_ticks=0
        self.covered_agent_ticks=0
        self.fresh_region_record_ticks=0
        self.fresh_region_age_sum=0
        super().__init__(config,seed)

    def _receive(self,a):
        for delivery,r in a.inbox:
            if delivery<=self.tick and r is not None and r[0]=="region" and self.tick-r[3]<=20:
                self.valid_region_receipts+=1
                self.region_pairs.add((a.id,r[1]))
                self.region_recipients.add(a.id)
        super()._receive(a)

    def _opportunity_move(self,a,observed,choices):
        for delivery,r in a.opportunity_inbox:
            if delivery<=self.tick and r[5]>self.tick and self.c.opportunity_policy!="local":
                self.valid_opportunity_receipts+=1
                self.opportunity_pairs.add((a.id,r[0]))
                self.opportunity_recipients.add(a.id)
        return super()._opportunity_move(a,observed,choices)

    def step(self):
        super().step()
        self.coverage_population_ticks+=len(self.agents)
        for a in self.agents.values():
            fresh=[self.tick-r[1] for r in a.region_reports.values() if self.tick-r[1]<=20]
            self.covered_agent_ticks+=bool(fresh)
            self.fresh_region_record_ticks+=len(fresh)
            self.fresh_region_age_sum+=sum(fresh)

    def check(self):
        super().check()
        assert self.valid_region_receipts==self.region_reports_received
        assert self.valid_opportunity_receipts<=self.opportunity_reports_received
        assert len(self.region_recipients)<=len(self.region_pairs)<=self.valid_region_receipts
        assert len(self.opportunity_recipients)<=len(self.opportunity_pairs)<=self.valid_opportunity_receipts
        assert self.covered_agent_ticks<=self.coverage_population_ticks
        assert self.covered_agent_ticks<=self.fresh_region_record_ticks<=8*self.covered_agent_ticks
        assert self.fresh_region_age_sum<=20*self.fresh_region_record_ticks

    def stats(self):
        return dict(super().stats(),valid_region_receipts=self.valid_region_receipts,
            valid_opportunity_receipts=self.valid_opportunity_receipts,region_pairs=len(self.region_pairs),
            opportunity_pairs=len(self.opportunity_pairs),region_recipients=len(self.region_recipients),
            opportunity_recipients=len(self.opportunity_recipients),coverage_population_ticks=self.coverage_population_ticks,
            covered_agent_ticks=self.covered_agent_ticks,fresh_region_record_ticks=self.fresh_region_record_ticks,
            fresh_region_age_sum=self.fresh_region_age_sum)

class CoveragePeriodic(CoverageMixin,ObservedWorld): pass
class CoverageConditional(CoverageMixin,ConditionalWorld): pass

class ScheduledWorld(CoverageMixin,ObservedWorld):
    addressed=False
    REASONS=ConditionalWorld.REASONS
    def __init__(self,config,seed):
        assert config.information_mode=="truthful" and config.report_kind=="region"
        assert config.report_distortion=="none"
        self.sent_ledger={}
        self.gate={k:0 for k in ("slots","energy_blocked","no_payload","no_recipient","no_change","triggered","attempted","admitted","dropped",*self.REASONS)}
        self.max_region_ledger=self.max_opportunity_ledger=self.ledger_evictions=0
        super().__init__(config,seed)

    def _die(self,a,starvation):
        self.sent_ledger.pop(a.id,None)
        super()._die(a,starvation)

    def _key(self,recipient,topic):
        return (recipient,topic) if self.addressed else topic

    def _remember_admission(self,ledger,key,value,obs_tick):
        self.ledger_evictions+=int(key not in ledger and len(ledger)==8)
        remember(ledger,key,value,obs_tick,self.tick)

    def _send(self,a,observed):
        c=self.c
        if (self.tick+a.id)%c.message_period:return
        g=self.gate;g["slots"]+=1
        due=(a.messages_sent+1)%c.message_cost_interval==0
        charge=c.message_cost if due else 0
        if a.energy<=c.metabolism+charge:
            g["energy_blocked"]+=1;return
        estimates=self._estimates(a)
        top=max(estimates.items(),key=lambda kv:(kv[1][0],kv[1][1],-kv[0])) if estimates else None
        visible=[r for r in self._opportunity_observations(a) if r[3]>0] if c.opportunity_ecology!="none" else []
        opp=max(visible,key=lambda r:(r[3],-r[0])) if visible else None
        if top is None and opp is None:
            g["no_payload"]+=1;return
        candidates=[]
        if c.message_range>4:
            candidates=[bid for (x,y),bid in sorted(self.occupied.items()) if bid!=a.id and abs(x-a.x)+abs(y-a.y)<=c.message_range]
        else:
            for dx in range(-c.message_range,c.message_range+1):
                for dy in range(-(c.message_range-abs(dx)),c.message_range-abs(dx)+1):
                    bid=self.occupied.get((a.x+dx,a.y+dy))
                    if bid is not None and bid!=a.id:candidates.append(bid)
        if not candidates:
            g["no_recipient"]+=1;return
        b=self.agents[self.message_rng.choice(candidates)]
        regions,sites=self.sent_ledger.setdefault(a.id,({},{}))
        rk=self._key(b.id,top[0]) if top else None
        ok=self._key(b.id,opp[0]) if opp else None
        ot=reason(sites,ok,opp[3],opp[4],self.tick,8,5) if opp else None
        rt=reason(regions,rk,top[1][0],top[1][1],self.tick,1,10) if top else None
        trigger=("opportunity_"+ot if ot else "region_"+rt if rt else None)
        if trigger is None:
            g["no_change"]+=1;return
        g["triggered"]+=1;g[trigger]+=1;g["attempted"]+=1
        self.send_distance_sum+=abs(b.x-a.x)+abs(b.y-a.y)
        a.energy-=charge
        self.message_energy+=charge;a.message_energy+=charge
        self.message_billing_events+=int(due)
        self.messages_sent+=1;a.messages_sent+=1
        if sum(t==self.tick+1 for t,_ in b.inbox)>=4:
            self.messages_dropped+=1;g["dropped"]+=1;return
        report=None
        if top:
            region,(food,tick,count,source)=top
            report=self._distort(("region",region,food,tick,count,source))
            self.region_reports_sent+=1
        b.inbox.append((self.tick+1,report))
        if opp:
            b.opportunity_inbox.append((self.tick+1,opp))
            self.opportunity_reports_sent+=1
        g["admitted"]+=1
        if top:self._remember_admission(regions,rk,top[1][0],top[1][1])
        if opp:self._remember_admission(sites,ok,opp[3],opp[4])
        self.max_region_ledger=max(self.max_region_ledger,len(regions))
        self.max_opportunity_ledger=max(self.max_opportunity_ledger,len(sites))

    def check(self):
        super().check()
        g=self.gate
        assert g["slots"]==sum(g[k] for k in ("energy_blocked","no_payload","no_recipient","no_change","triggered"))
        assert g["triggered"]==g["attempted"]==sum(g[k] for k in self.REASONS)
        assert g["attempted"]==self.messages_sent==g["admitted"]+g["dropped"]
        assert g["dropped"]==self.messages_dropped
        assert self.max_region_ledger<=8 and self.max_opportunity_ledger<=8
        assert self.sent_ledger.keys()<=self.agents.keys()

    def stats(self):
        return dict(super().stats(),**{"gate_"+k:v for k,v in self.gate.items()},
                    max_region_ledger=self.max_region_ledger,max_opportunity_ledger=self.max_opportunity_ledger,
                    ledger_evictions=self.ledger_evictions)

class AddressedWorld(ScheduledWorld):
    addressed=True
