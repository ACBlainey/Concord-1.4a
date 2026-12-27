from model_r003 import *
import pandas as pd,csv,gzip
from collections import defaultdict
V=['survival_pct','adult_both_pct','end_population','end_mature','births','matured','immature_deaths','eligible_births','eligible_matured','cohort_mature_pct','proposals','deferrals','feasible_defer_pct','requested','delivered','fulfilled_pct','orphan_ticks','orphan_demand','orphan_fulfilled_pct','no_parent_ticks','no_parent_demand','no_parent_fulfilled_pct','parent_given','fallback_given','reserve_stock','reserve_deposits','reserve_draws','reserve_release_child','reserve_refund_parent','reserve_loss','total_lost_cap','F_adult_starve1000','M_adult_starve1000','end_children','avg_population_last100','first_extinction_tick','care_units_per_matured']
def ratio(a,b):return a/b if b else np.nan
def compute(r):
    z=np.load(f'raw_r{r:.2f}.npz');series=z['series'];assert list(z['metrics'])==MET and list(z['designs'])==[d[0] for d in D]
    cohorts=defaultdict(lambda:[0,0])
    with gzip.open(f'lives_r{r:.2f}.csv.gz','rt') as f:
        for v in csv.DictReader(f):
            d=v['design'];s=int(v['seed']);b=int(v['birth']);m=int(v['mature_tick'])
            if 0<b<=T-24:
                co=cohorts[d,s];co[0]+=1;co[1]+=m>=0
    out=[]
    for j,d in enumerate(D):
        for i,seed in enumerate(SEEDS):
            a=series[j,i];get=lambda n,t=-1:int(a[t,MET.index(n)])
            pop=get('population');req=get('care_requests');de=get('care_delivered');b=get('births');defer=get('plan_deferrals');od=get('orphan_demand');nd=get('no_parent_demand');mat=get('matured_births');eligible,em=cohorts[d[0],int(seed)];ext=np.flatnonzero(a[:,0]==0)
            vals=[100*(pop>0),100*(get('adult_f')>0 and get('adult_m')>0),pop,get('mature'),b,mat,get('immature_deaths'),eligible,em,100*ratio(em,eligible),get('proposals'),defer,100*ratio(defer,b+defer),req,de,100*ratio(de,req),get('orphan_ticks'),od,100*ratio(get('orphan_fulfilled'),od),get('no_parent_ticks'),nd,100*ratio(get('no_parent_fulfilled'),nd),get('parent_given'),get('fallback_given'),get('reserve_stock'),get('reserve_deposits'),get('reserve_draws'),get('reserve_release_child'),get('reserve_refund_parent'),get('reserve_loss'),get('f_lost_cap')+get('m_lost_cap'),1000*ratio(get('f_adult_starved'),get('f_adult_actions')),1000*ratio(get('m_adult_starved'),get('m_adult_actions')),get('dependent'),a[-100:,0].mean(),int(ext[0]) if len(ext) else T+1,ratio(de,mat)]
            out.append([r,d[0],int(seed),'discovery' if i<32 else 'holdout',*vals])
    return out
def main():
    s=pd.DataFrame(sum([compute(r) for r in ENVS],[]),columns=['regrowth','design','seed','split',*V]);s.to_csv('seed_metrics.csv',index=False)
    a=s.groupby(['regrowth','design','split'],sort=False)[V].mean().reset_index();b=s.groupby(['regrowth','design'],sort=False)[V].mean().reset_index();b['split']='all';pd.concat([a,b],ignore_index=True).to_csv('summary.csv',index=False)
    pairs=[]
    for p in ('H','A'):
        for lhs,rhs in [('buffer22','base'),('reserve8','base'),('reserve16','base'),('reserve16','reserve8'),('buffer22_reserve8','reserve8'),('buffer22_reserve8','buffer22'),('fallback6','base'),('fallback68','base'),('fallback68','fallback6'),('reserve8_fallback6','reserve8'),('reserve8_fallback6','fallback6'),('outage20','base'),('outage20_fallback6','outage20'),('localparents6','base'),('localparents6_fallback6','localparents6')]:
            pairs.append((p+'_'+lhs,p+'_'+rhs))
    rng=np.random.default_rng(82003);rows=[]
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
