import csv, numpy as np
from model100 import *
ALL={}
def write(file,head):
    f=open(file,'w',newline='');w=csv.writer(f);w.writerow(head);return f,w
def main():
    fields=['duration','resource','name','mode','recognition','fee','M','A','Q','S','F','B0','L','hold','reserve','Z','accuracy','threshold','info_unit_cost','H','G','P']
    f,o=write('seeds100.csv',fields+['seed','split']+MET)
    g,s=write('summary100.csv',fields+['split','n']+MET)
    for dur,b in ENVS:
        with np.load(f'raw_d{dur}_{b}.npz') as z:m=z['metrics']
        for j,c in enumerate(CELLS):
            key=(dur,b,*c);ALL[(dur,b,c[0],c[-3],c[-1])]=m[j]
            for k,seed in enumerate(SEEDS):o.writerow([*key,seed,'discovery' if k<32 else 'holdout',*m[j,k]])
            for split,sl in [('discovery',slice(0,32)),('holdout',slice(32,48)),('all',slice(None))]:
                v=m[j,sl];s.writerow([*key,split,len(v),*v.mean(axis=0)])
    f.close();g.close()
    f,o=write('paired100.csv',['duration','resource','H','P','lhs','rhs','split','metric','delta','low95','high95','n'])
    rng=np.random.default_rng(100001);n=0
    for dur,b in ENVS:
        for H,G in ((.3,.9),(.6,.9),(.3,.35)):
            names=[x[0] for x in D]
            pairs=[(x,'fixed') for x in names if x!='fixed']+[(x,'overlap') for x in names if x!='overlap']
            for l in (2,4):
                pairs += [(f'forecast_l{l}_q{q}',f'raw_l{l}_w1') for q in (0,50,75,100)]
                pairs += [(f'forecast_l{l}_q{q}',f'history_l{l}') for q in (0,50,75,100)]
                pairs += [(f'forecast_l{l}_q{q}',f'forecast_l{l}_q0') for q in (50,75,100)]
                pairs += [(f'forecast_l{l}_q75_tau{q}',f'forecast_l{l}_q75') for q in (30,70)]
                pairs += [(f'forecast_l{l}_q75_cost',f'forecast_l{l}_q75'),(f'forecast_l{l}_q75_call',f'raw_l{l}_call'),(f'forecast_l{l}_q75_call',f'forecast_l{l}_q75'),(f'history_l{l}',f'raw_l{l}_w1'),(f'raw_l{l}_w3',f'raw_l{l}_w1')]
            for x,y in pairs:
                delta=ALL[dur,b,x,H,G]-ALL[dur,b,y,H,G]
                for split,sl in [('discovery',slice(0,32)),('holdout',slice(32,48))]:
                    v=delta[sl];ix=rng.integers(0,len(v),(2000,len(v)));means=v[ix].mean(axis=1);lo,hi=np.percentile(means,[2.5,97.5],axis=0)
                    for i,metric in enumerate(MET):o.writerow([dur,b,H,G,x,y,split,metric,v[:,i].mean(),lo[i],hi[i],len(v)]);n+=1
    f.close();print('paired intervals',n,'seed-worlds',sum(map(len,ALL.values())))
if __name__=='__main__':main()
