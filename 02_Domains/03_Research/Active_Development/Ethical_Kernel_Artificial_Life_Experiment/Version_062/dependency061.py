"""V061: independent V051 direct messaging during a shared-board outage."""
from fallback059 import CLASSES as OLD, REASONS, ATTEMPT_KEYS, REPLY_KEYS, OFF_SENTINEL
from addressed import ScheduledWorld, CoverageMixin
START=81
DURATIONS=(40,80)
TIERS=("lost","timer","peer_archive","peer_dormant","peer_ready")
LATENCY={"lost":None,"timer":None,"peer_archive":25,"peer_dormant":5,"peer_ready":0}
HEALTHY="T21Foff"
def label(d,t):return f"D{d}_{t}"
POLICIES=(HEALTHY,)+tuple(label(d,t) for d in DURATIONS for t in TIERS)
DESIGN={HEALTHY:(0,"healthy"),**{label(d,t):(d,t) for d in DURATIONS for t in TIERS}}
BASE=OLD[HEALTHY]
PEER_COUNTERS=("peer_attempted","peer_admitted","peer_dropped","peer_received","peer_region_sent","peer_region_received","peer_opportunity_sent","peer_opportunity_received","peer_lost_on_death")
class DependencyWorld(BASE):
    addressed=True
    duration=0
    tier="healthy"
    def __init__(self,config,seed):
        self.peer_ledger={}
        self.peer_gate=dict.fromkeys(("slots","energy_blocked","no_payload","no_recipient","no_change","triggered","attempted","admitted","dropped",*ScheduledWorld.REASONS),0)
        self.peer_max_region_ledger=self.peer_max_opportunity_ledger=self.peer_ledger_evictions=0
        self.peer_counts=dict.fromkeys(PEER_COUNTERS,0)
        super().__init__(config,seed)
    def failed(self):
        return START<=self.tick<START+self.duration
    def peer_active(self):
        latency=LATENCY.get(self.tier)
        return latency is not None and START+latency<=self.tick<START+self.duration
    def _query(self,a,sector):
        if self.failed():return None,None
        return super()._query(a,sector)
    def _send(self,a,observed):
        if not self.failed():
            return super()._send(a,observed)
        if not self.peer_active() or self.tick==START+self.duration-1:return
        # Invoke the exact V051 send routine with its own admission history and counters.
        attrs=("sent_ledger","gate","max_region_ledger","max_opportunity_ledger","ledger_evictions")
        peers=("peer_ledger","peer_gate","peer_max_region_ledger","peer_max_opportunity_ledger","peer_ledger_evictions")
        saved=[getattr(self,k) for k in attrs]
        for k,p in zip(attrs,peers):setattr(self,k,getattr(self,p))
        before=self.region_reports_sent,self.opportunity_reports_sent
        try:ScheduledWorld._send(self,a,observed)
        finally:
            for k,p,v in zip(attrs,peers,saved):
                setattr(self,p,getattr(self,k));setattr(self,k,v)
        for key in ("attempted","admitted","dropped"):self.peer_counts["peer_"+key]=self.peer_gate[key]
        self.peer_counts["peer_region_sent"]+=self.region_reports_sent-before[0]
        self.peer_counts["peer_opportunity_sent"]+=self.opportunity_reports_sent-before[1]
    def _receive(self,a):
        before=self.messages_received,self.region_reports_received
        super()._receive(a)
        if self.failed():
            self.peer_counts["peer_received"]+=self.messages_received-before[0]
            self.peer_counts["peer_region_received"]+=self.region_reports_received-before[1]
    def _opportunity_move(self,a,observed,choices):
        before=self.opportunity_reports_received
        result=super()._opportunity_move(a,observed,choices)
        if self.failed():self.peer_counts["peer_opportunity_received"]+=self.opportunity_reports_received-before
        return result
    def _die(self,a,starvation):
        self.peer_ledger.pop(a.id,None)
        self.peer_counts["peer_lost_on_death"]+=len(a.inbox)
        super()._die(a,starvation)
    def check(self):
        # Board and peer route share the World accounting but have separate admission ledgers.
        CoverageMixin.check(self)
        b,g,p=self.board_counts,self.gate,self.peer_counts
        assert not self.pending
        assert g["slots"]==sum(g[k] for k in ("energy_blocked","no_payload","no_recipient","no_change","triggered"))
        assert g["triggered"]==g["attempted"]==g["admitted"]==b["publication_attempts"]==sum(g[k] for k in self.REASONS)
        assert b["publication_updated"]+b["publication_no_update"]==b["publication_attempts"]
        assert b["query_attempts"]==b["query_empty"]+b["query_replies"]
        assert b["query_replies"]+p["peer_attempted"]==self.messages_sent
        assert b["query_replies"]+p["peer_received"]==self.messages_received
        assert p["peer_dropped"]==self.messages_dropped
        assert b["reply_regions"]+p["peer_region_sent"]==self.region_reports_sent
        assert b["reply_regions"]+p["peer_region_received"]==self.region_reports_received
        assert b["reply_opportunities"]+p["peer_opportunity_sent"]==self.opportunity_reports_sent
        assert b["reply_opportunities"]+p["peer_opportunity_received"]==self.opportunity_reports_received
        assert p["peer_attempted"]==p["peer_admitted"]+p["peer_dropped"]
        assert p["peer_admitted"]==p["peer_received"]+p["peer_lost_on_death"]+sum(len(a.inbox) for a in self.agents.values())
        assert self.peer_gate["slots"]==sum(self.peer_gate[k] for k in ("energy_blocked","no_payload","no_recipient","no_change","triggered"))
        assert self.peer_gate["triggered"]==p["peer_attempted"]==sum(self.peer_gate[k] for k in self.REASONS)
        assert all(b[k]<=b["query_replies"] for k in ("reply_late","reply_preentry","reply_absent_author","member_entry_replies"))
        assert b["reply_age_sum"]<=self.retirement*b["query_replies"]
        n=sum(len(r)+len(o) for r,o in self.boards.values())
        assert n==b["board_region_writes"]+b["board_opportunity_writes"]-b["board_evictions"]-b["board_expirations"]-self.board_replacements
        assert all(len(r)<=self.board_cap and len(o)<=self.board_cap for r,o in self.boards.values())
        assert self.max_sector_board_records<=2*self.board_cap
        assert self.max_total_board_records<=2*self.board_cap*((self.c.width+6)//7)*((self.c.height+6)//7)
        assert max(self.max_region_ledger,self.max_opportunity_ledger,self.peer_max_region_ledger,self.peer_max_opportunity_ledger)<=8
        assert self.sent_ledger.keys()<=self.agents.keys() and self.peer_ledger.keys()<=self.agents.keys()
        assert self.memberships.keys()<=self.agents.keys()
        q=self.pull_counts
        attempts=sum(q[k] for k in ATTEMPT_KEYS)
        assert attempts==b["query_attempts"]
        assert sum(q[k] for k in REPLY_KEYS)==b["query_replies"]
        assert q["pull_evaluations"]==attempts+q["pull_skip_cooldown"]+q["pull_skip_sufficient"]
        assert q["pull_gap_count"]==attempts-q["pull_first"]
        assert self.cooldown*q["pull_gap_count"]<=q["pull_gap_sum"]<=self.fallback*q["pull_gap_count"]
        assert q["pull_max_gap"]<=self.fallback
        assert self.last_query.keys()<=self.agents.keys() and self.pending_entry<=self.agents.keys()
        assert all(self.tick-t<=self.fallback for t in self.last_query.values())
        assert all(q["pull_reply_"+r]<=q["pull_"+r] for r in REASONS)
    def stats(self):
        return dict(super().stats(),**self.peer_counts,board_failed=int(self.failed()),peer_active=int(self.peer_active()))
CLASSES={HEALTHY:BASE}
for p in POLICIES[1:]:
    d,t=DESIGN[p]
    CLASSES[p]=type(p,(DependencyWorld,),{"duration":d,"tier":t,"fallback":20 if t=="timer" else OFF_SENTINEL,"__module__":__name__})
