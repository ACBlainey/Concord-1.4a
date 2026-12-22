"""Local low-resource message selection and decision tie-break; passive receipt bins."""
from collections import Counter
from scope064 import CLASSES as OLD
POLICIES=("peer12","low_send","low_use","low_both")
COUNTERS=("low_reserved_slots","low_selected_slots","low_sent","low_received","low_actual_low","high_received","high_actual_high","warn_eligible_ticks","warn_evaluated","warn_overrides","warn_implicated","warn_implicated_actual_low","warn_equal_food_sum","warn_penalty_reduction_milli")
BIN_FIELDS=tuple(f"receipt_{age}_{dist}_{kind}_{m}" for age in ("young","mid","old") for dist in ("near","middle","far") for kind in ("low","mid","high") for m in ("n","agree","abs_error_milli"))
def stock_kind(stock):return "low" if stock<=2 else "high" if stock>=4 else "mid"
def receipt_bin(age,dist,kind):
    return ("young" if age<=5 else "mid" if age<=12 else "old","near" if dist<=3 else "middle" if dist<=7 else "far",kind)
def pick_low(estimates,now):
    candidates=[(r,v) for r,v in estimates.items() if v[0]<=2 and 0<=now-v[1]<=8]
    return min(candidates,key=lambda kv:(kv[1][0],-kv[1][1],kv[0])) if candidates else None
def penalty(food,age,dist):return (3-food)*max(0,1-(age+dist)/15)
class ValueMixin:
    mixed=False
    use_warning=False
    def __init__(self,c,seed):
        self.value=Counter({k:0 for k in (*COUNTERS,*BIN_FIELDS)})
        self.in_slot=False;self.reserve_low=False;self.chosen_report=None
        super().__init__(c,seed)
    def _actual_mean(self,r):
        c=self.c;nx=(c.width+3)//4;x0,y0=(r%nx)*4,(r//nx)*4
        stocks=[self.food[y*c.width+x] for y in range(y0,min(y0+4,c.height)) for x in range(x0,min(x0+4,c.width))]
        return sum(stocks)/len(stocks)
    def _estimates(self,a):
        es=super()._estimates(a)
        if not self.in_slot:return es
        low=pick_low(es,self.tick) if self.reserve_low else None
        if low is not None:
            self.value["low_selected_slots"]+=1
            es=dict([low])
        self.chosen_report=max(es.items(),key=lambda kv:(kv[1][0],kv[1][1],-kv[0])) if es else None
        return es
    def _send(self,a,observed):
        if (self.tick+a.id)%self.c.message_period:return super()._send(a,observed)
        self.in_slot=True
        self.reserve_low=self.mixed and ((self.tick+a.id)//self.c.message_period)%4==0
        self.value["low_reserved_slots"]+=int(self.reserve_low)
        self.chosen_report=None
        before=self.region_reports_sent
        try:
            result=super()._send(a,observed)
            if self.region_reports_sent>before:
                assert self.region_reports_sent==before+1 and self.chosen_report is not None
                self.value["low_sent"]+=int(self.chosen_report[1][0]<=2)
            return result
        finally:self.in_slot=False;self.reserve_low=False;self.chosen_report=None
    def _receive(self,a):
        for delivery,report in a.inbox:
            if delivery>self.tick or report is None or report[0]!="region":continue
            _,r,food,t,count,source=report;age=self.tick-t
            if not 0<=age<=20:continue
            actual=self._actual_mean(r);kind=stock_kind(food);ak=stock_kind(actual)
            d=self._bin_distance(a.x,a.y,self._region_target(r));base="receipt_"+"_".join(receipt_bin(age,d,kind))
            self.value[base+"_n"]+=1;self.value[base+"_agree"]+=int(kind==ak);self.value[base+"_abs_error_milli"]+=round(1000*abs(food-actual))
            if kind=="low":
                self.value["low_received"]+=1;self.value["low_actual_low"]+=int(ak=="low")
            elif kind=="high":
                self.value["high_received"]+=1;self.value["high_actual_high"]+=int(ak=="high")
        return super()._receive(a)
    def _warnings(self,a):
        out=[]
        for r,(food,t,count,source) in a.region_reports.items():
            age=self.tick-t
            if food>2 or not 0<=age<=8:continue
            if any(t0>t for t0,_ in a.region_samples.get(r,[])):continue
            target=self._region_target(r);d=self._bin_distance(a.x,a.y,target)
            if d<=6:out.append((r,target,d,penalty(food,age,d)))
        return out
    def _warning_move(self,a,observed,choices,move,draw):
        if not self.use_warning:return move
        stock={i:min(self.c.intake,f) for i,f,_,_ in observed}
        def food(q):return stock[q[1]*self.c.width+q[0]]
        top=max(map(food,choices))
        if food(move)!=top:return move
        options=[q for q in choices if food(q)==top]
        if len(options)<2:return move
        reports=self._warnings(a)
        if not reports:return move
        self.value["warn_evaluated"]+=1
        def component(q,report):
            _,target,d,w=report;nd=self._bin_distance(*q,target)
            return w if (nd<d or d==nd==0) else 0
        def score(q):return sum(component(q,r) for r in reports)
        old=score(move);best=min(map(score,options))
        if best>=old-1e-9:return move
        ties=[q for q in options if abs(score(q)-best)<1e-9]
        new=ties[min(len(ties)-1,int(draw*len(ties)))]
        assert food(new)==food(move)
        self.value["warn_overrides"]+=1;self.value["warn_equal_food_sum"]+=top
        self.value["warn_penalty_reduction_milli"]+=round(1000*(old-best))
        for r in reports:
            if component(new,r)<component(move,r):
                self.value["warn_implicated"]+=1;self.value["warn_implicated_actual_low"]+=int(self._actual_mean(r[0])<=2)
        return new
    def step(self):
        super().step()
        self.value["warn_eligible_ticks"]+=sum(bool(self._warnings(a)) for a in self.agents.values())
    def check(self):
        super().check()
        z=self.value
        assert z["low_selected_slots"]<=z["low_reserved_slots"]<=self.gate["slots"]
        assert z["low_sent"]<=self.region_reports_sent
        assert z["low_actual_low"]<=z["low_received"]<=self.region_reports_received
        assert z["high_actual_high"]<=z["high_received"]<=self.region_reports_received
        assert z["warn_overrides"]<=z["warn_evaluated"]<=self.movement_decisions
        assert z["warn_eligible_ticks"]<=self.coverage_population_ticks
        assert z["warn_implicated_actual_low"]<=z["warn_implicated"] and z["warn_implicated"]>=z["warn_overrides"]
        assert sum(z[k] for k in BIN_FIELDS if k.endswith("_n"))==self.region_reports_received
    def stats(self):
        return dict(super().stats(),**self.value)
CLASSES={p:type(p,(ValueMixin,OLD["peer12"]),{"mixed":p in ("low_send","low_both"),"use_warning":p in ("low_use","low_both"),"__module__":__name__}) for p in POLICIES}
