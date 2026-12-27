from model_r002 import *
import pandas as pd, gzip,csv
from collections import defaultdict
V=['survival_pct','adult_both_pct','end_population','end_mature','end_children','births','matured','immature_deaths','eligible_births','eligible_matured','cohort_mature_pct','request','delivered','fulfilled_pct','F_given','M_given','F_lost_cap','M_lost_cap','F_adult_starve1000','M_adult_starve1000','F_founder_surv50','M_founder_surv50','orphan_ticks','child_ticks','care_recipient_ticks','care_units_per_matured','avg_population_last100','extinction_tick','adult_ever_absent_tick']
def ratio(a,b):return float(a/b) if b else np.nan
def compute(r):
    z=np.load(f'raw_r{r:.2f}.npz');series=z['series'];assert list(z['metrics'])==MET and list(z['designs'])==[d[0] for d in D]
    index={d[0]:d for d in D}
    cohorts=defaultdict(lambda:[0,0])
    with gzip.open(f'lives_r{r:.2f}.csv.gz','rt') as f:
        for v in csv.DictReader(f):
            d=v['design'];seed=int(v['seed']);b=int(v['birth']);m=int(v['mature_tick'])
            if 0<b<=T-index[d][2]:
                co=cohorts[d,seed];co[0]+=1;co[1]+=m>=0
    out=[]
    for j,d in enumerate(D):
        for k,seed in enumerate(SEEDS):
            a=series[j,k];get=lambda name,t=-1:int(a[t,MET.index(name)])
            p=get('population');ad=get('mature');birth=get('births');mat=get('matured_births');req=get('care_requests');deliv=get('care_delivered')
            eligible,em=cohorts[d[0],int(seed)]
            ext=np.flatnonzero(a[:,0]==0);absent=np.flatnonzero((a[:,MET.index('adult_f')]==0)|(a[:,MET.index('adult_m')]==0))
            vals=[100*(p>0),100*(get('adult_f')>0 and get('adult_m')>0),p,ad,get('dependent'),birth,mat,get('immature_deaths'),eligible,em,100*ratio(em,eligible),req,deliv,100*ratio(deliv,req),get('f_given'),get('m_given'),get('f_lost_cap'),get('m_lost_cap'),1000*ratio(get('f_adult_starved'),get('f_adult_actions')),1000*ratio(get('m_adult_starved'),get('m_adult_actions')),100*get('f_founders',50)/30,100*get('m_founders',50)/30,get('orphan_ticks'),get('child_ticks'),get('care_recipient_ticks'),ratio(deliv,mat),a[-100:,0].mean(),int(ext[0]) if len(ext) else T+1,int(absent[0]) if len(absent) else T+1]
            out.append([r,d[0],int(seed),'discovery' if k<32 else 'holdout',*vals])
    return out
def main():
    s=pd.DataFrame(sum([compute(r) for r in ENVS],[]),columns=['regrowth','design','seed','split',*V]);s.to_csv('seed_metrics.csv',index=False)
    a=s.groupby(['regrowth','design','split'],sort=False)[V].mean().reset_index();b=s.groupby(['regrowth','design'],sort=False)[V].mean().reset_index();b['split']='all';pd.concat([a,b],ignore_index=True).to_csv('summary.csv',index=False)
    pairs=[]
    for p in ('H','A'):
        pairs.extend([(p+'_mature12',p+'_base'),(p+'_growth12',p+'_mature12'),(p+'_mat_B12',p+'_growth12'),(p+'_care_B12',p+'_mat_B12'),(p+'_care_B12high',p+'_care_B12'),(p+'_mat_B12',p+'_mat_F12'),(p+'_mat_B12',p+'_mat_M12'),(p+'_care_B6',p+'_care_B12'),(p+'_care_B24',p+'_care_B12')])
    pairs += [('H_care_B6','H_growth6'),('H_care_B24','H_growth24'),('H_mat_M12','H_mat_F12'),('A_mat_M12','A_mat_F12'),('H_growth6','H_growth12'),('H_growth24','H_growth12'),('H_care_B12','H_care_F12'),('H_care_B12','H_care_M12')]
    pairs += [(d[0],d[0].replace('A_','H_')) for d in D if d[0].startswith('A_')]
    rng=np.random.default_rng(82002);rows=[]
    for r in ENVS:
        for lhs,rhs in pairs:
            for split in ('discovery','holdout'):
                x=s[(s.regrowth==r)&(s.design==lhs)&(s.split==split)].set_index('seed');y=s[(s.regrowth==r)&(s.design==rhs)&(s.split==split)].set_index('seed')
                for v in V:
                    diff=(x[v]-y[v]).dropna().to_numpy()
                    if len(diff)==0:continue
                    sample=diff[rng.integers(0,len(diff),size=(2000,len(diff)))].mean(1)
                    rows.append([r,lhs,rhs,split,v,len(diff),diff.mean(),*np.quantile(sample,[.025,.975])])
    pd.DataFrame(rows,columns=['regrowth','lhs','rhs','split','metric','n_valid_pairs','difference','low95','high95']).to_csv('paired.csv',index=False)
    print('metrics and paired intervals complete')
if __name__=='__main__':main()
