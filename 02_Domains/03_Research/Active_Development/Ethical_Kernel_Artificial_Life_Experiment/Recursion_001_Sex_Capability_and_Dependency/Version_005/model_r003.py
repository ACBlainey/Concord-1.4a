"""R003: voluntary birth planning, dedicated reserves, supplementary care."""
import model_r002 as prev
from model_r002 import np,random,math,T,SEEDS,ENVS
# name, sex-associated capacity, buffer after birth, funded reserve, fallback radius,
# parent radius, temporary care unavailability probability
D=[]
for prefix,delta in [('H',None),('A',1)]:
    D += [(prefix+'_'+n,delta,b,q,f,p,u) for n,b,q,f,p,u in [
        ('base',0,0,0,68,0),('buffer22',22,0,0,68,0),('reserve8',8,8,0,68,0),
        ('reserve16',8,16,0,68,0),('buffer22_reserve8',22,8,0,68,0),
        ('fallback6',0,0,6,68,0),('fallback68',0,0,68,68,0),
        ('reserve8_fallback6',8,8,6,68,0),('outage20',0,0,0,68,.20),
        ('outage20_fallback6',0,0,6,68,.20),('localparents6',0,0,0,6,0),
        ('localparents6_fallback6',0,0,6,6,0)]]
assert len(D)==24
EXTRA=['plan_deferrals','reserve_stock','reserve_deposits','reserve_draws','reserve_release_child','reserve_refund_parent','reserve_loss','fallback_given','parent_given','no_parent_ticks','orphan_demand','orphan_fulfilled','no_parent_demand','no_parent_fulfilled','fallback_recipient_ticks','reserve_recipient_ticks']
MET=prev.MET+EXTRA
LIFE=prev.LIFE+['reserve_deposit_paid','reserve_funded','reserve_drawn','fallback_given','fallback_received','reserve_release_child','reserve_refund_received','reserve_loss_child','no_parent_ticks','orphan_demand','orphan_fulfilled','no_parent_demand','no_parent_fulfilled']
MASK=(1<<64)-1
def uniform(seed,t,i,salt):
    z=(seed*0x9e3779b97f4a7c15+t*0x94d049bb133111eb+i*0xbf58476d1ce4e5b9+salt)&MASK
    z=((z^(z>>30))*0xbf58476d1ce4e5b9)&MASK;z=((z^(z>>27))*0x94d049bb133111eb)&MASK
    return (z^(z>>31))/2**64
class W(prev.W):
    def __init__(self,seed,r,design):
        name,delta,self.B,self.Q,self.fr,self.pr,self.outage=design
        self.esc={};self.extra={};self.defer=0;self.deposits=self.draws=self.release_child=self.refund=self.resloss=0
        self.stock=0;self.fb_given=self.parent_given=self.noparent=self.od=self.of=self.nd=self.nf=self.fb_ticks=self.res_ticks=0
        super().__init__(seed,r,(name,delta,24,True,'B',.15))
    def add(self,*args,**kwargs):
        a=super().add(*args,**kwargs);self.extra[a.id]=[0]*len(LIFE[len(prev.LIFE):])
        return a
    def record(self,a,reason):return super().record(a,reason)+self.extra[a.id]
    def dist(self,a,b):return abs(a.cell%self.W-b.cell%self.W)+abs(a.cell//self.W-b.cell//self.W)
    def available(self,a):return not self.outage or uniform(self.seed,self.tick,a.id,17)>=self.outage
    def transfer(self,p,a,amt,load,fallback):
        assert amt>0 and p.energy-amt>=(16 if fallback else 8) and a.energy+amt<=self.c.max_energy
        p.energy-=amt;a.energy+=amt;self.delivered+=amt;self.given[p.sex]+=amt;self.cevents[p.sex]+=1
        self.life[p.id][3]+=amt;self.life[p.id][4]+=1;self.life[a.id][2]+=amt
        load[p.id]=load.get(p.id,0)+amt
        if fallback:
            self.fb_given+=amt;self.extra[p.id][3]+=amt;self.extra[a.id][4]+=amt
        else:self.parent_given+=amt
    def care_stage(self,ids):
        load={};fbload={}
        kids=[self.agents[i] for i in ids if self.agents[i].birth and self.agents[i].age+1<self.D]
        self.crng.shuffle(kids)
        for a in kids:
            self.childticks+=1
            parents=[self.agents[p] for p in (a.mother,a.father) if p in self.agents]
            orphan=not parents
            if orphan:self.orphan+=1;self.life[a.id][7]+=1
            donors=[p for p in parents if self.mature(p) and self.dist(a,p)<=self.pr and self.available(p)]
            no_parent=not donors
            if no_parent:self.noparent+=1;self.extra[a.id][8]+=1
            g=self.frac(a.age+1)
            need=min(max(0,math.ceil(2+6*(1-g))-a.energy),math.ceil(3*(1-g)))
            self.requests+=need;self.life[a.id][1]+=need
            if not need:continue
            rem=need
            amt=min(rem,self.esc.get(a.id,0))
            if amt:
                self.esc[a.id]-=amt;self.stock-=amt;a.energy+=amt;rem-=amt;self.draws+=amt;self.delivered+=amt
                self.life[a.id][2]+=amt;self.extra[a.id][2]+=amt;self.res_ticks+=1
            # Same R002 parental tie-breaking even if reserve meets need (separate random stream unaffected by readiness).
            self.crng.shuffle(donors);donors.sort(key=lambda p:p.energy,reverse=True)
            for p in donors:
                amt=min(rem,max(0,p.energy-8))
                if not amt:continue
                assert p.id in (a.mother,a.father)
                self.transfer(p,a,amt,load,False);rem-=amt
            before=rem
            if rem and self.fr:
                other=[p for p in self.agents.values() if p.id not in (a.id,a.mother,a.father) and self.mature(p) and p.energy>16 and self.dist(a,p)<=self.fr and self.available(p) and uniform(self.seed,self.tick,p.id,291)<.25 and fbload.get(p.id,0)<2]
                other.sort(key=lambda p:(self.dist(a,p),-p.energy,p.id))
                for p in other:
                    amt=min(rem,2-fbload.get(p.id,0),max(0,p.energy-16))
                    if not amt:continue
                    self.transfer(p,a,amt,load,True);fbload[p.id]=fbload.get(p.id,0)+amt;rem-=amt
                    if rem==0:break
            if rem<before:self.fb_ticks+=1
            self.unmet+=rem
            if rem<need:self.recipticks+=1
            if orphan:self.od+=need;self.of+=need-rem;self.extra[a.id][9]+=need;self.extra[a.id][10]+=need-rem
            if no_parent:self.nd+=need;self.nf+=need-rem;self.extra[a.id][11]+=need;self.extra[a.id][12]+=need-rem
        return load
    def close_reserve(self,a,matured):
        rem=self.esc.pop(a.id,0)
        if not rem:return
        self.stock-=rem
        if matured:
            amt=min(rem,self.c.max_energy-a.energy);a.energy+=amt;rem-=amt;self.release_child+=amt;self.extra[a.id][5]+=amt
        for p_id in (a.mother,a.father):
            p=self.agents.get(p_id)
            if p is None:continue
            amt=min(rem,self.c.max_energy-p.energy);p.energy+=amt;rem-=amt;self.refund+=amt;self.extra[p.id][6]+=amt
        self.resloss+=rem;self.lost+=rem;self.extra[a.id][7]+=rem
    def plan(self,f,m,fc,mc):
        if not self.B and not self.Q:return (0,0)
        surplus=[f.energy-fc-self.B,m.energy-mc-self.B]
        if min(surplus)<0 or sum(surplus)<self.Q:return None
        order=sorted((0,1),key=lambda i:(-surplus[i],i));needed=self.Q;pay=[0,0]
        for i in order:
            pay[i]=min(needed,surplus[i]);needed-=pay[i]
        assert needed==0
        return tuple(pay)
    def step(self):
        c=self.c;self.tick+=1
        add=(self.food<c.food_capacity)&self.growth[self.tick-1];self.food+=add;self.regrown+=int(add.sum())
        ids=list(self.agents);self.order.shuffle(ids);existing=set(ids);used=set()
        load=self.care_stage(ids)
        for i in ids:
            a=self.agents[i];a.age+=1;isadult=self.mature(a)
            self.sex_actions[a.sex]+=1;a.actions+=1
            if isadult:self.adult_actions[a.sex]+=1;self.life[i][6]+=1
            else:self.childact+=1
            cost=min(a.energy,c.metabolism);a.energy-=cost;self.spent+=cost
            if a.energy==0:
                if isadult:self.adult_starved[a.sex]+=1
                if self.life[i][0]<0:self.immature_deaths+=1
                self.close_reserve(a,False);self.die(a,'starved');continue
            if a.age>=c.max_age:
                if self.life[i][0]<0:self.immature_deaths+=1
                self.close_reserve(a,False);self.die(a,'aged');continue
            if self.life[i][0]<0 and isadult:
                self.life[i][0]=self.tick;self.matured+=1;self.close_reserve(a,True)
            dest=self.move.choice(self.free(a)+[a.cell]);del self.occupied[a.cell];self.occupied[dest]=i;a.cell=dest
            cap=a.cap if a.birth==0 else self.roundcap(a.cap*self.frac(a.age))
            if load.get(i,0) and self.tc:
                newcap=self.roundcap(cap*max(0,1-self.tc*load[i]));assert 0<=newcap<=cap
                self.lostcap[a.sex]+=cap-newcap;self.life[i][5]+=cap-newcap;cap=newcap
            eaten=min(int(self.food[dest]),cap,c.max_energy-a.energy);self.food[dest]-=eaten;a.energy+=eaten;a.harvest+=eaten;self.eaten+=eaten;self.sex_eaten[a.sex]+=eaten;self.sex_pos[a.sex]+=1
            if not isadult:self.childharvest+=eaten;self.life[i][8]+=eaten
            if not isadult or a.energy<c.birth_threshold or i in used or self.rep.random()>=c.birth_probability:continue
            self.proposals+=1;share=a.energy//2
            ax,ay=a.cell%self.W,a.cell//self.W; cand=[];best=self.radius+1
            for p in self.agents.values():
                if not self.mature(p) or p.sex==a.sex or p.energy<c.birth_threshold or p.id in used or p.id not in existing:continue
                dist=abs(p.cell%self.W-ax)+abs(p.cell//self.W-ay)
                if dist<=self.radius and dist<=best:
                    if dist<best:cand=[];best=dist
                    cand.append(p)
            if not cand:self.blocked_mate+=1;continue
            p=self.rep.choice(cand)
            if self.consent.random()>=.90:self.blocked_consent+=1;continue
            f,m=(a,p) if a.sex==0 else (p,a);free=self.free(f)
            if not free:self.blocked_space+=1;continue
            fc=math.ceil(share*self.fshare);mc=share-fc;pay=self.plan(f,m,fc,mc)
            if pay is None:self.defer+=1;continue
            assert self.mature(f) and self.mature(m) and f.sex==0 and m.sex==1 and f.energy>=c.birth_threshold and m.energy>=c.birth_threshold and f.id not in used and m.id not in used
            assert f.energy>fc and m.energy>mc and fc+mc==share and sum(pay)==self.Q
            for p,amt,deposit in ((f,fc,pay[0]),(m,mc,pay[1])):
                p.energy-=amt+deposit;assert p.energy>0 and p.energy>=self.B
                p.children+=1;p.contribution+=amt;self.sex_parent[p.sex]+=1;self.sex_contrib[p.sex]+=amt;used.add(p.id)
                self.extra[p.id][0]+=deposit
            child=self.add(self.rep.choice(free),share,self.sex_rng.randrange(2),self.tick,f.id,m.id)
            if self.Q:self.esc[child.id]=self.Q;self.stock+=self.Q;self.deposits+=self.Q;self.extra[child.id][1]=self.Q
            assert child.id not in existing and child.age==0 and child.actions==0
    def stats(self):
        r=super().stats();r[7]+=self.stock
        return r+[self.defer,self.stock,self.deposits,self.draws,self.release_child,self.refund,self.resloss,self.fb_given,self.parent_given,self.noparent,self.od,self.of,self.nd,self.nf,self.fb_ticks,self.res_ticks]
    def check(self,row):
        c=self.c;assert len(self.occupied)==len(self.agents) and all(self.occupied[a.cell]==a.id and 0<a.energy<=c.max_energy and 0<=a.age<c.max_age for a in self.agents.values())
        assert np.all((self.food>=0)&(self.food<=c.food_capacity))
        assert row[0]==60+self.births-self.starved-self.aged
        assert row[1]==30+self.sex_birth[0]-self.sex_starved[0]-self.sex_aged[0] and row[2]==30+self.sex_birth[1]-self.sex_starved[1]-self.sex_aged[1]
        assert row[6]==self.initial_food+self.regrown-self.eaten and row[7]==self.initial_body+self.eaten-self.spent-self.lost
        assert self.proposals==self.births+self.blocked_mate+self.blocked_consent+self.blocked_space+self.defer
        assert sum(self.sex_parent)==2*self.births and self.births==self.matured+self.immature_deaths+row[39]
        assert self.requests==self.delivered+self.unmet and sum(self.given)+self.draws==self.delivered and self.parent_given+self.fb_given==sum(self.given)
        assert self.stock==self.deposits-self.draws-self.release_child-self.refund-self.resloss==sum(self.esc.values())
        assert all(i in self.agents and not self.mature(self.agents[i]) and v>=0 for i,v in self.esc.items())
        assert sum(self.sex_actions)==sum(self.adult_actions)+self.childact
        assert self.orphan<=self.noparent<=self.childticks and self.recipticks<=self.childticks and self.of<=self.od<=self.nd<=self.requests and self.nf<=self.nd
def simulate(seed,r,design):
    w=W(seed,r,design);series=np.zeros((T+1,len(MET)),np.int32);series[0]=w.stats();w.check(series[0])
    for t in range(1,T+1):w.step();row=w.stats();w.check(row);series[t]=row
    events=w.events+[w.record(a,'alive') for a in w.agents.values()]
    assert len(events)==60+w.births
    return series,events
