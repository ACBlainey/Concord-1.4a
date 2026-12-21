"""V052 bounded one-hop local multicast with separate emission and copy counters."""
from addressed import ScheduledWorld,CoverageMixin
from conditional import reason

class GroupWorld(ScheduledWorld):
    fanout=1
    def __init__(self,config,seed):
        assert config.message_cost==0 and config.report_distortion=="none"
        self.group_events=self.group_all_admitted=self.group_some_admitted=self.group_none_admitted=0
        self.max_attempted_copies=0
        super().__init__(config,seed)

    def _select_group(self,a):
        c=self.c
        if c.message_range>4:
            candidates=[bid for (x,y),bid in sorted(self.occupied.items()) if bid!=a.id and abs(x-a.x)+abs(y-a.y)<=c.message_range]
        else:
            candidates=[bid for dx in range(-c.message_range,c.message_range+1) for dy in range(-(c.message_range-abs(dx)),c.message_range-abs(dx)+1) if (bid:=self.occupied.get((a.x+dx,a.y+dy))) is not None and bid!=a.id]
        selected=[]
        for _ in range(min(self.fanout,len(candidates))):
            bid=self.message_rng.choice(candidates)
            candidates.remove(bid)
            selected.append(bid)
        return selected

    def _send(self,a,observed):
        c=self.c
        if (self.tick+a.id)%c.message_period:return
        g=self.gate;g["slots"]+=1
        if a.energy<=c.metabolism:
            g["energy_blocked"]+=1;return
        estimates=self._estimates(a)
        top=max(estimates.items(),key=lambda kv:(kv[1][0],kv[1][1],-kv[0])) if estimates else None
        visible=[r for r in self._opportunity_observations(a) if r[3]>0] if c.opportunity_ecology!="none" else []
        opp=max(visible,key=lambda r:(r[3],-r[0])) if visible else None
        if top is None and opp is None:
            g["no_payload"]+=1;return
        recipients=self._select_group(a)
        if not recipients:
            g["no_recipient"]+=1;return
        regions,sites=self.sent_ledger.setdefault(a.id,({},{}))
        rk=top[0] if top else None;ok=opp[0] if opp else None
        ot=reason(sites,ok,opp[3],opp[4],self.tick,8,5) if opp else None
        rt=reason(regions,rk,top[1][0],top[1][1],self.tick,1,10) if top else None
        trigger=("opportunity_"+ot if ot else "region_"+rt if rt else None)
        if trigger is None:
            g["no_change"]+=1;return
        g["triggered"]+=1;g[trigger]+=1
        self.group_events+=1;self.max_attempted_copies=max(self.max_attempted_copies,len(recipients))
        admitted=0
        # One sender emission, multiple distinct attempted deliveries; physical counters per copy.
        for bid in recipients:
            b=self.agents[bid]
            due=(a.messages_sent+1)%c.message_cost_interval==0
            self.send_distance_sum+=abs(b.x-a.x)+abs(b.y-a.y)
            self.message_billing_events+=int(due)
            self.messages_sent+=1;a.messages_sent+=1;g["attempted"]+=1
            if sum(t==self.tick+1 for t,_ in b.inbox)>=4:
                self.messages_dropped+=1;g["dropped"]+=1;continue
            report=None
            if top:
                region,(food,tick,count,source)=top
                report=self._distort(("region",region,food,tick,count,source))
                self.region_reports_sent+=1
            b.inbox.append((self.tick+1,report))
            if opp:
                b.opportunity_inbox.append((self.tick+1,opp))
                self.opportunity_reports_sent+=1
            g["admitted"]+=1;admitted+=1
        if admitted:
            self.group_all_admitted+=int(admitted==len(recipients))
            self.group_some_admitted+=int(admitted<len(recipients))
            if top:self._remember_admission(regions,rk,top[1][0],top[1][1])
            if opp:self._remember_admission(sites,ok,opp[3],opp[4])
            self.max_region_ledger=max(self.max_region_ledger,len(regions))
            self.max_opportunity_ledger=max(self.max_opportunity_ledger,len(sites))
        else:self.group_none_admitted+=1

    def check(self):
        CoverageMixin.check(self)
        g=self.gate
        assert g["slots"]==sum(g[k] for k in ("energy_blocked","no_payload","no_recipient","no_change","triggered"))
        assert self.group_events==g["triggered"]==sum(g[k] for k in self.REASONS)
        assert self.group_events<=g["attempted"]<=self.fanout*self.group_events
        assert g["attempted"]==self.messages_sent==g["admitted"]+g["dropped"]
        assert g["dropped"]==self.messages_dropped
        assert self.group_events==self.group_all_admitted+self.group_some_admitted+self.group_none_admitted
        assert self.group_all_admitted+self.group_some_admitted<=g["admitted"]
        assert self.group_some_admitted+self.group_none_admitted<=g["dropped"]
        assert self.max_attempted_copies<=self.fanout
        assert self.max_region_ledger<=8 and self.max_opportunity_ledger<=8
        assert self.sent_ledger.keys()<=self.agents.keys()

    def stats(self):
        return dict(super().stats(),group_events=self.group_events,group_all_admitted=self.group_all_admitted,
                    group_some_admitted=self.group_some_admitted,group_none_admitted=self.group_none_admitted,max_attempted_copies=self.max_attempted_copies)

class Group2World(GroupWorld):fanout=2
class Group4World(GroupWorld):fanout=4
