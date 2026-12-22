"""V078: preference information, viability forecasts, and continued sampling."""
from pathlib import Path
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import json
import numpy as np
from model073_reference import N,ROUNDS,PAIRS,FIELDS,IFIELDS,XFIELDS,YFIELDS,environment as parent_environment,take_amount
ROOT=Path(__file__).resolve().parent
DIST=(2,8,16); DRIFT=(0.,.4); MODES=('truth','need20','fixed20','shift20')
POLICIES=('none','aid_only','peer','aid_peer','aid_institution_low','aid_light_peer','aid_adapt_peer','aid_adapt_institution','reserve_aid','reserve_aid_peer','reserve_aid_adapt_peer','reserve_aid_adapt_institution')
SEEDS=tuple(range(4901,4949)); T=16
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
    n=len(history);success=sum(history);den=n+4
    numerator=48*(success+2)
    low=numerator-(2*d+3*paid)*den
    guarded=low-price*den
    mask=[];reasons=[]
    for k in range(PAIRS):
        margin=guarded if hazard_class[k]<.5 and providers[k] not in unsafe else low
        if not report_high[k]:allow=False;reason=0
        elif n<8:allow=True;reason=1
        elif margin>0:allow=True;reason=2
        elif gate=='none':allow=True;reason=3
        elif gate.startswith('probe') and probe_u[k]<int(gate[5:])/100:allow=True;reason=4
        else:allow=False;reason=5
        mask.append(allow);reasons.append(reason)
    return mask,reasons,n,success,round(100*low/den),round(100*guarded/den),int(n<8 or low>0),int(n<8 or guarded>0)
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
def trajectory(seed,regime,mode,policy,arm="risk_off",safety_price=1,duration=6,env=None,breadth=1,paid=0,visibility="aware",gate="none"):
    ini,rank,pairs,highs,du,au,su,gr,ar,tolerances,hu,iu,pu=environment(seed) if env is None else env
    enabled=arm!='risk_off'
    if enabled:assert mode=='truth' and policy=='aid_only'
    unsafe,override,ban=arm_params(arm,gr,ar);recover=[0]*N
    loss=[[0]*len(LFIELDS) for _ in range(N)]
    harm_rows=[];coord_rows=[];assign_rows=[];gate_rows=[];mask_rows=[];status_rows=[];history=[];last_seen=-1
    assert breadth==1 or arm in FRESH_ARMS
    admin,base_security,base_q,cost,case,facility=PARAMS[policy]
    env_schedule=schedule(regime) if isinstance(regime,str) else regime
    wealth=[int(w)-4 for w in ini]; fund=4*N; estate=0; block=[0]*N; release=[0]*N; escrow=[0]*N
    marked=set(map(int,rank[:12]))
    tot=[[0]*len(IFIELDS) for _ in range(N)]; y=[[0]*len(YFIELDS) for _ in range(N)]; k_ind=[[0]*len(KFIELDS) for _ in range(N)]
    rows=[]; extras=[]; justice=[]; decisions=[]; prev=sum(wealth)+fund; prev_alive=N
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
        mask,reason,nh,sh,lm,hm,ol,oh=filter_offers(highs[t],hu[t],providers,unsafe,safety_price,d,paid,history,pu[t],gate)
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
        for i,w in enumerate(wealth):
            if active[i]:
                escrow[i]-=1+facility;z[10]+=1;z[11]+=facility;k_ind[i][0]+=1;k_ind[i][1]+=facility;k_ind[i][2]+=1;r[6]+=1
            elif w>0:
                if recovering[i]:h[25]+=1;loss[i][19]+=1
                wealth[i]-=1;tot[i][16]+=1;r[6]+=1
                if wealth[i]==0:r[30]+=1;tot[i][13]+=1
        r[0]=sum(w>0 for w in wealth);r[1]=sum(wealth);r[2]=fund;r[3]=estate;z[12]=sum(escrow)
        assert r[1]+fund+estate+z[12]==prev+r[4]-r[5]-r[6]-r[7]-z[0]-z[2]-z[3]-z[11]-h[21]-cm[13]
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
        if gm[14]:last_seen=t;history.extend(int(v==2) for v in status if v);history=history[-40:]
        gate_rows.append(gm);status_rows.append(status)
        prev=r[1]+fund+estate+z[12];prev_alive=r[0];rows.append(r);extras.append(x);justice.append(z);harm_rows.append(h)
    for i in range(N):tot[i][0]=wealth[i]
    return tuple(np.array(v,dtype=np.int32) for v in (rows,tot,extras,y,justice,k_ind,decisions,harm_rows,loss,coord_rows,assign_rows,gate_rows,mask_rows,status_rows))
def contexts():
    return [(arm,30,paid,vis,gate) for arm,vis,gate,paid in product(RESEARCH_ARMS,VISIBILITY,GATES,(0,1))]+[(arm,1,0,'aware','none') for arm in RESEARCH_ARMS]
def batch(regime):
    ctx=contexts();envs=[tuple(a.tolist() for a in environment(s)) for s in SEEDS]
    fields=(FIELDS,IFIELDS,XFIELDS,YFIELDS,JFIELDS,KFIELDS,DFIELDS,HFIELDS,LFIELDS,CFIELDS,tuple(range(PAIRS)),GFIELDS,tuple(range(PAIRS)),tuple(range(PAIRS)))
    sizes=(ROUNDS,N,ROUNDS,N,ROUNDS,N,ROUNDS,ROUNDS,N,ROUNDS,ROUNDS,ROUNDS,ROUNDS,ROUNDS)
    arrays=[np.empty((len(ctx),len(SEEDS),n,len(f)),dtype=np.int16 if idx==10 else np.int8 if idx in (12,13) else np.int32) for idx,(n,f) in enumerate(zip(sizes,fields))]
    for j,c in enumerate(ctx):
        arm,b,paid,vis,gate=c
        for k,s in enumerate(SEEDS):
            for a,v in zip(arrays,trajectory(s,regime,'truth','aid_only',arm,1,6,envs[k],b,paid,vis,gate)):a[j,k]=v
    md=dict(regime=regime,schedule=schedule(regime),contexts=ctx,seed_ids=SEEDS,fields=FIELDS,individual_fields=IFIELDS,extra_fields=XFIELDS,individual_extra_fields=YFIELDS,justice_fields=JFIELDS,individual_justice_fields=KFIELDS,decision_fields=DFIELDS,harm_fields=HFIELDS,individual_harm_fields=LFIELDS,coord_fields=CFIELDS,gate_fields=GFIELDS,assignment='final buyer identity by original provider slot',mask='positive report permitted by screen',status='0 no trip;1 stale;2 productive',max_population=N,rounds=ROUNDS)
    path=ROOT/f'results_{regime}.npz'
    names=('results','individuals','extras','individual_extras','justice','individual_justice','decisions','harm','individual_harm','coordination','assignments','gate_ledger','gate_mask','executed_status')
    env_names=('initial','rank','pairs','high','drift_u','audit_u','security_u','guard_rank','override_rank','tolerance','highrisk_u','harm_u','probe_u')
    np.savez_compressed(path,metadata=json.dumps(md),**dict(zip(names,arrays)),**{name:np.stack([e[i] for e in envs]) for i,name in enumerate(env_names)})
    return f'{regime}: {len(ctx)*len(SEEDS)} trajectories, {len(ctx)*len(SEEDS)*ROUNDS} rounds, {path.stat().st_size} bytes'
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=3) as p:
        for r in p.map(batch,RESEARCH_REGIMES):print(r,flush=True)
