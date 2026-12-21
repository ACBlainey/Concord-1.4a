"""Conditional pull using only actor-local state, bounded query gap."""
from cycles056 import CLASSES as OLD
from publication057 import PublicationWorld
REASONS=("first","fallback","entry","stale","plan")
ATTEMPT_KEYS=tuple("pull_"+r for r in REASONS)
REPLY_KEYS=tuple("pull_reply_"+r for r in REASONS)
PULL_COUNTERS=("pull_evaluations","pull_skip_cooldown","pull_skip_sufficient","pull_gap_count","pull_gap_sum","pull_max_gap",*ATTEMPT_KEYS,*REPLY_KEYS)
CONTROLS=("P03R10","L10","P10R10")
ADAPTIVE=("E3","S3","ES3","ES5","ESP5")
POLICIES=CONTROLS+ADAPTIVE
POLL={"P03R10":3,"L10":5,"P10R10":10,**{p:None for p in ADAPTIVE}}
PUB={p:5 for p in POLICIES}
RETENTION={p:10 for p in POLICIES}
TRIGGERS={"E3":("entry",),"S3":("stale",),"ES3":("entry","stale"),"ES5":("entry","stale"),"ESP5":("entry","stale","plan")}
COOLDOWN={p:int(p[-1]) for p in ADAPTIVE}
FALLBACK=10
STALE_AGE=12

class ConditionalRetrieval(PublicationWorld):
    retirement=10
    triggers=()
    cooldown=3
    fallback=FALLBACK
    stale_age=STALE_AGE
    def __init__(self,config,seed):
        self.last_query={}
        self.pending_entry=set()
        self.pull_counts=dict.fromkeys(PULL_COUNTERS,0)
        self._pull_reason=None
        super().__init__(config,seed)
    def _die(self,a,starvation):
        self.last_query.pop(a.id,None)
        self.pending_entry.discard(a.id)
        super()._die(a,starvation)
    def _should_poll(self,a,entered):
        b=self.pull_counts
        b["pull_evaluations"]+=1
        if entered and "entry" in self.triggers:self.pending_entry.add(a.id)
        last=self.last_query.get(a.id)
        gap=None if last is None else self.tick-last
        reason=None
        if gap is None:reason="first"
        elif gap>=self.fallback:reason="fallback"
        elif gap<self.cooldown:
            b["pull_skip_cooldown"]+=1
            return False
        elif "entry" in self.triggers and a.id in self.pending_entry:reason="entry"
        elif "stale" in self.triggers and not any(0<=self.tick-r[1]<self.stale_age for r in a.region_reports.values()):reason="stale"
        elif "plan" in self.triggers and a.plan is None and a.opportunity_commitment is None and a.energy>8:reason="plan"
        else:
            b["pull_skip_sufficient"]+=1
            return False
        if gap is not None:
            assert self.cooldown<=gap<=self.fallback
            b["pull_gap_count"]+=1;b["pull_gap_sum"]+=gap
            b["pull_max_gap"]=max(b["pull_max_gap"],gap)
        self.last_query[a.id]=self.tick
        self.pending_entry.discard(a.id)
        b["pull_"+reason]+=1
        self._pull_reason=reason
        return True
    def _receive(self,a):
        before=self.board_counts["query_replies"]
        self._pull_reason=None
        super()._receive(a)
        if self.board_counts["query_replies"]>before:
            assert self._pull_reason in REASONS
            self.pull_counts["pull_reply_"+self._pull_reason]+=1
        self._pull_reason=None
    def check(self):
        super().check()
        b=self.pull_counts
        attempts=sum(b[k] for k in ATTEMPT_KEYS)
        assert attempts==self.board_counts["query_attempts"]
        assert sum(b[k] for k in REPLY_KEYS)==self.board_counts["query_replies"]
        assert b["pull_evaluations"]==attempts+b["pull_skip_cooldown"]+b["pull_skip_sufficient"]
        assert b["pull_gap_count"]==attempts-b["pull_first"]
        assert self.cooldown*b["pull_gap_count"]<=b["pull_gap_sum"]<=self.fallback*b["pull_gap_count"]
        assert b["pull_max_gap"]<=self.fallback
        assert self.last_query.keys()<=self.agents.keys() and self.pending_entry<=self.agents.keys()
        assert all(self.tick-t<=self.fallback for t in self.last_query.values())
        assert all(b["pull_reply_"+r]<=b["pull_"+r] for r in REASONS)
    def stats(self):return dict(super().stats(),**self.pull_counts)

CLASSES={p:OLD[p] for p in CONTROLS}
for p in ADAPTIVE:
    CLASSES[p]=type(p,(ConditionalRetrieval,),{"triggers":TRIGGERS[p],"cooldown":COOLDOWN[p],"__module__":__name__})
