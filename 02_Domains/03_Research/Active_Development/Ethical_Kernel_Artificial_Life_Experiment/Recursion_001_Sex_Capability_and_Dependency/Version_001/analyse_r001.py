from model_r001 import *
from collections import defaultdict
V=['world_survived','both_sexes_end','end_population','end_f','end_m','avg_population_last100','births','starved','aged','f_harvest_per_action','m_harvest_per_action','m_minus_f_harvest','f_starve_per1000','m_starve_per1000','f_minus_m_starve','f_initial_cap','m_initial_cap','f_founder_survival50','m_founder_survival50','f_contribution_per_birth','m_contribution_per_birth','proposals','mate_blocked','consent_blocked','space_blocked','births_per1000_actions','first_extinction_tick','first_one_sex_tick']
CORE=[x for x in V if 'tick' not in x or x=='first_extinction_tick']
def ratio(a,b):return np.divide(a,b,out=np.full_like(np.asarray(a,float),np.nan),where=b>0)
def metrics(x):
    get=lambda n,t=-1:x[...,t,MET.index(n)]
    final=get('population');f=get('female');m=get('male');births=get('births')
    fh=ratio(get('f_eaten'),get('f_positive_actions'));mh=ratio(get('m_eaten'),get('m_positive_actions'))
    fs=1000*ratio(get('f_starved'),get('f_actions'));ms=1000*ratio(get('m_starved'),get('m_actions'))
    def event(mask):
        any=mask.any(-1);return np.where(any,np.argmax(mask,axis=-1),T+1)
    return np.stack([100*(final>0),100*((f>0)&(m>0)),final,f,m,x[...,-100:,MET.index('population')].mean(-1),births,get('starved'),get('aged'),fh,mh,mh-fh,fs,ms,fs-ms,get('f_capsum',0)/30,get('m_capsum',0)/30,100*get('f_founders',50)/30,100*get('m_founders',50)/30,ratio(get('f_contrib'),births),ratio(get('m_contrib'),births),get('proposals'),get('blocked_mate'),get('blocked_consent'),get('blocked_space'),1000*ratio(births,get('f_actions')+get('m_actions')),event(x[...,MET.index('population')]==0),event((x[...,MET.index('female')]==0)|(x[...,MET.index('male')]==0))],-1)
def mean(x):return np.nanmean(x,axis=0)
def main():
    rng=np.random.default_rng(82001);splits=[('discovery',slice(0,32)),('holdout',slice(32,48)),('all',slice(None))]
    with open('seed_metrics.csv','w',newline='') as f,open('summary.csv','w',newline='') as g,open('paired.csv','w',newline='') as h:
        fw=csv.writer(f);gw=csv.writer(g);hw=csv.writer(h);fw.writerow(['regrowth','design','seed','split',*V]);gw.writerow(['regrowth','design','split','n',*V]);hw.writerow(['regrowth','lhs','rhs','split','metric','n_valid_pairs','difference','low95','high95'])
        for r in ENVS:
            with np.load(f'raw_r{r:.2f}.npz') as z:
                x=z['series'];assert np.array_equal(z['seeds'],SEEDS)
                v=metrics(x)
            names=[d[0] for d in DESIGNS]
            for j,d in enumerate(names):
                for i,seed in enumerate(SEEDS):fw.writerow([r,d,int(seed),'discovery' if i<32 else 'holdout',*v[j,i]])
                for split,sl in splits:gw.writerow([r,d,split,len(v[j,sl]),*mean(v[j,sl])])
            pairs=[(d,'solo_fixed') for d in names if d!='solo_fixed']
            pairs+=[(x,'solo_var') for x in ('solo_d05','solo_d1')]+[(x,'pair_r68') for x in ('pair_r1','pair_r3','pair_r6','pair_r12','pair_var_r68','pair_skew_r68')]+[(f'pair_d{d}_r{r}',f'pair_var_r{r}') for r in (12,68) for d in ('05','1')]+[('pair_var_r12','pair_r12'),('pair_d1_skew_r68','pair_d1_r68')]
            for a,b in pairs:
                delta=v[names.index(a)]-v[names.index(b)]
                for split,sl in splits[:2]:
                    for i,key in enumerate(V):
                        k=delta[sl,i];k=k[np.isfinite(k)]
                        if not len(k):continue
                        samples=k[rng.integers(0,len(k),(2000,len(k)))].mean(1);lo,hi=np.quantile(samples,[.025,.975]);hw.writerow([r,a,b,split,key,len(k),k.mean(),lo,hi])
    print('summary and paired intervals complete')
if __name__=='__main__':main()
