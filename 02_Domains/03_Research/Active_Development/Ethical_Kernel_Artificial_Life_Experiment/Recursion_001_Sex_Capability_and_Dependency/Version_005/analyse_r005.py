from model_r005 import *
import pandas as pd,csv,gzip
from collections import defaultdict
V=['survival_pct','adult_both_pct','end_population','end_adults','births','eligible_matured','cohort_mature_pct','requested','delivered','fulfilled_pct','orphan_fulfilled_pct','labour_unmet','material_unmet','service_time','standby_time','poll_time','poll_pct','admin_time','total_overhead_time','nominal_harvest_lost','potential_ticks','activated_ticks','activated_pct','role_active_pct','role_work_pct','nonparent_work_pct','forecast_error_pct','forecast_mean_abs_error','escalations','comp_claims','comp_paid','comp_unpaid','comp_fulfilled_pct','mean_paid_per_nonparent_work','lowcap_paid_pct','lowcap_paid_by_pct','F_paid_pct','lowcap_work_pct','role_starve1000','nonrole_starve1000','F_adult_starve1000','M_adult_starve1000','harvest','avg_population_last100']
def ratio(a,b):return a/b if b else np.nan
def compute(r):
    z=np.load(f'raw_r{r:.2f}.npz');series=z['series'];assert list(z['metrics'])==MET and list(z['designs'])==[d[0] for d in D]
    cohorts=defaultdict(lambda:[0,0])
    with gzip.open(f'lives_r{r:.2f}.csv.gz','rt') as f:
        for v in csv.DictReader(f):
            b=int(v['birth']);m=int(v['mature_tick'])
            if 0<b<=T-24:
                c=cohorts[v['design'],int(v['seed'])];c[0]+=1;c[1]+=m>=0
    out=[]
    for j,d in enumerate(D):
        for i,seed in enumerate(SEEDS):
            a=series[j,i];get=lambda n,t=-1:int(a[t,MET.index(n)])
            pop=get('population');req=get('care_requests');deliv=get('care_delivered');od=get('orphan_demand');eligible,em=cohorts[d[0],int(seed)];pn=get('potential_ticks');act=get('role_ticks');paid=get('comp_paid');claims=get('comp_claims');nonparent=get('nonparent_units')
            vals=[100*(pop>0),100*(get('adult_f')>0 and get('adult_m')>0),pop,get('mature'),get('births'),em,100*ratio(em,eligible),req,deliv,100*ratio(deliv,req),100*ratio(get('orphan_fulfilled'),od),get('labour_unmet'),get('material_unmet'),get('time_service'),get('time_standby'),get('poll_time'),100*ratio(get('poll_reports'),get('poll_candidates')),get('comp_admin_time'),get('time_standby')+get('poll_time')+get('comp_admin_time'),get('f_lost_cap')+get('m_lost_cap'),pn,act,100*ratio(act,pn),100*ratio(get('role_active_ticks'),act),100*ratio(get('role_units'),deliv),100*ratio(nonparent,deliv),100*ratio(get('forecast_abs_error'),req) if d[4]>=0 else np.nan,ratio(get('forecast_abs_error'),get('forecast_ticks')),get('escalations'),claims,paid,get('comp_unpaid'),100*ratio(paid,claims),ratio(paid,nonparent),100*ratio(get('lowcap_comp_received'),paid),100*ratio(get('lowcap_comp_given'),paid),100*ratio(get('F_comp_received'),paid),100*ratio(get('lowcap_work_units'),deliv),1000*ratio(get('role_mature_starved'),get('role_mature_actions')),1000*ratio(get('nonrole_mature_starved'),get('nonrole_mature_actions')),1000*ratio(get('f_adult_starved'),get('f_adult_actions')),1000*ratio(get('m_adult_starved'),get('m_adult_actions')),get('eaten'),a[-100:,0].mean()]
            assert len(vals)==len(V);out.append([r,d[0],int(seed),'discovery' if i<32 else 'holdout',*vals])
    return out
def main():
    s=pd.DataFrame(sum([compute(r) for r in ENVS],[]),columns=['regrowth','design','seed','split',*V]);s.to_csv('seed_metrics.csv',index=False)
    a=s.groupby(['regrowth','design','split'],sort=False)[V].mean().reset_index();b=s.groupby(['regrowth','design'],sort=False)[V].mean().reset_index();b['split']='all';pd.concat([a,b],ignore_index=True).to_csv('summary.csv',index=False)
    pairs=[]
    for p in ('H','A'):
        for lhs,rhs in [('adapt0','fixed25'),('adapt1','fixed25'),('adapt2','fixed25'),('adapt0','adapt1'),('adapt2','adapt1'),('adapt_poll10','adapt1'),('adapt_poll100','adapt1'),('adapt_poll100','adapt_poll10'),('adapt_escalate','adapt1'),('fixed_direct2','fixed25'),('fixed_pool2','fixed25'),('fixed_pool2','fixed_direct2'),('adapt_pool2','adapt1'),('adapt_pool2','fixed_pool2'),('adapt_pool4','adapt_pool2'),('adapt_pool1','adapt_pool2'),('adapt1','fixed10'),('adapt1','fixed25free')]:pairs.append((p+'_'+lhs,p+'_'+rhs))
    rng=np.random.default_rng(82005);rows=[]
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
