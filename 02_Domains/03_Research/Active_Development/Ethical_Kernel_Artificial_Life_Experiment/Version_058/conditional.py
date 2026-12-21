"""Sender-local conditional gating. Original ecology and packet delivery inherited."""
from observe import ObservedWorld

def reason(ledger,key,value,obs_tick,now,delta,refresh):
    if key not in ledger:return "new"
    prior_value,prior_obs,admission_tick=ledger[key]
    if abs(value-prior_value)>=delta:return "change"
    if now-admission_tick>=refresh and obs_tick>prior_obs:return "refresh"
    return None

def remember(ledger,key,value,obs_tick,now,capacity=8):
    ledger[key]=(value,obs_tick,now)
    while len(ledger)>capacity:
        del ledger[min(ledger,key=lambda k:(ledger[k][2],k))]

class ConditionalWorld(ObservedWorld):
    REASONS=("opportunity_new","opportunity_change","opportunity_refresh","region_new","region_change","region_refresh")
    def __init__(self,config,seed):
        assert config.information_mode=="truthful" and config.report_kind=="region"
        self.sent_ledger={}
        self.gate={k:0 for k in ("slots","energy_blocked","no_payload","no_change","triggered","no_recipient","attempted","admitted","dropped",*self.REASONS)}
        self.max_region_ledger=self.max_opportunity_ledger=0
        super().__init__(config,seed)
    def _die(self,a,starvation):
        self.sent_ledger.pop(a.id,None)
        super()._die(a,starvation)
    def _send(self,a,observed):
        c=self.c
        if (self.tick+a.id)%c.message_period:return
        self.gate["slots"]+=1
        charge=c.message_cost if (a.messages_sent+1)%c.message_cost_interval==0 else 0
        if a.energy<=c.metabolism+charge:
            self.gate["energy_blocked"]+=1;return
        estimates=self._estimates(a)
        top=max(estimates.items(),key=lambda kv:(kv[1][0],kv[1][1],-kv[0])) if estimates else None
        visible=[r for r in self._opportunity_observations(a) if r[3]>0] if c.opportunity_ecology!="none" else []
        opp=max(visible,key=lambda r:(r[3],-r[0])) if visible else None
        if top is None and opp is None:
            self.gate["no_payload"]+=1;return
        regions,sites=self.sent_ledger.setdefault(a.id,({},{}))
        # Same prospective payload and local history; never inspect recipient knowledge.
        ot=reason(sites,opp[0],opp[3],opp[4],self.tick,8,5) if opp else None
        rt=reason(regions,top[0],top[1][0],top[1][1],self.tick,1,10) if top else None
        trigger=("opportunity_"+ot if ot else "region_"+rt if rt else None)
        if trigger is None:
            self.gate["no_change"]+=1;return
        self.gate["triggered"]+=1;self.gate[trigger]+=1
        before=a.messages_sent;drops=self.messages_dropped
        super()._send(a,observed)
        if a.messages_sent==before:
            self.gate["no_recipient"]+=1;return
        assert a.messages_sent==before+1
        self.gate["attempted"]+=1
        if self.messages_dropped>drops:
            self.gate["dropped"]+=1;return
        self.gate["admitted"]+=1
        if top:remember(regions,top[0],top[1][0],top[1][1],self.tick)
        if opp:remember(sites,opp[0],opp[3],opp[4],self.tick)
        self.max_region_ledger=max(self.max_region_ledger,len(regions))
        self.max_opportunity_ledger=max(self.max_opportunity_ledger,len(sites))
    def check(self):
        super().check()
        g=self.gate
        assert g["slots"]==sum(g[k] for k in ("energy_blocked","no_payload","no_change","triggered"))
        assert g["triggered"]==g["attempted"]+g["no_recipient"]==sum(g[k] for k in self.REASONS)
        assert g["attempted"]==self.messages_sent==g["admitted"]+g["dropped"]
        assert g["dropped"]==self.messages_dropped
        assert self.max_region_ledger<=8 and self.max_opportunity_ledger<=8
        assert self.sent_ledger.keys()<=self.agents.keys()
    def stats(self):
        return dict(super().stats(),**{"gate_"+k:v for k,v in self.gate.items()},max_region_ledger=self.max_region_ledger,max_opportunity_ledger=self.max_opportunity_ledger)
