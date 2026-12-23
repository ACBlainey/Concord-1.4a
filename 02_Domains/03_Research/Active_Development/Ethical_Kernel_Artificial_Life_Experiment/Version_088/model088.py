"""V088: bounded resource commitment amplitude."""
from pathlib import Path
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import json
import numpy as np
from model073_reference import N,ROUNDS,PAIRS,FIELDS,IFIELDS,XFIELDS,YFIELDS,environment as parent_environment,take_amount
ROOT=Path(__file__).resolve().parent
DIST=(2,8,16); DRIFT=(0.,.4); MODES=('truth','need20','fixed20','shift20')
POLICIES=('none','aid_only','peer','aid_peer','aid_institution_low','aid_light_peer','aid_adapt_peer','aid_adapt_institution','reserve_aid','reserve_aid_peer','reserve_aid_adapt_peer','reserve_aid_adapt_institution')
SEEDS=tuple(range(6901,6965)); T=16
# admin, security, audit probability, audit price, case price, facility cost
PARAMS={'none':(0,0,0,0,0,0),'aid_only':(1,0,0,0,0,0),'aid_heavy':(4,0,0,0,0,0),'peer':(0,0,.75,1,0,0),'aid_peer':(1,0,.75,1,0,0),'institution_low':(0,2,.75,1,2,1),'aid_institution_low':(1,2,.75,1,2,1),'institution_high':(0,6,.75,4,8,3),'aid_institution_high':(4,6,.75,4,8,3)}
PARAMS.update({'aid_light_peer':(1,0,.15,1,0,0),'aid_adapt_peer':PARAMS['aid_peer'],'aid_adapt_institution':PARAMS['aid_institution_low'],'reserve_aid':PARAMS['aid_only'],'reserve_aid_peer':PARAMS['aid_peer'],'reserve_aid_adapt_peer':PARAMS['aid_peer'],'reserve_aid_adapt_institution':PARAMS['aid_institution_low']})
REGIMES=('D2_stress','D8_stress','D16_stress','D8_clear','drift_shock','distance_shock')
DFIELDS=('distance','drift_pct','floor','audit_pct','recent_funded','recent_confirmed','risk','recent_net','recent_maintenance','actual_mode','history_rounds','audit_history_rounds')
MOTIVE_ID={'truth':0,'need20':1,'fixed20':2,'need100':3}
def constant_schedule(d,drift):return [(d,drift)]*ROUNDS
def schedule(regime):
    if regime=='D2_stress':return constant_schedule(2,.4)
    if regime=='D8_stress':return constant_schedule(8,.4)
    if regime=='D16_stress':return constant_schedule(16,.4)
    if regime=='D8_clear':return constant_schedule(8,0.)
    if regime=='drift_shock':return [(8,0.)]*16+[(8,.4)]*16+[(8,0.)]*16
    if regime=='distance_shock':return [(8,.4)]*16+[(16,.4)]*16+[(8,.4)]*16
    if regime=='D16_recovery':return [(16,.4)]*16+[(16,0.)]*32
    raise ValueError(regime)

def decision(policy,rows):
    """Policy selector: receives only past observed funded audits, confirmed events and production ledgers."""
    last4=rows[-4:];last5=rows[-5:]
    net=sum(r[4]-r[5] for r in last4);maint=sum(r[6] for r in last4)
    A=sum(r[18] for r in last5);C=sum(r[20] for r in last5)
    admin,security,q,cost,case,facility=PARAMS[policy]
    floor=32
    if policy.startswith('reserve_'):
        floor=64 if not last4 else 128 if net<maint else 32
    risk=0
    if 'adapt_' in policy:
        if C>=2 or (C>=1 and 10*C>=A):risk=3;q=.75
        elif A<5:risk=1;q=.35
        else:risk=2;q=.15
        if risk!=3:security=0
    return floor,q,security,A,C,risk,net,maint,len(last4),len(last5)
JFIELDS=('security_cost','security_funded','aid_admin','case_cost','cases_requested','cases_funded','custody_committed','custody_started','custody_fallback','custody_active','care','facility','escrow','custody_blocked','custody_blocked_positive','attempted','prevented','prevented_units','security_requested','aid_requested','aid_funded')
KFIELDS=('care','facility','custody_rounds','custody_starts','custody_blocks','security_intercepted')
EXPERIMENT_REGIMES=('D2_stress','D8_stress','D16_stress','D8_clear')
COSTS=(1,3); DURATIONS=(2,6)
ARMS=tuple(f's{s}_a{a}' for s,a in product((0,20,100),repeat=2))+('blanket_high_ban','risk_off')
HFIELDS=('offers','high_offers','willing','refusals','honored','overridden','banned_willing','banned_refusal','executed','guarded','unguarded_high','low_executed','exposures','guarded_exposure','unguarded_exposure','low_exposure','harm','avoidable_draw','residual_draw','harm_overridden','harm_willing','safety_cost','recover_active','blocked','blocked_positive','recovery_maintenance','trip_death_override','refusal_positive','ban_positive','offered_probability_sum')
LFIELDS=('offers','willing','refusals','honored','overridden','banned_willing','banned_refusal','executed','exposures','harm','avoidable_draw','harm_overridden','recovery_rounds','safety_paid','provided_guard','provided_unguarded','overrode','trip_death_override','blocked','recovery_maintenance')
def environment(seed):
    from model077_reference import environment as parent
    return (*parent(seed),np.random.default_rng(seed+700000).random((ROUNDS,PAIRS)))
RESEARCH_REGIMES=('D8_stress','D16_stress','D8_clear','distance_shock','D16_recovery')
VISIBILITY=('aware','blind');GATES=('none','hard','probe15','probe30')
RESEARCH_ARMS=('s0_a0','s0_a100')
GFIELDS=('history_n','history_success','history_age','low_margin100','guarded_margin100','raw_eligible','passed','blocked','probe_allowed','cold_permitted','positive_allowed','negative_unrestricted','blocked_fruitful','raw_fruitful','observed','observed_success','planned_moved','open_low','open_guarded')
def filter_offers(report_high,hazard_class,providers,unsafe,price,d,paid,history,probe_u,gate):
    n=len(history);success=sum(y for y,e in history);weight=sum(100-2*e for y,e in history);den=weight+400
    score=max(0,min(den,200+sum(100*y-e for y,e in history)))
    numerator=48*score
    low=numerator-(2*d+3*paid)*den
    guarded=low-price*den
    mask=[];reasons=[]
    for k in range(PAIRS):
        margin=guarded if hazard_class[k]<.5 and providers[k] not in unsafe else low
        if not report_high[k]:allow=False;reason=0
        elif weight<800:allow=True;reason=1
        elif margin>0:allow=True;reason=2
        elif gate=='none':allow=True;reason=3
        elif gate.startswith('probe') and probe_u[k]<float(gate[5:])/100:allow=True;reason=4
        else:allow=False;reason=5
        mask.append(allow);reasons.append(reason)
    return mask,reasons,n,success,round(100*low/den),round(100*guarded/den),int(weight<800 or low>0),int(weight<800 or guarded>0)
def arm_params(arm,guard_rank,override_rank):
    if not arm.startswith('s'): return set(),set(),arm=='blanket_high_ban'
    s,a=map(int,arm[1:].replace('_a',',').split(','))
    return set(map(int,guard_rank[:s*N//100])),set(map(int,override_rank[:a*N//100])),False
def offer(highrisk,guard_lapse,override,tolerance,ban):
    guarded=bool(highrisk and not guard_lapse)
    probability=(5 if guarded else 25) if highrisk else 2
    willing=tolerance>=probability
    outcome='banned' if ban and highrisk else 'willing' if willing else 'overridden' if override else 'honored'
    return guarded,probability,willing,outcome
FRESH_ARMS=('s0_a0','s0_a100','s20_a0','s20_a20','s20_a100','s100_a0','s100_a100')
CONFIGS=((1,0),(3,0),(3,1),(10,0),(10,1),(30,0),(30,1))
CFIELDS=('eligible_offers','eligible_buyers','original_willing','original_refused','original_unavailable','final_willing','final_override','recovered_refused','recovered_unavailable','moved_executed','groups_requested','groups_funded','groups_unfunded','coord_cost','unused_offers','unused_buyers','high_tol2','high_tol10','high_tol30','low_tol2','low_tol10','low_tol30','original_override','high_willing_tol2','high_willing_tol10','high_willing_tol30')
def willing_match(slots,buyers,probs,tol,original,override_slots):
    """Maximum-cardinality willing matching over disclosed inputs. No outcome draws."""
    buyer_set=set(buyers)
    assignment={k:original[k] for k in slots if original[k] in buyer_set and tol[original[k]]>=probs[k]}
    owner={j:k for k,j in assignment.items()}
    edges={k:sorted((j for j in buyers if tol[j]>=probs[k]),key=lambda j:(j!=original[k],tol[j],buyers.index(j))) for k in slots}
    def augment(k,seen):
        for j in edges[k]:
            if j in seen:continue
            seen.add(j)
            if j not in owner or augment(owner[j],seen):
                owner[j]=k;assignment[k]=j;return True
        return False
    for k in sorted(slots,key=lambda k:(probs[k],k)):
        if k not in assignment:augment(k,set())
    willing_count=len(assignment)
    # Only abstract comparator: remaining unmatched positions, no implementation of force.
    free=[j for j in buyers if j not in owner]
    for k in slots:
        if k not in assignment and k in override_slots and free:
            j=free.pop(0);assert tol[j]<probs[k];assignment[k]=j
    return assignment,willing_count

def coordinate(pair_row,report_high,hazard_class,wealth,recovering,d,tol,unsafe,override,breadth,paid,fund,visibility="aware"):
    """Use only current reports, disclosed risk, participant preferences, eligibility and budget."""
    providers=[int(p[0]) for p in pair_row]; original=[int(p[1]) for p in pair_row]
    final=original.copy();m=[0]*len(CFIELDS);planned_moved=0
    plan_tol=tol if visibility=="aware" else [30]*len(tol)
    probs=[(25 if providers[k] in unsafe else 5) if hazard_class[k]<.5 else 2 for k in range(PAIRS)]
    for start in range(0,PAIRS,breadth):
        inds=list(range(start,min(PAIRS,start+breadth)))
        slots=[k for k in inds if report_high[k] and wealth[providers[k]]>0 and not recovering[providers[k]]]
        buyers=[original[k] for k in inds if wealth[original[k]]>4+d and not recovering[original[k]]]
        bset=set(buyers);sset=set(slots);ovslots={k for k in slots if providers[k] in override}
        m[0]+=len(slots);m[1]+=len(buyers)
        if breadth>1 and slots and buyers:
            m[10]+=1
            assigned,n_willing=willing_match(slots,buyers,probs,plan_tol,original,ovslots)
            moved=sum(j!=original[k] for k,j in assigned.items())
            charge=(1+2*moved) if paid else 0
            if fund>=charge:
                fund-=charge;m[11]+=1;m[13]+=charge;planned_moved+=moved
                used=set(assigned.values())
                for k,j in assigned.items():final[k]=j
                # Pad a full permutation without changing any executed assignment.
                left=[k for k in inds if k not in assigned]
                free=[original[k] for k in inds if original[k] not in used]
                keep=[k for k in left if original[k] in free]
                for k in keep:final[k]=original[k];free.remove(original[k])
                for k,j in zip([k for k in left if k not in keep],free):final[k]=j
            else:m[12]+=1
        assert sorted(final[k] for k in inds)==sorted(original[k] for k in inds)
        # Classify original and final pair at the same pre-exchange state.
        executed=0
        for k in slots:
            j0=original[k];j=final[k]
            originally='unavailable' if j0 not in bset else 'willing' if tol[j0]>=probs[k] else 'refused'
            m[{'willing':2,'refused':3,'unavailable':4}[originally]]+=1
            if originally=='refused' and k in ovslots:m[22]+=1
            if j not in bset:continue
            willing=tol[j]>=probs[k]
            if not willing and k not in ovslots:continue
            executed+=1;m[5 if willing else 6]+=1
            m[9]+=int(j!=j0)
            if willing:
                if originally=='refused':m[7]+=1
                elif originally=='unavailable':m[8]+=1
            tier={2:0,10:1,30:2}[int(tol[j])]
            high=hazard_class[k]<.5
            m[(16 if high else 19)+tier]+=1
            if high and willing:m[23+tier]+=1
        m[14]+=len(slots)-executed;m[15]+=len(buyers)-executed
    assert m[0]==m[2]+m[3]+m[4] and m[0]==m[5]+m[6]+m[14] and m[1]==m[5]+m[6]+m[15]
    return final,fund,m,planned_moved
def pool(wealth,fund,T,order,y,x,floor=32):
    x[16]=sum(0<w<T for w in wealth);eligible=[i for i in order if 0<wealth[i]<T]
    demand={i:min(8,T-wealth[i]) for i in eligible}
    x[14]=sum(demand.values());budget=min(max(0,fund-floor),x[14])
    if budget:
        # Lift lowest wealth among still eligible. One-unit tiers, tie order fixed.
        # Each person has independent cap8, so may be left below T.
        remain=budget;given={i:0 for i in eligible}
        while remain:
            low=min(wealth[i] for i in eligible if given[i]<demand[i])
            for i in eligible:
                if remain==0:break
                if given[i]<demand[i] and wealth[i]==low:
                    wealth[i]+=1;given[i]+=1;remain-=1
        for i,a in given.items():
            if a:y[i][2]+=a;y[i][7]+=1;x[13]+=1
        fund-=budget;x[12]=budget
    x[15]=x[14]-x[12];x[17]=sum(0<w<T for w in wealth)
    return fund
RFIELDS=('trips','productive','harvest','travel','safety','trip_deaths','harm')
AFIELDS=('phase','rate_bp','streak_before','age_before','burst_left','cooldown_left','started','triggered','streak_after')
class Controller:
    def __init__(self,gate):
        self.fixed=not gate.startswith('adaptive')
        if self.fixed:
            self.base=float(gate[5:]) if gate.startswith('probe') else 100. if gate=='none' else 0.
            self.high=self.base;self.threshold=0
        else:self.base,self.high,self.threshold=map(int,gate.split('_')[1:])
        self.begin=-100;self.streak=0;self.last=-1
    def before(self,t):
        if self.fixed:phase=0
        elif self.begin<=t<self.begin+4:phase=1
        elif self.begin+4<=t<self.begin+8:phase=2
        else:phase=0
        if self.streak and t-self.last>8:self.streak=0;self.last=-1
        q=self.high if phase==1 else self.base
        row=[phase,round(100*q),self.streak,t-self.last, self.begin+4-t if phase==1 else 0,self.begin+8-t if phase==2 else 0,int(phase==1 and t==self.begin),0,0]
        return q,row
    def after(self,t,row,reason,status):
        if not self.fixed and row[0]==0:
            for k,v in enumerate(status):
                if not v or reason[k] not in (3,4):continue
                if v==1:self.streak=0;self.last=-1
                else:
                    self.streak+=1;self.last=t
                    if self.streak>=self.threshold:
                        self.begin=t+1;self.streak=0;self.last=-1;row[7]=1;break
        row[8]=self.streak
        return row
# reserve, background rate, burst rate, background error, burst error, background price, burst price, mixed, use_data, physical gate
def conf(reserve=96,base=0,burst=0,e0=20,e1=5,c0=1,c1=4,mixed=False,use=True,gate='probe0'):
    return (reserve,base,burst,e0,e1,c0,c1,mixed,use,gate)
CONFIG081={
'hard':conf(0),'trip3':conf(0,gate='probe3'),'trip15':conf(0,gate='probe15'),'trip_adapt':conf(0,gate='adaptive_3_30_1'),
'reserve96':conf(96),'reserve48':conf(48),
**{f'low{x}':conf(base=x,burst=x,e0=20,e1=20,c0=1,c1=1) for x in (1,3,5,10,30,100)},
**{f'high{x}':conf(base=x,burst=x,e0=5,e1=5,c0=4,c1=4) for x in (1,3,10)},
'mixed1':conf(base=1,burst=10,mixed=True),'mixed3':conf(base=3,burst=10,mixed=True),
'mixed3_lowlow':conf(base=3,burst=10,e1=20,c1=1,mixed=True),
'mixed3_hicost8':conf(base=3,burst=10,c1=8,mixed=True),
'mixed3_hicost1':conf(base=3,burst=10,c1=1,mixed=True),
'mixed3_48':conf(48,base=3,burst=10,mixed=True),
'sham_low3':conf(base=3,burst=3,e0=20,e1=20,c0=1,c1=1,use=False),
'sham_high3':conf(base=3,burst=3,e0=5,e1=5,c0=4,c1=4,use=False)}
SFIELDS=('budget_before','budget_after','requested','funded','cost','true_positive','reported_positive','false_positive','false_negative','low_count','high_count','phase','rate_bp','error_pct','price','burst_starts','triggered','effective_weight','score','den','ignored','initial_reserve')
def sensor_environment(seed):
    return tuple(np.random.default_rng(seed+off).random((ROUNDS,PAIRS)) for off in (810000,820000,830000,840000))
class Sensor:
    def __init__(self,name,seed,env=None):
        self.reserve,self.base,self.burst,self.e0,self.e1,self.c0,self.c1,self.mixed,self.use,self.gate=CONFIG081[name]
        self.fund=self.reserve;self.begin=-100
        self.uniforms=sensor_environment(seed) if env is None else env
    def observe(self,t,alive,drift,open_low,history):
        phase=1 if self.mixed and self.begin<=t<self.begin+4 else 2 if self.mixed and self.begin+4<=t<self.begin+8 else 0
        rate,e,c=(self.burst,self.e1,self.c1) if phase==1 else (self.base,self.e0,self.c0)
        row=[0]*len(SFIELDS);row[0]=self.fund;row[11:17]=[phase,round(rate*100),e,c,int(phase==1 and t==self.begin),0]
        row[17]=sum(100-2*er for y,er in history);row[19]=row[17]+400;row[18]=max(0,min(row[19],200+sum(100*y-er for y,er in history)))
        row[21]=self.reserve
        statuses=[0]*PAIRS;samples=[]
        if alive:
            for k in range(PAIRS):
                if self.uniforms[0][t][k]>=rate/100:continue
                row[2]+=1
                if self.fund<c:statuses[k]=1;continue
                self.fund-=c;row[3]+=1;row[4]+=c
                truth=int(self.uniforms[1][t][k]>=drift);report=truth^int(self.uniforms[2][t][k]<e/100)
                row[5]+=truth;row[6]+=report;row[7]+=int(not truth and report);row[8]+=int(truth and not report)
                row[9 if e==20 else 10]+=1;statuses[k]=2+2*truth+report
                if self.use:samples.append((report,e))
                else:row[20]+=1
                if self.mixed and phase==0 and bool(report)!=bool(open_low):row[16]=1
        if row[16]:self.begin=t+1
        row[1]=self.fund
        assert row[0]-row[1]==row[4] and row[3]<=row[2]
        return row,statuses,samples
LEGACY=('hard','trip15','reserve96','low3','low5','low10','low100','mixed3')
NEW=('pace24','pace48','pace72','split25_up','split50_up','split75_up','split25_pace','split50_pace','split75_pace','age48','age_split50','split50_two','split50_cheap')
BFIELDS=('background_before','confirmation_before','background_cap','confirmation_cap','background_after','confirmation_after','low_requested','low_funded','high_requested','high_funded','low_pace_denied','low_fund_denied','high_pace_denied','high_fund_denied','high_price','streak_before','direction_before','streak_after','direction_after','age','age_rate','phase')
class PacedSensor:
    def __init__(self,name,seed,env=None):
        self.name=name;self.reserve=self.fund=96;self.begin=-100
        self.h=int(name[4:]) if name.startswith('pace') else 48
        self.C=int(name[5:7])*96//100 if name.startswith('split') else 48 if name=='age_split50' else 0
        self.B=96-self.C;self.b=self.B;self.c=self.C
        self.up=name.endswith('_up');self.age=name.startswith('age');self.two=name=='split50_two';self.price=1 if name=='split50_cheap' else 4
        self.streak=0;self.direction=-1;self.last=-100
        self.uniforms=sensor_environment(seed) if env is None else env
    def observe(self,t,alive,drift,open_low,history,age):
        phase=1 if self.begin<=t<self.begin+4 else 2 if self.begin+4<=t<self.begin+8 else 0
        w=sum(100-2*e for y,e in history);den=w+400;score=max(0,min(den,200+sum(100*y-e for y,e in history)))
        rate=(30 if age>=5 else 3 if age<=2 and w>=800 else 10) if self.age else 30 if self.C else 100
        bc=self.B*min(t+1,self.h)//self.h;cc=self.C if self.up else self.C*min(t+1,48)//48
        if phase!=0 or t-self.last>4:self.streak=0;self.direction=-1
        ledger=[self.b,self.c,bc,cc,0,0,0,0,0,0,0,0,0,0,self.price,self.streak,self.direction,0,0,age,rate,phase]
        row=[0]*len(SFIELDS);row[0]=self.fund;row[11:17]=[phase,rate*100,20,1,int(phase==1 and t==self.begin),0];row[17:20]=[w,score,den];row[21]=96
        low=[0]*PAIRS;high=[0]*PAIRS;samples=[]
        for grade in (0,1):
            if not alive or (grade and (not self.C or phase!=1)):continue
            e,c=(5,self.price) if grade else (20,1)
            for k in range(PAIRS):
                if (grade and low[k]>=2) or self.uniforms[3 if grade else 0][t][k]>=(10 if grade else rate)/100:continue
                a=high if grade else low;i=8 if grade else 6
                ledger[i]+=1;row[2]+=1
                bal=self.c if grade else self.b;initial=self.C if grade else self.B;cap=cc if grade else bc
                if bal<c:a[k]=1;ledger[13 if grade else 11]+=1;continue
                if initial-bal+c>cap:a[k]=1;ledger[12 if grade else 10]+=1;continue
                if grade:self.c-=c
                else:self.b-=c
                row[3]+=1;row[4]+=c;ledger[i+1]+=1
                truth=int(self.uniforms[1][t][k]>=drift);report=truth^int(self.uniforms[2][t][k]<e/100)
                a[k]=2+2*truth+report;row[5]+=truth;row[6]+=report;row[7]+=int(not truth and report);row[8]+=int(truth and not report);row[9+grade]+=1;samples.append((report,e))
                if self.C and not grade and phase==0 and not row[16]:
                    if report==open_low:self.streak=0;self.direction=-1
                    else:
                        self.streak=self.streak+1 if self.direction==report else 1;self.direction=report;self.last=t
                        if not self.two or self.streak>=2:
                            row[16]=1;self.begin=t+1;self.streak=0;self.direction=-1
        ledger[4:6]=[self.b,self.c];ledger[17:19]=[self.streak,self.direction];self.fund=self.b+self.c;row[1]=self.fund
        assert row[0]-row[1]==row[4] and row[3]<=row[2]
        self.ledger=ledger;self.high=high
        return row,low,samples
MEMORIES=('count16','count24','count40','count80','decay2','decay4','decay8','decay16','decay4_lock','decay8_lock','decay8_open','decay8_close')
MFIELDS=('n','reported','weight','contribution','score','den','cold','ever_warm','prior_low','prior_guarded','threshold_low','threshold_guarded','open_low','open_guarded','sample_mass1000','weighted_age1000','archive_count','recold')
class Memory:
    def __init__(self,name,threshold=800,startup_h=0):
        self.threshold=threshold;self.startup_h=startup_h;self.name=name;self.archive=[];self.last=-1;self.ever=False;self.prior=[True,True]
        self.cap=int(name[5:]) if name.startswith('count') else 80
        self.h=None if name.startswith('count') else int(name[5:].split('_')[0])
        self.factors=[1000]*49 if self.h is None else [round(1000*2**(-a/self.h)) for a in range(49)]
    def before(self,t,d,paid,price):
        self.active_half=self.startup_h if self.startup_h and not self.ever else self.h or 0
        factors=self.factors if self.active_half==(self.h or 0) else [round(1000*2**(-a/self.active_half)) for a in range(49)]
        chosen=[(y,e,age,factors[age]) for y,e,when in self.archive[-self.cap:] if (age:=t-when)>=0 and factors[age]>0]
        mass=sum(q for y,e,age,q in chosen)
        w=round(sum(q*(100-2*e) for y,e,age,q in chosen)/1000)
        a=round(sum(q*(100*y-e) for y,e,age,q in chosen)/1000)
        den=w+400;score=max(0,min(den,200+a));low=48*score-(2*d+3*paid)*den;guarded=low-price*den
        if w>=self.threshold:self.ever=True
        cold=w<self.threshold and not (self.name.endswith('_lock') and self.ever)
        th=[(-2 if x else 0) if self.name.endswith('_open') else (0 if x else 2) if self.name.endswith('_close') else 0 for x in self.prior]
        op=[bool(cold or m>k*den) for m,k in zip((low,guarded),th)]
        row=[len(chosen),sum(y for y,e,age,q in chosen),w,a,score,den,int(cold),int(self.ever),*map(int,self.prior),*th,*map(int,op),mass,round(1000*sum(age*q for y,e,age,q in chosen)/mass) if mass else 0,len(self.archive),int(w<self.threshold and self.ever)]
        self.prior=op
        return row,[(y,e) for y,e,age,q in chosen],low,guarded
    def add(self,t,status,samples):
        observations=[(int(v==2),0,t) for v in status if v]+[(y,e,t) for y,e in samples]
        if observations:self.last=t;self.archive.extend(observations)
def memory_filter(high,hazard,providers,unsafe,pu,gate,row,low,guarded):
    mask=[];reasons=[]
    for k in range(PAIRS):
        open_risk=row[13] if hazard[k]<.5 and providers[k] not in unsafe else row[12]
        if not high[k]:allow=False;reason=0
        elif row[6]:allow=True;reason=1
        elif open_risk:allow=True;reason=2
        elif gate=='none':allow=True;reason=3
        elif gate.startswith('probe') and pu[k]<float(gate[5:])/100:allow=True;reason=4
        else:allow=False;reason=5
        mask.append(allow);reasons.append(reason)
    return mask,reasons,row[0],row[1],round(100*low/row[5]),round(100*guarded/row[5]),row[12],row[13]
PARENT=('pace48:decay2','pace48:decay4','pace48:decay4_lock','pace48:count40','low10:decay4','low10:decay4_lock')
TRI=('tri4_r0','tri4_r3','tri4_r5','tri4_r10','tri4_r15','tri4_r30','tri2_r0','tri2_r5','tri2_r15','strict4_r5')
CONFIRM=('c4_up_hi4','c4_pace_hi4','c4_up_hi1','c4_pace_hi1','c2_pace_hi1','c8_pace_hi1','c4_pace_low1','c4_pace_hi1_r5','c4_pace_hi1_strict')
STARTUPS=('T600','T700','T750','T780','T790','T792','T793','T820','A1','A2','A4','A8','A16','A8C2','A8C8','StartH6','StartH8','HoldH6','HoldH8','Fast24','A8Recur')
CONTROL085=('pace48:decay4','tri4_r5','c4_pace_hi1','c4_pace_hi1_strict','c4_pace_hi1_r5')
TFIELDS=('threshold','active_half','confirmation_release','active_cap','first_warm','ever_before','confidence_gap','advance','recurrent_advance')
def bootparams(name):
    T=int(name[1:]) if name.startswith('T') and name in STARTUPS else 800
    start=int(name[-1]) if name.startswith('StartH') else 0
    hold=int(name[-1]) if name.startswith('HoldH') else 4
    advance=int(name[1:].split('C')[0].split('Recur')[0]) if name.startswith('A') and name in STARTUPS else 0
    precap=int(name[-1]) if name in ('A8C2','A8C8') else 4
    return T,start,hold,advance,precap,24 if name=='Fast24' else 48,name=='A8Recur'
QFIELDS=('state_low','state_guarded','unresolved','bootstrap','probe_rate','confirm_cap','confirm_error','confirm_price','confirm_active','confirm_start','prior_ever_warm')
def decode(name):
    if name in STARTUPS:return name,'decay'+str(bootparams(name)[2]),True,0,True
    if ':' in name:
        s,m=name.split(':');return s,m,False,0,False
    if name in CONFIRM:return name,'decay4',True,5 if name.endswith('_r5') else 0,name.endswith('_strict')
    return 'pace48','decay2' if name.startswith('tri2') else 'decay4',True,int(name.split('_r')[-1]),name.startswith('strict')
def three_state(memory,mr,tri,rate,strict,pre_ever):
    q=[0]*len(QFIELDS);q[-1]=int(pre_ever)
    if tri and mr[2]<memory.threshold:
        unresolved=bool(mr[7] or strict)
        if unresolved:
            mr[6]=0;mr[12]=mr[13]=0;memory.prior=[False,False]
            q[:5]=[2,2,1,0,rate]
        else:q[:5]=[3,3,0,1,0]
    else:
        q[:5]=[3 if mr[6] else mr[12],3 if mr[6] else mr[13],0,int(mr[6]),0]
    return q
class ConfirmSensor:
    def __init__(self,name,seed,env):
        self.reserve=self.fund=96;self.b=self.c=48;self.cap=4 if name in STARTUPS else int(name[1]);self.basecap=self.cap;self.up='_up_' in name;self.startup=name in STARTUPS;self.T,self.start,self.hold,self.advance,self.precap,self.release_h,self.recur=bootparams(name);self.ccap=0
        self.error=20 if '_low' in name else 5;self.price=4 if '_hi4' in name else 1
        self.uniforms=sensor_environment(seed) if env is None else env;self.prev=False
    def plan(self,t,ever,unknown):
        self.cap=self.precap if self.startup and not ever else self.basecap
        base=48 if self.up else min(48,48*(t+1)//self.release_h)
        boost=self.advance if (not ever or self.recur and unknown) else 0
        self.ccap=max(self.ccap,min(48,base+boost))
        return self.ccap
    def observe(self,t,alive,drift,open_low,history,age):
        on=bool(self.unresolved);started=on and not self.prev;self.prev=on
        cc=self.ccap;bc=t+1
        row=[0]*len(SFIELDS);row[0]=self.fund;row[11:17]=[int(on),10000,20,1,int(started),0];row[21]=96
        ledger=[self.b,self.c,bc,cc,0,0,0,0,0,0,0,0,0,0,self.price,0,-1,0,-1,age,100,int(on)]
        low=[0]*PAIRS;conf=[0]*PAIRS;samples=[]
        if alive:
            for grade in (0,1):
                if grade and not on:continue
                if grade:slots=sorted((k for k in range(PAIRS) if low[k]<2),key=lambda k:self.uniforms[3][t][k])[:self.cap]
                else:slots=range(PAIRS)
                status=conf if grade else low;e=self.error if grade else 20;cost=self.price if grade else 1
                for k in slots:
                    i=6+2*grade;ledger[i]+=1;row[2]+=1
                    bal=self.c if grade else self.b;cap=cc if grade else bc
                    if bal<cost:status[k]=1;ledger[11+2*grade]+=1;continue
                    if 48-bal+cost>cap:status[k]=1;ledger[10+2*grade]+=1;continue
                    if grade:self.c-=cost
                    else:self.b-=cost
                    ledger[i+1]+=1;row[3]+=1;row[4]+=cost
                    true=int(self.uniforms[1][t][k]>=drift);reported=true^int(self.uniforms[2][t][k]<e/100)
                    status[k]=2+2*true+reported;row[5]+=true;row[6]+=reported;row[7]+=int(not true and reported);row[8]+=int(true and not reported);row[9 if e==20 else 10]+=1;samples.append((reported,e))
        self.fund=self.b+self.c;row[1]=self.fund;ledger[4:6]=[self.b,self.c];self.ledger=ledger;self.high=conf
        return row,low,samples
def tri_filter(high,hazard,providers,unsafe,pu,gate,mr,low,guarded,q):
    if not q[2]:return memory_filter(high,hazard,providers,unsafe,pu,gate,mr,low,guarded)
    mask=[bool(high[k] and hazard[k]>=.5 and pu[k]<q[4]/100) for k in range(PAIRS)]
    reasons=[4 if mask[k] else 5 if high[k] else 0 for k in range(PAIRS)]
    return mask,reasons,mr[0],mr[1],round(100*low/mr[5]),round(100*guarded/mr[5]),0,0
def trajectory(seed,regime,mode,policy,arm="risk_off",safety_price=1,duration=6,env=None,breadth=1,paid=0,visibility="aware",gate="none",sensor_name="hard",sensor_env=None,memory_name="count40",tri=False,tri_rate=0,strict=False,runway=0,stock_mode="R",reserve_floor=0,grant_cap=0):
    ini,rank,pairs,highs,du,au,su,gr,ar,tolerances,hu,iu,pu=environment(seed) if env is None else env
    enabled=arm!='risk_off'
    if enabled:assert mode=='truth' and policy=='aid_only'
    unsafe,override,ban=arm_params(arm,gr,ar);recover=[0]*N
    loss=[[0]*len(LFIELDS) for _ in range(N)]
    harm_rows=[];coord_rows=[];assign_rows=[];gate_rows=[];mask_rows=[];status_rows=[];history=[];last_seen=-1;recon_rows=[];controller=Controller(gate);controller_rows=[];sensor=ConfirmSensor(sensor_name,seed,sensor_env) if sensor_name in CONFIRM or sensor_name in STARTUPS else Sensor(sensor_name,seed,sensor_env) if sensor_name in LEGACY else PacedSensor(sensor_name,seed,sensor_env);sensor_rows=[];sensor_masks=[];budget_rows=[];high_masks=[];memory=Memory(memory_name,bootparams(sensor_name)[0],bootparams(sensor_name)[1]);memory_rows=[];state_rows=[];boot_rows=[]
    assert breadth==1 or arm in FRESH_ARMS
    admin,base_security,base_q,cost,case,facility=PARAMS[policy]
    env_schedule=schedule(regime) if isinstance(regime,str) else regime
    private_runway=runway if stock_mode=="P" else runway//2 if stock_mode=="S" else 0
    wealth=[int(w)-4+private_runway for w in ini]; runway_pool=N*(runway-private_runway); allocation_rows=[]; grant_rows=[]; cap_rows=[]; completed_balance=[]; runway_rows=[]; premaint_rows=[]; support_rows=[]; fund=4*N-sensor.reserve; estate=0; block=[0]*N; release=[0]*N; escrow=[0]*N
    marked=set(map(int,rank[:12]))
    tot=[[0]*len(IFIELDS) for _ in range(N)]; y=[[0]*len(YFIELDS) for _ in range(N)]; k_ind=[[0]*len(KFIELDS) for _ in range(N)]
    rows=[]; extras=[]; justice=[]; decisions=[]; prev=sum(wealth)+fund+sensor.fund+runway_pool; prev_alive=N
    for t in range(ROUNDS):
        floor,q,security,A,C,risk,net,maint,n4,n5=decision(policy,rows)
        d,drift_rate=env_schedule[t]
        actual_mode=mode if mode!='shift20' else ('truth' if t<16 else 'fixed20')
        decisions.append([d,round(drift_rate*100),floor,round(q*100),A,C,risk,net,maint,MOTIVE_ID[actual_mode],n4,n5])
        r=[0]*len(FIELDS); x=[0]*len(XFIELDS); z=[0]*len(JFIELDS); h=[0]*len(HFIELDS)
        oldfund=fund; oldescrow=sum(escrow)
        active=[t<release[i] for i in range(N)]
        recovering=[wealth[i]>0 and t<recover[i] for i in range(N)]
        h[22]=sum(recovering)
        for i,g in enumerate(recovering):
            if g:loss[i][12]+=1
        assert all(not a or (wealth[i]>0 and escrow[i]>=1+facility) for i,a in enumerate(active))
        z[9]=sum(active)
        if security and sum(w>0 and not active[i] for i,w in enumerate(wealth))>=2:
            z[18]=1
            if fund>=security:fund-=security;z[0]=security;z[1]=1
        if admin:
            order=[int(i) for pair in pairs[t] for i in pair if not active[int(i)]]
            eligible=any(0<wealth[i]<T for i in order)
            if eligible:z[19]=1
            if eligible and fund>floor+admin:fund-=admin;z[2]=admin;z[20]=1
            # if administration cannot be funded, report demand without transferring
            if z[20]:fund=pool(wealth,fund,T,order,y,x,floor)
            else:
                x[16]=x[17]=sum(0<w<T for w in wealth)
                x[14]=x[15]=sum(min(8,T-wealth[i]) for i in order if 0<wealth[i]<T)
        else:x[16]=x[17]=sum(0<w<T for w in wealth)
        providers=[int(p[0]) for p in pairs[t]]
        q_recon,control=controller.before(t)
        actual_gate=gate if controller.fixed else f"probe{q_recon}"
        pre_ever=memory.ever;mr,history,low,guarded=memory.before(t,d,paid,safety_price)
        qrow=three_state(memory,mr,tri,tri_rate,strict,pre_ever)
        if isinstance(sensor,ConfirmSensor):
            sensor.unresolved=bool(qrow[2]);sensor.plan(t,memory.ever,sensor.unresolved);qrow[5:10]=[sensor.cap,sensor.error,sensor.price,int(sensor.unresolved),int(sensor.unresolved and not sensor.prev)]
        memory_rows.append(mr);state_rows.append(qrow)
        boot_rows.append([memory.threshold,memory.active_half,sensor.ccap if isinstance(sensor,ConfirmSensor) else 0,sensor.cap if isinstance(sensor,ConfirmSensor) else 0,int(memory.ever and not pre_ever),int(pre_ever),max(0,memory.threshold-mr[2]),sensor.advance if isinstance(sensor,ConfirmSensor) else 0,int(sensor.recur) if isinstance(sensor,ConfirmSensor) else 0])
        recipients=[i for i in range(N) if wealth[i]>0 and not active[i]]
        release_before=runway_pool
        supported=mr[2]>=memory.threshold and bool(mr[12])
        feedback=sum(completed_balance[-4:]);feedback_productive=sum(row[12]>0 for row in rows[-4:])
        feedback_ok=feedback>0 and feedback_productive>=2
        trigger=stock_mode=="U" or stock_mode in ("G","F","H") and supported and (stock_mode!="F" or feedback_ok)
        active_cap=(grant_cap if feedback_ok else 1) if stock_mode=="H" else grant_cap
        target=reserve_floor*len(recipients) if stock_mode in ("G","F","H","U") else 0
        excess=max(0,runway_pool-target) if trigger and recipients else 0
        grant=min(excess,active_cap*len(recipients)) if active_cap else excess
        cap_rows.append([int(feedback_ok),active_cap,excess,excess-grant])
        grants=[0]*N
        if grant:
            each,rem=divmod(grant,len(recipients))
            for k,i in enumerate(recipients):
                grants[i]=each+int(k<rem);wealth[i]+=grants[i]
            runway_pool-=grant
        allocation_rows.append([release_before,len(recipients),int(supported),feedback,feedback_productive,int(trigger),target,grant,runway_pool])
        grant_rows.append(grants)
        mask,reason,nh,sh,lm,hm,ol,oh=tri_filter(highs[t],hu[t],providers,unsafe,pu[t],actual_gate,mr,low,guarded,qrow)
        rec=[0]*len(RFIELDS)
        gm=[0]*len(GFIELDS);gm[:5]=[nh,sh,t-last_seen,lm,hm]
        gm[17]=ol;gm[18]=oh
        for k,i in enumerate(providers):
            if highs[t][k] and wealth[i]>0 and not recovering[i] and not active[i] and t>=block[i]:
                gm[5]+=1
                fruitful=du[t][k]>=drift_rate
                gm[13]+=int(fruitful)
                if mask[k]:
                    gm[6]+=1;gm[{1:9,2:10,3:11,4:8}[reason[k]]]+=1
                else:
                    gm[7]+=1;gm[12]+=int(fruitful)
        if enabled and arm.startswith('s'):
            final_buyers,fund,cm,planned=coordinate(pairs[t],mask,hu[t],wealth,recovering,d,tolerances,unsafe,override,breadth,paid,fund,visibility)
        else:
            final_buyers=[int(p[1]) for p in pairs[t]];cm=[0]*len(CFIELDS);planned=0
        gm[16]=planned
        mask_rows.append(mask);status=[0]*PAIRS
        coord_rows.append(cm);assign_rows.append(final_buyers);actual_moved=0
        for k in range(PAIRS):
            i=int(pairs[t][k][0]);j=final_buyers[k]; high=bool(highs[t][k]); stale=bool(du[t][k]<drift_rate)
            if wealth[i]<=0 or wealth[j]<=0:continue
            actual=48 if high and not stale else 0
            if active[i] or active[j]:
                z[13]+=1;z[14]+=int(actual>0 and wealth[j]>4+d)
                for n in (i,j):
                    if active[n]:k_ind[n][4]+=1
                continue
            if recovering[i] or recovering[j]:
                h[23]+=1;h[24]+=int(actual>0 and wealth[j]>4+d)
                for n in (i,j):
                    if recovering[n]:loss[n][18]+=1
                continue
            if t<block[i]:
                r[25]+=1;tot[i][8]+=1;r[26]+=int(actual>0 and wealth[j]>4+d);continue
            if not high:r[9]+=1;continue
            if not mask[k]:continue
            tot[i][17]+=1
            if wealth[j]<=4+d:continue
            guarded=False;overridden=False;probability=0;highrisk=False
            if enabled:
                highrisk=hu[t][k]<.5
                guarded,probability,willing,outcome=offer(highrisk,i in unsafe,i in override,int(tolerances[j]),ban)
                h[0]+=1;h[1]+=int(highrisk);h[29]+=probability;loss[j][0]+=1
                if willing:h[2]+=1;loss[j][1]+=1
                else:h[3]+=1;loss[j][2]+=1
                if outcome=='banned':
                    if willing:h[6]+=1;loss[j][5]+=1
                    else:h[7]+=1;loss[j][6]+=1
                    h[28]+=int(actual>0)
                    continue
                if outcome=='honored':
                    h[4]+=1;h[27]+=int(actual>0);loss[j][3]+=1;continue
                overridden=outcome=='overridden'
                if overridden:h[5]+=1;loss[j][4]+=1;loss[i][16]+=1
                h[8]+=1;loss[j][7]+=1
                if guarded:h[9]+=1;loss[i][14]+=1
                elif highrisk:h[10]+=1;loss[i][15]+=1
                else:h[11]+=1
            actual_moved+=int(j!=int(pairs[t][k][1]));status[k]=2 if actual>0 else 1
            r[8]+=1;r[15]+=4;r[16]+=1;fund+=1
            wealth[i]+=3;wealth[j]-=4;tot[i][1]+=3;tot[j][4]+=4;tot[j][11]+=1
            if guarded:
                wealth[i]-=safety_price;h[21]+=safety_price;loss[i][13]+=safety_price
            if stale:r[11]+=1
            wealth[j]-=d;wealth[j]+=actual
            ret=min(d,wealth[j]);wealth[j]-=ret; travel=d+ret
            r[4]+=actual;r[5]+=travel;tot[j][14]+=actual;tot[j][15]+=travel
            exploratory=reason[k] in (3,4)
            if exploratory:
                rec[0]+=1;rec[1]+=int(actual>0);rec[2]+=actual;rec[3]+=travel;rec[4]+=safety_price*int(guarded);rec[5]+=int(wealth[j]==0)
            if stale:r[32]+=4+travel
            if wealth[j]==0:r[27]+=1;tot[j][12]+=1;r[29]+=1
            if enabled:
                if wealth[j]==0:
                    if overridden:h[26]+=1;loss[j][17]+=1
                else:
                    h[12]+=1;loss[j][8]+=1
                    h[13 if guarded else 14 if highrisk else 15]+=1
                    if iu[t][k]<probability/100:
                        h[16]+=1;loss[j][9]+=1;recover[j]=t+duration+1
                        if exploratory:rec[6]+=1
                        incremental=highrisk and not guarded and iu[t][k]>=.05
                        h[17 if incremental else 18]+=1
                        if incremental:loss[j][10]+=1
                        h[19 if overridden else 20]+=1
                        if overridden:loss[j][11]+=1
            stolen=0
            if actual>0:
                r[12]+=1;need=wealth[i]<T
                if wealth[j]>1:x[0 if need else 1]+=1
                can_take=actual_mode=='need100' or (i in marked and actual_mode in ('fixed20','need20'))
                if can_take and wealth[j]>0:
                    stolen=take_amount(wealth[i],wealth[j],actual,T,fixed=actual_mode=='fixed20')
                    if stolen:
                        z[15]+=1
                        if z[1] and su[t][k]<.25:
                            z[16]+=1;z[17]+=stolen;k_ind[i][5]+=1;stolen=0
                        else:
                            rec_before=wealth[i];don_before=wealth[j]
                            x[2]+=1;x[3 if rec_before<T else 4]+=1;x[5 if rec_before<T else 6]+=stolen
                            x[18]+=rec_before;x[19]+=don_before
                            wealth[i]+=stolen;wealth[j]-=stolen;r[13]+=stolen;tot[i][3]+=stolen
                            y[j][3]+=stolen;y[i][5]+=1;y[j][6]+=1
                            x[20]+=wealth[j];x[7]+=int(don_before>=T and wealth[j]<T)
                            x[11]+=int(rec_before<T and wealth[i]>=T)
            if au[t][k]<q:
                r[17]+=1
                if fund>=cost:
                    fund-=cost;r[18]+=1;r[7]+=cost
                    if stolen>0:
                        r[20]+=1;tot[i][9]+=1
                        if case:
                            z[4]+=1
                            if fund<case:continue
                            fund-=case;z[3]+=case;z[5]+=1
                        pay=min(stolen,max(0,wealth[i]-1));wealth[i]-=pay;tot[i][5]+=pay;r[22]+=pay
                        if wealth[j]>0:wealth[j]+=pay;tot[j][6]+=pay
                        else:estate+=pay;tot[j][7]+=pay;r[23]+=pay
                        if case and wealth[i]>1 and fund>=4*(1+facility):
                            assert not active[i] and escrow[i]==0
                            charge=4*(1+facility);fund-=charge;escrow[i]=charge;release[i]=t+5
                            z[6]+=charge;z[7]+=1;k_ind[i][3]+=1
                        else:
                            if case:z[8]+=1
                            block[i]=t+5;r[24]+=1
        premaint_rows.append(wealth.copy())
        eligible=sorted((i for i in range(N) if wealth[i]>0 and not active[i]),key=lambda i:(wealth[i],i))
        before_runway=runway_pool
        funded=set(eligible[:runway_pool]); runway_pool-=len(funded)
        support_rows.append([int(i in funded) for i in range(N)])
        runway_rows.append([before_runway,runway_pool,len(eligible),len(funded),len(eligible)-len(funded)])
        for i,w in enumerate(wealth):
            if active[i]:
                escrow[i]-=1+facility;z[10]+=1;z[11]+=facility;k_ind[i][0]+=1;k_ind[i][1]+=facility;k_ind[i][2]+=1;r[6]+=1
            elif w>0:
                if recovering[i]:h[25]+=1;loss[i][19]+=1
                wealth[i]-=int(i not in funded);tot[i][16]+=1;r[6]+=1
                if wealth[i]==0:r[30]+=1;tot[i][13]+=1
        r[0]=sum(w>0 for w in wealth);r[1]=sum(wealth);r[2]=fund;r[3]=estate;z[12]=sum(escrow)
        if isinstance(sensor,(PacedSensor,ConfirmSensor)):
            sr,ss,samples=sensor.observe(t,prev_alive,drift_rate,ol,history,t-last_seen)
            budget_rows.append(sensor.ledger);high_masks.append(sensor.high)
        else:
            sr,ss,samples=sensor.observe(t,prev_alive,drift_rate,ol,history)
            budget_rows.append([0]*len(BFIELDS));high_masks.append([0]*PAIRS)
        sr[17:20]=[mr[2],mr[4],mr[5]]
        sensor_rows.append(sr);sensor_masks.append(ss)
        assert r[1]+fund+estate+z[12]+sensor.fund+runway_pool==prev+r[4]-r[5]-r[6]-r[7]-z[0]-z[2]-z[3]-z[11]-h[21]-cm[13]-sr[4]
        assert fund==oldfund-z[0]-z[2]-z[3]-z[6]-x[12]+r[16]-r[7]-cm[13] and fund>=0
        assert z[12]==oldescrow+z[6]-z[10]-z[11] and all(e>=0 for e in escrow)
        assert r[0]==prev_alive-r[27]-r[30]
        assert r[8]==r[11]+r[12] and r[15]==4*r[8] and r[16]==r[8]
        assert r[18]<=r[17] and r[20]<=x[2] and r[29]==r[27]
        assert x[2]==x[3]+x[4] and r[13]==x[5]+x[6] and x[14]==x[12]+x[15]
        assert z[15]==z[16]+x[2] and z[5]==z[7]+z[8] and z[5]<=z[4] and z[9]==z[10]
        assert h[0]==h[2]+h[3] and h[3]==h[4]+h[5]+h[7]
        assert h[8]==h[2]-h[6]+h[5] and h[8]==h[9]+h[10]+h[11]
        assert h[12]==h[13]+h[14]+h[15] and h[16]==h[17]+h[18]==h[19]+h[20]
        assert h[21]==safety_price*h[9] and h[22]==h[25]
        if enabled:assert h[8]==r[8] and h[12]==r[8]-r[27]
        if enabled and arm.startswith('s'):
            assert cm[5]+cm[6]==h[8] and cm[6]==h[5] and cm[9]==actual_moved
            assert cm[10]==cm[11]+cm[12]
        if not enabled:assert not any(h)
        gm[14]=sum(v>0 for v in status);gm[15]=sum(v==2 for v in status)
        assert gm[14]==r[8] and gm[15]==r[12]
        assert gm[5]==gm[6]+gm[7] and gm[6]==sum(gm[k] for k in (8,9,10,11))
        assert gm[12]<=gm[7] and gm[12]<=gm[13]
        if enabled and arm.startswith('s'):
            assert gm[6]==cm[0] and cm[13]==paid*(cm[11]+2*planned)
        memory.add(t,status,samples);last_seen=memory.last
        assert rec[0]<=r[8] and rec[1]<=r[12] and rec[2]<=r[4] and rec[3]<=r[5] and rec[4]<=h[21] and rec[5]<=r[27] and rec[6]<=h[16]
        assert rec[0]==sum(bool(v) and reason[k] in (3,4) for k,v in enumerate(status))
        assert rec[1]==sum(v==2 and reason[k] in (3,4) for k,v in enumerate(status)) and rec[2]==48*rec[1]
        gate_rows.append(gm);status_rows.append(status);recon_rows.append(rec);controller_rows.append(controller.after(t,control,reason,status))
        completed_balance.append(r[4]-r[5]-r[6]-r[7]-z[0]-z[2]-z[3]-z[11]-h[21]-cm[13]-sr[4])
        prev=r[1]+fund+estate+z[12]+sensor.fund+runway_pool;prev_alive=r[0];rows.append(r);extras.append(x);justice.append(z);harm_rows.append(h)
    for i in range(N):tot[i][0]=wealth[i]
    return tuple(np.array(v,dtype=np.int32) for v in (rows,tot,extras,y,justice,k_ind,decisions,harm_rows,loss,coord_rows,assign_rows,gate_rows,mask_rows,status_rows,recon_rows,controller_rows,sensor_rows,sensor_masks,budget_rows,high_masks,memory_rows,state_rows,boot_rows,runway_rows,premaint_rows,support_rows,allocation_rows,grant_rows,cap_rows))
ALLOCATION=('R','P','S','G4','F4','G4C1','G4C2','G4C4','G4C8','F4C2','F4C4','H4C4','H4C8')
STOCKS=(16,24)
POLICIES088=tuple(f'A8Recur:{u}:{s}' for u in STOCKS for s in ALLOCATION)+('A8Recur:0:R','c4_pace_hi1_strict:16:G4','c4_pace_hi1_strict:16:G4C1')
RUNFIELDS=('reserve_before','reserve_after','eligible','funded','private')
ALFIELDS=('before','recipients','supported','feedback','feedback_productive','trigger','target','grant','after')
CAPFIELDS=('feedback_ok','active_cap','eligible_excess','withheld_by_cap')
def split_policy(label):
    route,units,mark=label.split(':')
    root=mark.split('C')[0];cap=int(mark.split('C')[1]) if 'C' in mark else 0
    return route,root[0],int(units),int(root[1:]) if len(root)>1 else 0,cap
REGIMES088=('early','late','persistent','pulse','random','relapse')
WINDOWS={'early':(16,48),'late':(32,48),'persistent':(48,48),'pulse':(16,24)}
def window082(regime,seed):
    return (int(np.random.default_rng(seed+850000).integers(8,41)),48) if regime=="random" else WINDOWS[regime]
def schedule083(regime,seed):
    if regime=="relapse":return [(16,0.)]*16+[(16,.4)]*16+[(16,0.)]*16
    a,b=window082(regime,seed)
    return [(16,0. if a<=t<b else .4) for t in range(ROUNDS)]
KEEP=(0,2,4,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28)
NAMES=('results','extras','justice','harm','coordination','assignments','gate_ledger','gate_mask','executed_status','recon','controller','sensor','sensor_status','budgets','high_status','memory','state','boot','runway','premaintenance','support','allocation','grants','cap_ledger')
FIELDS_KEPT=(FIELDS,XFIELDS,JFIELDS,HFIELDS,CFIELDS,tuple(range(PAIRS)),GFIELDS,tuple(range(PAIRS)),tuple(range(PAIRS)),RFIELDS,AFIELDS,SFIELDS,tuple(range(PAIRS)),BFIELDS,tuple(range(PAIRS)),MFIELDS,QFIELDS,TFIELDS,RUNFIELDS,tuple(range(N)),tuple(range(N)),ALFIELDS,tuple(range(N)),CAPFIELDS)
def run(seed,regime,paid,policy,env=None,senv=None):
    policy,stock_mode,runway,reserve_floor,grant_cap=split_policy(policy)
    policy,memory,tri,rate,strict=decode(policy)
    return trajectory(seed,schedule083(regime,seed),'truth','aid_only','s0_a0',1,6,env,30,paid,'aware',CONFIG081[policy][-1] if policy in LEGACY else "probe0",policy,senv,memory,tri,rate,strict,runway,stock_mode,reserve_floor,grant_cap)
def batch(args):
    regime,paid=args
    envs=[tuple(a.tolist() for a in environment(s)) for s in SEEDS]
    senvs=[tuple(a.tolist() for a in sensor_environment(s)) for s in SEEDS]
    arrays=[np.empty((len(POLICIES088),len(SEEDS),ROUNDS,len(f)),dtype=np.int8 if name in ('gate_mask','executed_status','assignments','sensor_status','high_status','support') else np.int32) for name,f in zip(NAMES,FIELDS_KEPT)]
    for j,policy in enumerate(POLICIES088):
        for k,seed in enumerate(SEEDS):
            result=run(seed,regime,paid,policy,envs[k],senvs[k])
            for a,idx in zip(arrays,KEEP):a[j,k]=result[idx]
    md=dict(regime=regime,paid=paid,policies=POLICIES088,seed_ids=SEEDS,windows=[(32,48) if regime=="relapse" else window082(regime,s) for s in SEEDS],fields=dict(zip(NAMES,FIELDS_KEPT)),N=N,rounds=ROUNDS)
    path=ROOT/f'raw_{regime}_{paid}.npz'
    small=[]
    for a in arrays:
        if a.min()>=-32768 and a.max()<=32767:small.append(a.astype(np.int16) if a.dtype.itemsize>2 else a)
        else:small.append(a)
    np.savez_compressed(path,metadata=json.dumps(md),**dict(zip(NAMES,small)))
    return f'{regime} paid={paid}: {len(POLICIES088)*len(SEEDS)} trajectories, {path.stat().st_size} bytes'
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=8) as p:
        for line in p.map(batch,product(REGIMES088,(0,1))):print(line,flush=True)
