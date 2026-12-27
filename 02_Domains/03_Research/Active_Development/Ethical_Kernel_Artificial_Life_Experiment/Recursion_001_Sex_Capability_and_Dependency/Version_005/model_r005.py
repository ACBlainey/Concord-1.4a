"""Demand-responsive care work and reciprocal resource transfers; retains R004."""
import model_r004 as prev
from model_r004 import np,random,math,T,SEEDS,ENVS,uniform
# name, delta, volunteer propensity, standby, adaptive buffer (-1 fixed), poll p, escalation, compensation mode, K
D=[]
for prefix,delta in [('H',None),('A',1)]:
    D += [(prefix+'_'+n,delta,p,s,b,poll,esc,pay,K) for n,p,s,b,poll,esc,pay,K in [
        ('fixed10',.10,10,-1,0,False,'none',0),('fixed25',.25,10,-1,0,False,'none',0),
        ('fixed25free',.25,0,-1,0,False,'none',0),
        ('adapt0',.25,10,0,0,False,'none',0),('adapt1',.25,10,1,0,False,'none',0),('adapt2',.25,10,2,0,False,'none',0),
        ('adapt_poll10',.25,10,1,.10,False,'none',0),('adapt_poll100',.25,10,1,1,False,'none',0),
        ('adapt_escalate',.25,10,1,0,True,'none',0),
        ('fixed_direct2',.25,10,-1,0,False,'direct',2),('fixed_pool2',.25,10,-1,0,False,'pool',2),
        ('adapt_pool4',.25,10,1,0,False,'pool',4),('adapt_pool2',.25,10,1,0,False,'pool',2),('adapt_pool1',.25,10,1,0,False,'pool',1)]]
assert len(D)==28
EXTRA=['potential_ticks','predicted_demand','forecast_abs_error','forecast_ticks','poll_candidates','poll_reports','poll_time','escalations','switch_extra_time','comp_claims','comp_paid','comp_unpaid','comp_admin_time','comp_direct_paid','comp_pool_paid','F_comp_received','M_comp_received','lowcap_comp_received','F_comp_given','M_comp_given','lowcap_comp_given']
MET=prev.MET+EXTRA
LEXTRA=['potential_ticks','poll_reports','poll_time','escalations','comp_claims','comp_received','comp_given','comp_admin_time','comp_unpaid','partial_credit']
LIFE=prev.LIFE+LEXTRA
class W(prev.W):
    def __init__(self,seed,r,d):
        name,delta,p,s,self.buffer,self.poll,self.escalate,self.pay,self.K=d
        self.xlife={};self.potential_ticks=self.predsum=self.errsum=self.forecast_ticks=0
        self.poll_candidates=self.poll_reports=self.poll_time=self.escalations=self.switch_time=0
        self.claims=self.paid=self.unpaid=self.admin_time=self.direct_paid=self.pool_paid=0
        self.comp_in=[0,0];self.comp_out=[0,0];self.low_in=self.low_out=0;self.last_demand=0
        super().__init__(seed,r,(name,delta,16,False,p,True,s,68,False))
    def add(self,*args,**kwargs):
        a=super().add(*args,**kwargs);self.xlife[a.id]=[0]*len(LEXTRA);return a
    def record(self,a,reason): return super().record(a,reason)+self.xlife[a.id]
    def request(self,a):
        g=self.frac(a.age+1)
        return min(max(0,math.ceil(2+6*(1-g))-a.energy),math.ceil(3*(1-g)))
    def order_role(self,p):return (p.cap*self.wlife[p.id][1],uniform(self.seed,self.tick,p.id,721),p.id)
    def activate(self,p,active,load,escalated=False):
        duration=self.standby+(5 if escalated else 0)
        assert p.id not in active and p.energy>=8 and load.get(p.id,0)+duration<=100
        active.add(p.id);self.role_ticks+=1;self.wlife[p.id][2]+=1
        load[p.id]=load.get(p.id,0)+duration;self.standby_time+=duration;self.wlife[p.id][10]+=duration
        if escalated:self.escalations+=1;self.switch_time+=5;self.xlife[p.id][3]+=1
    def settle(self,claims,adults,load):
        contributions={}
        for wi,mo,fa in claims:
            w=self.agents[wi]
            candidates=[self.agents[x] for x in (mo,fa) if x in self.agents and self.mature(self.agents[x])] if self.pay=='direct' else [p for p in adults if uniform(self.seed,0,p.id,911)<.50]
            floor=16 if self.pay=='direct' else 24
            candidates=[p for p in candidates if p.id!=wi and p.energy>floor and contributions.get(p.id,0)<2 and load.get(p.id,0)+2<=100]
            if w.energy>=self.c.max_energy or not candidates:
                self.unpaid+=1;self.xlife[wi][8]+=1;continue
            p=min(candidates,key=lambda p:(-p.energy,uniform(self.seed,self.tick,p.id,841+wi),p.id))
            p.energy-=1;w.energy+=1;assert p.energy>=floor and w.energy<=self.c.max_energy
            contributions[p.id]=contributions.get(p.id,0)+1;load[p.id]=load.get(p.id,0)+2
            self.admin_time+=2;self.paid+=1;self.xlife[w.id][5]+=1;self.xlife[p.id][6]+=1;self.xlife[p.id][7]+=2
            self.comp_in[w.sex]+=1;self.comp_out[p.sex]+=1;self.low_in+=w.cap<=3;self.low_out+=p.cap<=3
            if self.pay=='direct':self.direct_paid+=1
            else:self.pool_paid+=1
    def care_stage(self,ids):
        adults=[self.agents[i] for i in ids if self.mature(self.agents[i])]
        eligible=[p for p in adults if self.wlife[p.id][0] and p.energy>=8]
        self.potential_ticks+=len(eligible)
        for p in eligible:self.xlife[p.id][0]+=1
        before=self.requests
        # exact historical controls have identical inherited care scheduler
        if self.buffer<0 and self.pay=='none':
            load=super().care_stage(ids);self.last_demand=self.requests-before;return load
        load={};active=set();served_tick=set();active_served=set();material_load={};claims=[]
        kids=[self.agents[i] for i in ids if self.agents[i].birth and self.agents[i].age+1<self.D]
        # Keep R004 kid shuffle/tie RNG exact for fixed arms
        if self.buffer<0:
            for p in eligible:self.activate(p,active,load)
            volunteers=[p for p in adults if p.id in active]
            pred=None
        else:
            ranked=sorted(eligible,key=self.order_role)
            pred=self.last_demand
            if self.poll:
                self.poll_candidates+=len(kids);ss=[a for a in kids if uniform(self.seed,self.tick,a.id,813)<self.poll]
                reports=0;observations=0;ptr=0
                for a in ss:
                    while ptr<len(ranked) and load.get(ranked[ptr].id,0)+2>100:ptr+=1
                    if ptr==len(ranked):break
                    w=ranked[ptr];load[w.id]=load.get(w.id,0)+2
                    reports+=1;observations+=self.request(a);self.xlife[w.id][1]+=1;self.xlife[w.id][2]+=2
                self.poll_reports+=reports;self.poll_time+=2*reports
                if reports==len(ss):pred=max(pred,math.ceil(observations/self.poll))
            target=math.ceil(pred/6)+self.buffer
            for p in ranked:
                if len(active)>=target:break
                if load.get(p.id,0)+self.standby<=100:self.activate(p,active,load)
            volunteers=[p for p in adults if p.id in active]
            self.predsum+=pred;self.forecast_ticks+=1
        self.crng.shuffle(kids)
        for a in kids:
            self.childticks+=1
            parents=[self.agents[p] for p in (a.mother,a.father) if p in self.agents];orphan=not parents
            if orphan:self.orphan+=1;self.life[a.id][7]+=1
            donors=[p for p in parents if self.mature(p)];no_parent=not donors
            if no_parent:self.noparent+=1;self.extra[a.id][8]+=1
            need=self.request(a);self.requests+=need;self.life[a.id][1]+=need
            if not need:continue
            rem=need;from_reserve=0
            self.crng.shuffle(donors);donors.sort(key=lambda p:p.energy,reverse=True)
            candidates={p.id:p for p in donors}
            for p in volunteers:
                if self.dist(a,p)<=self.rr:candidates[p.id]=p
            while rem:
                reserve=self.esc.get(a.id,0);source=None if reserve else next((p for p in donors if p.energy>8),None)
                if not reserve and source is None:self.material_unmet+=rem;break
                pool=[]
                for p in candidates.values():
                    if p.energy<8:continue
                    duration=self.wlife[p.id][1] if p.id in active and self.skill else 15
                    if load.get(p.id,0)+duration>100:continue
                    tie=uniform(self.seed,self.tick,p.id,601+a.id*19+(need-rem))
                    pool.append(((p.cap*duration,duration,tie,p.id),p,duration))
                if not pool and self.escalate:
                    standby_eligible=[p for p in eligible if p.id not in active and p.energy>=8 and self.dist(a,p)<=self.rr and load.get(p.id,0)+15+self.wlife[p.id][1]<=100]
                    if standby_eligible:
                        p=min(standby_eligible,key=self.order_role);self.activate(p,active,load,True);volunteers.append(p);candidates[p.id]=p
                        duration=self.wlife[p.id][1];pool.append(((p.cap*duration,duration,0,p.id),p,duration))
                if not pool:
                    possible=reserve+sum(max(0,p.energy-8) for p in donors)
                    self.labour_unmet+=min(rem,possible);self.material_unmet+=max(0,rem-possible);break
                _,worker,dt=min(pool,key=lambda x:x[0]);wi=worker.id
                if reserve:
                    self.esc[a.id]-=1;self.stock-=1;a.energy+=1;self.draws+=1;self.delivered+=1
                    self.life[a.id][2]+=1;self.extra[a.id][2]+=1;from_reserve+=1;self.reserve_work_units+=1;self.wlife[wi][8]+=1
                else:
                    assert source.id in (a.mother,a.father)
                    self.transfer(source,a,1,material_load,False)
                load[wi]=load.get(wi,0)+dt;assert load[wi]<=100
                self.service_time+=dt;self.wlife[wi][9]+=dt;self.wlife[wi][5]+=1
                self.sex_work[worker.sex]+=1;self.low_work+=worker.cap<=3;self.high_work+=worker.cap>=5
                self.unique.add(wi);served_tick.add(wi)
                if wi in active:
                    self.role_units+=1;self.wlife[wi][6]+=1;active_served.add(wi)
                if wi not in (a.mother,a.father):
                    self.nonparent_units+=1;self.wlife[wi][7]+=1
                    if self.K:
                        self.xlife[wi][9]+=1
                        if self.xlife[wi][9]==self.K:
                            self.xlife[wi][9]=0;self.xlife[wi][4]+=1;self.claims+=1;claims.append((wi,a.mother,a.father))
                else:self.parent_work_units+=1
                if dt==8:self.skill8+=1
                elif dt==12:self.skill12+=1
                else:self.general_work+=1
                rem-=1
            if from_reserve:self.res_ticks+=1
            self.unmet+=rem
            if rem<need:self.recipticks+=1
            if orphan:self.od+=need;self.of+=need-rem;self.extra[a.id][9]+=need;self.extra[a.id][10]+=need-rem
            if no_parent:self.nd+=need;self.nf+=need-rem;self.extra[a.id][11]+=need;self.extra[a.id][12]+=need-rem
        self.role_active_ticks+=len(active_served);self.worker_ticks+=len(served_tick)
        for i in active_served:self.wlife[i][3]+=1
        for i in served_tick:self.wlife[i][4]+=1
        self.last_demand=self.requests-before
        if pred is not None:self.errsum+=abs(pred-self.last_demand)
        if claims:self.settle(claims,adults,load)
        assert all(0<=t<=100 for t in load.values())
        return load
    def stats(self):
        return super().stats()+[self.potential_ticks,self.predsum,self.errsum,self.forecast_ticks,self.poll_candidates,self.poll_reports,self.poll_time,self.escalations,self.switch_time,self.claims,self.paid,self.unpaid,self.admin_time,self.direct_paid,self.pool_paid,*self.comp_in,self.low_in,*self.comp_out,self.low_out]
    def check(self,row):
        super().check(row[:len(prev.MET)])
        assert self.poll_time==2*self.poll_reports and self.admin_time==2*self.paid and self.switch_time==5*self.escalations
        assert self.claims==self.paid+self.unpaid and self.paid==sum(self.comp_in)==sum(self.comp_out)==self.direct_paid+self.pool_paid
        assert self.role_ticks<=self.potential_ticks and self.service_time+self.standby_time+self.poll_time+self.admin_time<=100*sum(self.adult_actions)
        if self.K:assert self.nonparent_units==self.K*self.claims+sum(v[9] for v in self.xlife.values())
def simulate(seed,r,d):
    w=W(seed,r,d);series=np.zeros((T+1,len(MET)),np.int32);series[0]=w.stats();w.check(series[0])
    for t in range(1,T+1):w.step();row=w.stats();w.check(row);series[t]=row
    events=w.events+[w.record(a,'alive') for a in w.agents.values()]
    assert len(events)==60+w.births
    return series,events
