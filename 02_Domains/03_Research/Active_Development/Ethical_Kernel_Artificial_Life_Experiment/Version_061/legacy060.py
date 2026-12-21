"""V060: loss of adaptive stale controller and retained elapsed-time fallback."""
from fallback059 import CLASSES as OLD, OFF_SENTINEL, REASONS, ATTEMPT_KEYS, REPLY_KEYS, PULL_COUNTERS
from retrieval057 import ConditionalRetrieval
START=81
DURATIONS=(40,80)
TIERS=("lost","archive","dormant","hot")
LATENCY={"lost":None,"archive":25,"dormant":5,"hot":0}
TIMER=20
HEALTHY="T21Foff"
def label(d,t):return f"D{d}_{t}"
POLICIES=(HEALTHY,)+tuple(label(d,t) for d in DURATIONS for t in TIERS)
ARCHIVE_CONTROLS=() # rerun exact healthy bridge so tick-level metrics are available
ADAPTIVE=POLICIES
PUB={p:5 for p in POLICIES}
RETENTION={p:10 for p in POLICIES}
POLL={p:None for p in POLICIES}
COOLDOWN={p:3 for p in POLICIES}
TRIGGERS={p:("stale",) for p in POLICIES}
AGES={p:21 for p in POLICIES}
FALLBACKS={HEALTHY:"off",**{label(d,t):"off" if t=="lost" else 20 for d in DURATIONS for t in TIERS}}
BOUNDS={p:OFF_SENTINEL for p in POLICIES}
DESIGN={HEALTHY:(0,"healthy"),**{label(d,t):(d,t) for d in DURATIONS for t in TIERS}}
class LegacyWorld(OLD[HEALTHY]):
    duration=80
    tier="lost"
    def __init__(self,config,seed):
        self.legacy_blocked_stale=0
        super().__init__(config,seed)
    def failed(self):
        return START<=self.tick<START+self.duration
    def timer_active(self):
        latency=LATENCY[self.tier]
        return self.tier=="hot" or (latency is not None and self.failed() and self.tick>=START+latency)
    def _should_poll(self,a,entered):
        b=self.pull_counts
        b["pull_evaluations"]+=1
        last=self.last_query.get(a.id)
        gap=None if last is None else self.tick-last
        reason=None
        if gap is None:reason="first"
        elif self.timer_active() and gap>=TIMER:reason="fallback"
        elif gap<self.cooldown:
            b["pull_skip_cooldown"]+=1
            return False
        else:
            insufficient=not any(0<=self.tick-r[1]<self.stale_age for r in a.region_reports.values())
            if insufficient and not self.failed():reason="stale"
            else:
                # Counterfactual stale flag is used solely for telemetry, never an action.
                if insufficient and self.failed():self.legacy_blocked_stale+=1
                b["pull_skip_sufficient"]+=1
                return False
        if gap is not None:
            assert gap>=self.cooldown
            b["pull_gap_count"]+=1
            b["pull_gap_sum"]+=gap
            b["pull_max_gap"]=max(b["pull_max_gap"],gap)
        self.last_query[a.id]=self.tick
        self.pending_entry.discard(a.id)
        b["pull_"+reason]+=1;self._pull_reason=reason
        return True
    def check(self):
        super().check()
        assert self.legacy_blocked_stale<=self.pull_counts["pull_skip_sufficient"]
        if self.tier=="lost":assert self.pull_counts["pull_fallback"]==0
        if self.tier=="hot":assert self.pull_counts["pull_max_gap"]<=TIMER
    def stats(self):
        return dict(super().stats(),legacy_failed=int(self.failed()),legacy_timer_active=int(self.timer_active()),legacy_blocked_stale=self.legacy_blocked_stale)
CLASSES={HEALTHY:OLD[HEALTHY]}
for p in POLICIES[1:]:
    d,t=DESIGN[p]
    CLASSES[p]=type(p,(LegacyWorld,),{"duration":d,"tier":t,"__module__":__name__})
