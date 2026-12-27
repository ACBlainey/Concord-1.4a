"""V001-equivalent matched recursions; reproductive-role labels are not human gender."""
import random, math, csv, json, gzip
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import original001 as old
T=500;SEEDS=np.arange(8201,8249);ENVS=(.16,.24)
# name, pair radius (0 solo), variable cap, sex association delta, F contribution fraction
DESIGNS=[('solo_fixed',0,0,0,.5),('solo_var',0,1,0,.5),('solo_d05',0,1,.5,.5),('solo_d1',0,1,1,.5)]
DESIGNS += [(f'pair_r{r}',r,0,0,.5) for r in (1,3,6,12,68)]
DESIGNS += [(f'pair_var_r{r}',r,1,0,.5) for r in (12,68)]
DESIGNS += [(f'pair_d{tag}_r{r}',r,1,d,.5) for r in (12,68) for d,tag in ((.5,'05'),(1,'1'))]
DESIGNS += [('pair_skew_r68',68,0,0,.75),('pair_d1_skew_r68',68,1,1,.75)]
GENDERS=['F','M'];MET=['population','female','male','births','starved','aged','food','body_energy','eaten','regrown','spent','lost','f_birth','m_birth','f_starved','m_starved','f_aged','m_aged','f_actions','m_actions','f_eaten','m_eaten','f_contrib','m_contrib','f_parent','m_parent','f_capsum','m_capsum','proposals','blocked_mate','blocked_consent','blocked_space','f_founders','m_founders','f_positive_actions','m_positive_actions']
@dataclass(slots=True)
class A:
    id:int;cell:int;energy:int;sex:int;cap:int;birth:int;mother:int=-1;father:int=-1;age:int=0;harvest:int=0;actions:int=0;contribution:int=0;children:int=0
class World:
    def __init__(self,seed,regrowth,design):
        self.seed=seed;self.name,self.radius,self.var,self.delta,self.fshare=design
        self.c=old.Config(regrowth=regrowth)
        c=self.c;self.W=c.width;self.H=c.height;self.N=c.width*c.height
        init=random.Random(seed);self.food=np.array([init.randrange(c.food_capacity+1) for _ in range(self.N)],np.int16)
        self.growth=np.random.default_rng(seed+100000).random((T,self.N))<regrowth
        self.order=random.Random(seed+200000);self.move=random.Random(seed+300000);self.rep=random.Random(seed+400000);self.traits=random.Random(seed+500000);self.consent=random.Random(seed+600000)
        self.sex_rng=random.Random(seed+700000);self.agents={};self.occupied={};self.events=[];self.nextid=0;self.tick=0
        self.births=self.starved=self.aged=self.eaten=self.regrown=self.spent=self.lost=0
        self.sex_birth=[0,0];self.sex_starved=[0,0];self.sex_aged=[0,0];self.sex_actions=[0,0];self.sex_eaten=[0,0];self.sex_contrib=[0,0];self.sex_parent=[0,0];self.sex_pos=[0,0]
        self.proposals=self.blocked_mate=self.blocked_consent=self.blocked_space=0
        sexes=[0]*30+[1]*30;self.sex_rng.shuffle(sexes)
        for cell,sex in zip(init.sample(range(self.N),c.initial_population),sexes):
            self.add(cell,c.initial_energy,sex,0)
        self.initial_food=int(self.food.sum());self.initial_body=sum(a.energy for a in self.agents.values())
        self.neighbors=[]
        for cell in range(self.N):
            x,y=cell%self.W,cell//self.W
            self.neighbors.append(tuple(y1*self.W+x1 for x1,y1 in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)) if 0<=x1<self.W and 0<=y1<self.H))
    def add(self,cell,energy,sex,birth,mother=-1,father=-1):
        # All arms consume same independent trait draws per ID; no sex-based assigned role other than reproduction.
        base=self.traits.choices([2,3,4,5,6],[.1,.2,.4,.2,.1])[0];coin=self.traits.random()
        shift=int(self.delta)+(coin<self.delta-int(self.delta))
        cap=base+(shift if sex else -shift) if self.var else 4
        a=A(self.nextid,cell,energy,sex,cap,birth,mother,father);self.nextid+=1
        assert cell not in self.occupied and cap>=1
        self.agents[a.id]=a;self.occupied[cell]=a.id
        if birth:
            self.births+=1;self.sex_birth[sex]+=1
        return a
    def record(self,a,reason):
        return [a.id,a.sex,a.cap,a.birth,a.mother,a.father,self.tick,reason,a.age,a.energy,a.harvest,a.actions,a.contribution,a.children]
    def die(self,a,reason):
        self.lost+=a.energy
        if reason=='starved':self.starved+=1;self.sex_starved[a.sex]+=1
        else:self.aged+=1;self.sex_aged[a.sex]+=1
        self.events.append(self.record(a,reason));del self.occupied[a.cell];del self.agents[a.id]
    def free(self,a):return [z for z in self.neighbors[a.cell] if z not in self.occupied]
    def step(self):
        c=self.c;self.tick+=1
        add=(self.food<c.food_capacity)&self.growth[self.tick-1];self.food+=add;self.regrown+=int(add.sum())
        ids=list(self.agents);self.order.shuffle(ids);existing=set(ids);used=set()
        for i in ids:
            a=self.agents[i];a.age+=1
            self.sex_actions[a.sex]+=1;a.actions+=1
            cost=min(a.energy,c.metabolism);a.energy-=cost;self.spent+=cost
            if a.energy==0:self.die(a,'starved');continue
            if a.age>=c.max_age:self.die(a,'aged');continue
            dest=self.move.choice(self.free(a)+[a.cell]);del self.occupied[a.cell];self.occupied[dest]=i;a.cell=dest
            eaten=min(int(self.food[dest]),a.cap,c.max_energy-a.energy);self.food[dest]-=eaten;a.energy+=eaten;a.harvest+=eaten;self.eaten+=eaten;self.sex_eaten[a.sex]+=eaten;self.sex_pos[a.sex]+=1
            if a.energy<c.birth_threshold or i in used or self.rep.random()>=c.birth_probability:continue
            self.proposals+=1
            share=a.energy//2
            if self.radius:
                ax,ay=a.cell%self.W,a.cell//self.W
                cand=[];best=self.radius+1
                for p in self.agents.values():
                    if p.sex==a.sex or p.energy<c.birth_threshold or p.id in used or p.id not in existing:continue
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
                assert f.sex==0 and m.sex==1 and f.energy>=c.birth_threshold and m.energy>=c.birth_threshold and f.id not in used and m.id not in used
                assert f.energy>fc and m.energy>mc and fc+mc==share
                for p,amt in ((f,fc),(m,mc)):
                    p.energy-=amt;p.children+=1;p.contribution+=amt;self.sex_parent[p.sex]+=1;self.sex_contrib[p.sex]+=amt;used.add(p.id)
                mother,father=f.id,m.id
            else:
                free=self.free(a)
                if not free:self.blocked_space+=1;continue
                a.energy-=share;a.children+=1;a.contribution+=share;self.sex_parent[a.sex]+=1;self.sex_contrib[a.sex]+=share
                mother,father=(a.id,-1) if a.sex==0 else (-1,a.id)
            child=self.add(self.rep.choice(free),share,self.sex_rng.randrange(2),self.tick,mother,father)
            assert child.id not in existing and child.age==0 and child.actions==0
    def stats(self):
        sexcount=[0,0];caps=[0,0];founder=[0,0];energ=0
        for a in self.agents.values():
            sexcount[a.sex]+=1;caps[a.sex]+=a.cap;founder[a.sex]+=a.birth==0;energ+=a.energy
        return [sum(sexcount),*sexcount,self.births,self.starved,self.aged,int(self.food.sum()),energ,self.eaten,self.regrown,self.spent,self.lost,*self.sex_birth,*self.sex_starved,*self.sex_aged,*self.sex_actions,*self.sex_eaten,*self.sex_contrib,*self.sex_parent,*caps,self.proposals,self.blocked_mate,self.blocked_consent,self.blocked_space,*founder,*self.sex_pos]
    def check(self,row):
        c=self.c;assert len(self.occupied)==len(self.agents) and all(self.occupied[a.cell]==a.id and 0<a.energy<=c.max_energy and 0<=a.age<c.max_age for a in self.agents.values())
        assert np.all((self.food>=0)&(self.food<=c.food_capacity))
        assert row[0]==60+self.births-self.starved-self.aged
        assert row[1]==30+self.sex_birth[0]-self.sex_starved[0]-self.sex_aged[0] and row[2]==30+self.sex_birth[1]-self.sex_starved[1]-self.sex_aged[1]
        assert row[6]==self.initial_food+self.regrown-self.eaten and row[7]==self.initial_body+self.eaten-self.spent-self.lost
        assert self.proposals==self.births+self.blocked_mate+self.blocked_consent+self.blocked_space
        assert sum(self.sex_parent)==self.births*(2 if self.radius else 1)
def simulate(seed,regrowth,design):
    w=World(seed,regrowth,design);series=np.zeros((T+1,len(MET)),np.int32)
    series[0]=w.stats();w.check(series[0])
    for t in range(1,T+1):
        w.step();row=w.stats();w.check(row);series[t]=row
    events=w.events+[w.record(a,'alive') for a in w.agents.values()]
    assert len(events)==60+w.births
    return series,events
def main():
    for r in ENVS:
        raw=np.zeros((len(DESIGNS),len(SEEDS),T+1,len(MET)),np.int32)
        with gzip.open(f'lives_r{r:.2f}.csv.gz','wt',newline='') as f:
            out=csv.writer(f);out.writerow(['design','seed','id','sex','cap','birth','mother','father','last_tick','status','age','last_energy','harvest','actions','contribution','children'])
            for k,seed in enumerate(SEEDS):
                for j,design in enumerate(DESIGNS):
                    v,events=simulate(int(seed),r,design);raw[j,k]=v
                    out.writerows([design[0],int(seed),*e] for e in events)
                if (k+1)%8==0:print('regrowth',r,'seeds done',k+1,flush=True)
        np.savez_compressed(f'raw_r{r:.2f}.npz',series=raw,metrics=np.array(MET),designs=np.array(DESIGNS),seeds=SEEDS,regrowth=r)
        print(r,len(SEEDS)*len(DESIGNS),'complete',flush=True)
if __name__=='__main__':main()
