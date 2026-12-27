"""Recursion 001 V002, synthetic childhood material dependency; preserves R001 ecology."""
import model_r001 as old
from model_r001 import np, random, math, T, SEEDS, ENVS
# name, delta (None=homogeneous), maturity age, growth curve, designated care, time coefficient
D=[]
for prefix,delta in [('H',None),('A',1)]:
    arms=[('base',0,False,'none',0),('mature12',12,False,'none',0)]
    arms+= [(f'growth{d}',d,True,'none',0) for d in ((6,12,24) if prefix=='H' else (12,))]
    arms+= [(f'mat_{c}12',12,True,c,0) for c in ('F','M','B')]
    arms+= [(f'care_B{d}',d,True,'B',.15) for d in (6,12,24)]
    arms += [('care_B12high',12,True,'B',.30)]
    if prefix=='H':arms += [('care_F12',12,True,'F',.15),('care_M12',12,True,'M',.15)]
    D += [(prefix+'_'+name,delta,m,g,c,t) for name,m,g,c,t in arms]
assert len(D)==24
EXTRA=['mature','adult_f','adult_m','dependent','matured_births','immature_deaths','care_requests','care_delivered','care_unmet','f_given','m_given','f_care_events','m_care_events','f_lost_cap','m_lost_cap','f_adult_actions','m_adult_actions','f_adult_starved','m_adult_starved','child_actions','child_harvest','orphan_ticks','child_ticks','care_recipient_ticks']
MET=old.MET+EXTRA
LIFE=['id','sex','cap','birth','mother','father','last_tick','status','age','last_energy','harvest','actions','contribution','children','mature_tick','care_requested','care_received','care_given','care_events','care_cap_lost','adult_actions','orphan_ticks','child_harvest']
class W(old.World):
    def __init__(self,seed,r,design):
        name,delta,self.D,self.growth_cap,self.care,self.tc=design
        self.crng=random.Random(seed+800000);self.grng=random.Random(seed+900000)
        self.life={};self.matured=0;self.immature_deaths=0
        self.requests=self.delivered=self.unmet=0
        self.given=[0,0];self.cevents=[0,0];self.lostcap=[0,0];self.adult_actions=[0,0];self.adult_starved=[0,0]
        self.childact=self.childharvest=self.orphan=self.childticks=self.recipticks=0
        super().__init__(seed,r,(name,68,int(delta is not None),delta or 0,.5))
    def add(self,*args,**kwargs):
        a=super().add(*args,**kwargs)
        # mature tick, requested, received, given, events, lost nominal cap, adult actions, orphan ticks, child harvest
        self.life[a.id]=[a.birth if a.birth==0 or self.D==0 else -1,0,0,0,0,0,0,0,0]
        if a.birth and self.D==0:self.matured+=1
        return a
    def mature(self,a):return a.birth==0 or a.age>=self.D
    def frac(self,age):return min(1,max(0,(age-self.D/4)/(self.D*3/4))) if self.growth_cap and self.D else 1
    def record(self,a,reason):return super().record(a,reason)+self.life[a.id]
    def roundcap(self,x):
        n=int(x);rem=x-n
        return n+int(rem>0 and self.grng.random()<rem)
    def care_stage(self,ids):
        load={}
        if not self.D:return load
        kids=[self.agents[i] for i in ids if self.agents[i].birth and self.agents[i].age+1<self.D]
        self.crng.shuffle(kids)
        for a in kids:
            self.childticks+=1
            parents=[self.agents[p] for p in (a.mother,a.father) if p in self.agents]
            if not parents:self.orphan+=1;self.life[a.id][7]+=1
            if not self.growth_cap:continue
            g=self.frac(a.age+1)
            need=min(max(0,math.ceil(2+6*(1-g))-a.energy),math.ceil(3*(1-g)))
            self.requests+=need;self.life[a.id][1]+=need
            if not need:continue
            # Eligibility limited to designated living mature parent(s), no invented material.
            donors=[p for p in parents if self.mature(p) and (self.care=='B' or (self.care=='F' and p.sex==0) or (self.care=='M' and p.sex==1))]
            self.crng.shuffle(donors);donors.sort(key=lambda p:p.energy,reverse=True)
            rem=need
            for p in donors:
                amt=min(rem,max(0,p.energy-8))
                if not amt:continue
                assert p.id in (a.mother,a.father) and p.energy-amt>=8 and a.energy+amt<=self.c.max_energy
                p.energy-=amt;a.energy+=amt;rem-=amt
                self.delivered+=amt;self.given[p.sex]+=amt;self.cevents[p.sex]+=1
                self.life[p.id][3]+=amt;self.life[p.id][4]+=1;self.life[a.id][2]+=amt
                load[p.id]=load.get(p.id,0)+amt
            self.unmet+=rem
            if rem<need:self.recipticks+=1
        return load
    def step(self):
        c=self.c;self.tick+=1
        add=(self.food<c.food_capacity)&self.growth[self.tick-1];self.food+=add;self.regrown+=int(add.sum())
        ids=list(self.agents);self.order.shuffle(ids);existing=set(ids);used=set()
        load=self.care_stage(ids)
        for i in ids:
            a=self.agents[i];a.age+=1
            isadult=self.mature(a)
            self.sex_actions[a.sex]+=1;a.actions+=1
            if isadult:self.adult_actions[a.sex]+=1;self.life[i][6]+=1
            else:self.childact+=1
            cost=min(a.energy,c.metabolism);a.energy-=cost;self.spent+=cost
            if a.energy==0:
                if isadult:self.adult_starved[a.sex]+=1
                if self.life[i][0]<0:self.immature_deaths+=1
                self.die(a,'starved');continue
            if a.age>=c.max_age:
                if self.life[i][0]<0:self.immature_deaths+=1
                self.die(a,'aged');continue
            if self.life[i][0]<0 and isadult:self.life[i][0]=self.tick;self.matured+=1
            dest=self.move.choice(self.free(a)+[a.cell]);del self.occupied[a.cell];self.occupied[dest]=i;a.cell=dest
            cap=a.cap if a.birth==0 else self.roundcap(a.cap*self.frac(a.age))
            if load.get(i,0) and self.tc:
                newcap=self.roundcap(cap*max(0,1-self.tc*load[i]))
                assert 0<=newcap<=cap
                self.lostcap[a.sex]+=cap-newcap;self.life[i][5]+=cap-newcap;cap=newcap
            eaten=min(int(self.food[dest]),cap,c.max_energy-a.energy);self.food[dest]-=eaten;a.energy+=eaten;a.harvest+=eaten;self.eaten+=eaten;self.sex_eaten[a.sex]+=eaten;self.sex_pos[a.sex]+=1
            if not isadult:self.childharvest+=eaten;self.life[i][8]+=eaten
            if not isadult or a.energy<c.birth_threshold or i in used or self.rep.random()>=c.birth_probability:continue
            self.proposals+=1;share=a.energy//2
            ax,ay=a.cell%self.W,a.cell//self.W
            cand=[];best=self.radius+1
            for p in self.agents.values():
                if not self.mature(p) or p.sex==a.sex or p.energy<c.birth_threshold or p.id in used or p.id not in existing:continue
                dist=abs(p.cell%self.W-ax)+abs(p.cell//self.W-ay)
                if dist<=self.radius and dist<=best:
                    if dist<best:cand=[];best=dist
                    cand.append(p)
            if not cand:self.blocked_mate+=1;continue
            p=self.rep.choice(cand)
            if self.consent.random()>=.90:self.blocked_consent+=1;continue
            f,m=(a,p) if a.sex==0 else (p,a)
            free=self.free(f)
            if not free:self.blocked_space+=1;continue
            fc=math.ceil(share*self.fshare);mc=share-fc
            assert self.mature(f) and self.mature(m) and f.sex==0 and m.sex==1 and f.energy>=c.birth_threshold and m.energy>=c.birth_threshold and f.id not in used and m.id not in used
            assert f.energy>fc and m.energy>mc and fc+mc==share
            for p,amt in ((f,fc),(m,mc)):
                p.energy-=amt;p.children+=1;p.contribution+=amt;self.sex_parent[p.sex]+=1;self.sex_contrib[p.sex]+=amt;used.add(p.id)
            child=self.add(self.rep.choice(free),share,self.sex_rng.randrange(2),self.tick,f.id,m.id)
            assert child.id not in existing and child.age==0 and child.actions==0
    def stats(self):
        row=super().stats();m=[0,0]
        for a in self.agents.values():
            if self.mature(a):m[a.sex]+=1
        return row+[sum(m),*m,row[0]-sum(m),self.matured,self.immature_deaths,self.requests,self.delivered,self.unmet,*self.given,*self.cevents,*self.lostcap,*self.adult_actions,*self.adult_starved,self.childact,self.childharvest,self.orphan,self.childticks,self.recipticks]
    def check(self,row):
        super().check(row)
        assert self.requests==self.delivered+self.unmet and sum(self.given)==self.delivered
        assert self.births==self.matured+self.immature_deaths+row[39]
        assert sum(self.sex_actions)==sum(self.adult_actions)+self.childact
        assert self.orphan<=self.childticks and self.recipticks<=self.childticks
        if not self.D:assert row[39]==self.requests==self.delivered==self.childact==self.immature_deaths==0
        if self.care=='none':assert self.delivered==0
        if self.tc==0:assert sum(self.lostcap)==0
def simulate(seed,r,design):
    w=W(seed,r,design);series=np.zeros((T+1,len(MET)),np.int32)
    series[0]=w.stats();w.check(series[0])
    for t in range(1,T+1):w.step();row=w.stats();w.check(row);series[t]=row
    events=w.events+[w.record(a,'alive') for a in w.agents.values()]
    assert len(events)==60+w.births
    return series,events
