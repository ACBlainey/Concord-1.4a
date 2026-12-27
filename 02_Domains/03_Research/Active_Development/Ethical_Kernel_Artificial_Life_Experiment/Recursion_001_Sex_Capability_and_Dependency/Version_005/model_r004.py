"""Independent material and labour provision, synthetic voluntary specialisation."""
import model_r003 as prev
from model_r003 import np,random,math,T,SEEDS,ENVS,uniform
# name, delta, reserveQ, legacy, role propensity, specialist variable skill, standby time, non-parent radius, random dispatch
D=[]
for prefix,delta in [('H',None),('A',1)]:
    D += [(prefix+'_'+n,delta,q,legacy,p,skill,standby,rad,rnd) for n,q,legacy,p,skill,standby,rad,rnd in [
        ('legacy0',0,True,0,False,0,68,False),('legacy16',16,True,0,False,0,68,False),
        ('parent0',0,False,0,False,0,68,False),('parent16',16,False,0,False,0,68,False),
        ('general25',16,False,.25,False,0,68,False),('sham25',16,False,.25,False,10,68,False),
        ('skill10',16,False,.10,True,10,68,False),('skill25',16,False,.25,True,10,68,False),
        ('skill50',16,False,.50,True,10,68,False),('skill100',16,False,1,True,10,68,False),
        ('skill25random',16,False,.25,True,10,68,True),('skill25local',16,False,.25,True,10,6,False),
        ('skill25_Q0',0,False,.25,True,10,68,False),('skill25free',16,False,.25,True,0,68,False)]]
assert len(D)==28
EXTRA=['material_unmet','labour_unmet','time_service','time_standby','role_ticks','role_active_ticks','worker_ticks','role_units','nonparent_units','parent_work_units','reserve_work_units','F_work_units','M_work_units','lowcap_work_units','highcap_work_units','skill8_work_units','skill12_work_units','general_work_units','unique_workers','role_mature_actions','role_mature_starved','nonrole_mature_actions','nonrole_mature_starved']
MET=prev.MET+EXTRA
LEXTRA=['role_member','potential_skill','role_ticks','role_active_ticks','worker_ticks','units_served','role_units','nonparent_units','reserve_units','service_time','standby_time','role_mature_actions','role_mature_starved','nonrole_mature_actions','nonrole_mature_starved']
LIFE=prev.LIFE+LEXTRA
class W(prev.W):
    def __init__(self,seed,r,design):
        name,delta,q,self.legacy,self.prop,self.skill,self.standby,self.rr,self.rnd=design
        self.wlife={};self.material_unmet=self.labour_unmet=self.service_time=self.standby_time=0
        self.role_ticks=self.role_active_ticks=self.worker_ticks=self.role_units=self.nonparent_units=self.parent_work_units=self.reserve_work_units=0
        self.sex_work=[0,0];self.low_work=self.high_work=self.skill8=self.skill12=self.general_work=0;self.unique=set()
        # Role status is persistent propensity, not compulsory duty. Individual energy may suspend it.
        super().__init__(seed,r,(name,delta,8 if q else 0,q,0,68,0))
        if not self.legacy:self.tc=.01
    def add(self,*args,**kwargs):
        a=super().add(*args,**kwargs)
        member=int(uniform(self.seed,0,a.id,401)<self.prop);potential=8 if uniform(self.seed,0,a.id,509)<.5 else 12
        self.wlife[a.id]=[member,potential,*([0]*(len(LEXTRA)-2))]
        return a
    def record(self,a,reason):return super().record(a,reason)+self.wlife[a.id]
    def die(self,a,reason):
        # Check scheduled mature role class at death; not causal evaluation of membership.
        if not self.legacy and reason=='starved' and self.mature(a):
            self.wlife[a.id][12 if self.wlife[a.id][0] else 14]+=1
        super().die(a,reason)
    def care_stage(self,ids):
        if self.legacy:return super().care_stage(ids)
        load={};active=set();served_tick=set();active_served=set();material_load={}
        adults=[self.agents[i] for i in ids if self.mature(self.agents[i])]
        for p in adults:
            if self.wlife[p.id][0] and p.energy>=8:
                active.add(p.id);self.role_ticks+=1;self.wlife[p.id][2]+=1
                if self.standby:
                    load[p.id]=self.standby;self.standby_time+=self.standby;self.wlife[p.id][10]+=self.standby
        # Ordered by parent supply as before. All active roles are candidate time providers.
        volunteers=[p for p in adults if p.id in active]
        kids=[self.agents[i] for i in ids if self.agents[i].birth and self.agents[i].age+1<self.D]
        self.crng.shuffle(kids)
        for a in kids:
            self.childticks+=1
            parents=[self.agents[p] for p in (a.mother,a.father) if p in self.agents]
            orphan=not parents
            if orphan:self.orphan+=1;self.life[a.id][7]+=1
            donors=[p for p in parents if self.mature(p)]
            no_parent=not donors
            if no_parent:self.noparent+=1;self.extra[a.id][8]+=1
            g=self.frac(a.age+1);need=min(max(0,math.ceil(2+6*(1-g))-a.energy),math.ceil(3*(1-g)))
            self.requests+=need;self.life[a.id][1]+=need
            if not need:continue
            rem=need;from_reserve=0
            self.crng.shuffle(donors);donors.sort(key=lambda p:p.energy,reverse=True)
            candidates={p.id:p for p in donors}
            for p in volunteers:
                if self.dist(a,p)<=self.rr:candidates[p.id]=p
            # Select one unit at a time; classify material insufficiency before labour.
            while rem:
                reserve=self.esc.get(a.id,0)
                source=None if reserve else next((p for p in donors if p.energy>8),None)
                if not reserve and source is None:self.material_unmet+=rem;break
                pool=[]
                for p in candidates.values():
                    if p.energy<8:continue
                    duration=self.wlife[p.id][1] if p.id in active and self.skill else 15
                    if load.get(p.id,0)+duration>100:continue
                    tie=uniform(self.seed,self.tick,p.id,601+a.id*19+(need-rem))
                    k=(tie,p.id) if self.rnd else (p.cap*duration,duration,tie,p.id)
                    pool.append((k,p,duration))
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
        return load
    def step(self):
        # Track scheduled mature actions exactly as parent scheduler (newborns do not act same tick).
        if not self.legacy:
            for a in self.agents.values():
                if a.birth==0 or a.age+1>=self.D:
                    self.wlife[a.id][11 if self.wlife[a.id][0] else 13]+=1
        super().step()
    def stats(self):
        r=super().stats()
        # cumulative adult action counts across individual records (stored dictionaries even after death)
        if self.legacy:act=[0]*4
        else:act=[sum(v[j] for v in self.wlife.values()) for j in (11,12,13,14)]
        return r+[self.material_unmet,self.labour_unmet,self.service_time,self.standby_time,self.role_ticks,self.role_active_ticks,self.worker_ticks,self.role_units,self.nonparent_units,self.parent_work_units,self.reserve_work_units,*self.sex_work,self.low_work,self.high_work,self.skill8,self.skill12,self.general_work,len(self.unique),*act]
    def check(self,row):
        super().check(row)
        if not self.legacy:
            assert self.material_unmet+self.labour_unmet==self.unmet
            assert self.parent_work_units+self.nonparent_units==self.delivered==sum(self.sex_work)==self.skill8+self.skill12+self.general_work
            assert self.reserve_work_units==self.draws and self.service_time==8*self.skill8+12*self.skill12+15*self.general_work
            assert self.role_active_ticks<=self.role_ticks and self.role_units<=self.delivered
            assert self.service_time+self.standby_time<=100*sum(self.adult_actions)
            assert row[-4]+row[-2]==sum(self.adult_actions) and row[-3]+row[-1]==sum(self.adult_starved)
def simulate(seed,r,d):
    w=W(seed,r,d);series=np.zeros((T+1,len(MET)),np.int32);series[0]=w.stats();w.check(series[0])
    for t in range(1,T+1):w.step();row=w.stats();w.check(row);series[t]=row
    events=w.events+[w.record(a,'alive') for a in w.agents.values()]
    assert len(events)==60+w.births
    return series,events
