from model_r004 import *
import pandas as pd,csv,gzip
from collections import defaultdict
V=['survival_pct','adult_both_pct','end_population','end_adults','births','cohort_mature_pct','eligible_matured','requested','delivered','fulfilled_pct','orphan_fulfilled_pct','material_unmet','labour_unmet','unmet_labour_pct','work_time','standby_time','nominal_harvest_lost','role_ticks','role_active_pct','role_units_pct','nonparent_units_pct','lowcap_work_pct','highcap_work_pct','lowcap_adult_actions_pct','highcap_adult_actions_pct','lowcap_work_vs_action','F_work_pct','role_starve1000','nonrole_starve1000','unique_workers','total_harvest','reserve_draws','parent_given','cohort_births','matured']
def ratio(a,b):return a/b if b else np.nan
def compute(r):
    z=np.load(f'raw_r{r:.2f}.npz');series=z['series'];assert list(z['metrics'])==MET and list(z['designs'])==[d[0] for d in D]
    cohorts=defaultdict(lambda:[0,0,0,0,0])
    with gzip.open(f'lives_r{r:.2f}.csv.gz','rt') as f:
        for v in csv.DictReader(f):
            d=v['design'];seed=int(v['seed']);b=int(v['birth']);m=int(v['mature_tick']);cap=int(v['cap']);ac=int(v['adult_actions']);co=cohorts[d,seed]
            if 0<b<=T-24:co[0]+=1;co[1]+=m>=0
            co[2]+=ac;co[3]+=ac*(cap<=3);co[4]+=ac*(cap>=5)
    out=[]
    for j,d in enumerate(D):
        for k,seed in enumerate(SEEDS):
            a=series[j,k];get=lambda n,t=-1:int(a[t,MET.index(n)])
            pop=get('population');req=get('care_requests');de=get('care_delivered');od=get('orphan_demand');eligible,em,actions,low,high=cohorts[d[0],int(seed)]
            low_share=100*ratio(low,actions)
            low_work=100*ratio(get('lowcap_work_units'),de) if not d[3] else np.nan
            # Legacy arms lack explicit independent work/shortage metrics: undefined, not zero.
            work=[get('material_unmet'),get('labour_unmet'),100*ratio(get('labour_unmet'),get('care_unmet')),get('time_service'),get('time_standby'),get('f_lost_cap')+get('m_lost_cap'),get('role_ticks'),100*ratio(get('role_active_ticks'),get('role_ticks')),100*ratio(get('role_units'),de),100*ratio(get('nonparent_units'),de),low_work,100*ratio(get('highcap_work_units'),de),low_share,100*ratio(high,actions),ratio(low_work,low_share),100*ratio(get('F_work_units'),de),1000*ratio(get('role_mature_starved'),get('role_mature_actions')),1000*ratio(get('nonrole_mature_starved'),get('nonrole_mature_actions')),get('unique_workers')]
            if d[3]:
                work=[np.nan]*19;work[5]=get('f_lost_cap')+get('m_lost_cap');work[12]=low_share;work[13]=100*ratio(high,actions)
            vals=[100*(pop>0),100*(get('adult_f')>0 and get('adult_m')>0),pop,get('mature'),get('births'),100*ratio(em,eligible),em,req,de,100*ratio(de,req),100*ratio(get('orphan_fulfilled'),od),*work,get('eaten'),get('reserve_draws'),get('parent_given'),eligible,get('matured_births')]
            assert len(vals)==len(V);out.append([r,d[0],int(seed),'discovery' if k<32 else 'holdout',*vals])
    return out
def main():
    s=pd.DataFrame(sum([compute(r) for r in ENVS],[]),columns=['regrowth','design','seed','split',*V]);s.to_csv('seed_metrics.csv',index=False)
    a=s.groupby(['regrowth','design','split'],sort=False)[V].mean().reset_index();b=s.groupby(['regrowth','design'],sort=False)[V].mean().reset_index();b['split']='all';pd.concat([a,b],ignore_index=True).to_csv('summary.csv',index=False)
    pairs=[]
    for p in ('H','A'):
        for lhs,rhs in [('parent0','legacy0'),('parent16','legacy16'),('general25','parent16'),('sham25','general25'),('skill25','sham25'),('skill10','skill25'),('skill50','skill25'),('skill100','skill25'),('skill25random','skill25'),('skill25local','skill25'),('skill25_Q0','skill25'),('skill25free','skill25'),('skill25_Q0','parent0'),('skill25','general25'),('skill25','legacy16'),('skill25free','general25'),('parent16','parent0')]:
            pairs.append((p+'_'+lhs,p+'_'+rhs))
    rng=np.random.default_rng(82004);rows=[]
    for r in ENVS:
        for lhs,rhs in pairs:
            for split in ('discovery','holdout'):
                x=s[(s.regrowth==r)&(s.design==lhs)&(s.split==split)].set_index('seed');y=s[(s.regrowth==r)&(s.design==rhs)&(s.split==split)].set_index('seed')
                for v in V:
                    diff=(x[v]-y[v]).dropna().to_numpy()
                    if not len(diff):continue
                    sample=diff[rng.integers(0,len(diff),(2000,len(diff)))].mean(1)
                    rows.append([r,lhs,rhs,split,v,len(diff),diff.mean(),*np.quantile(sample,[.025,.975])])
    pd.DataFrame(rows,columns=['regrowth','lhs','rhs','split','metric','n_valid_pairs','difference','low95','high95']).to_csv('paired.csv',index=False)
    print('metrics and paired intervals complete')
if __name__=='__main__':main()
