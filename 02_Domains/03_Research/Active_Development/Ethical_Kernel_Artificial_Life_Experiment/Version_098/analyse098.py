import csv, numpy as np
from model098 import *
ALL={}
def write(file,head):
    f=open(file,'w',newline='');w=csv.writer(f);w.writerow(head);return f,w
def main():
    fields=['duration','resource','name','mode','recognition','fee','M','A','Q','S','F','H','G']
    f,o=write('seeds098.csv',fields+['seed','split']+MET)
    g,s=write('summary098.csv',fields+['split','n']+MET)
    for dur,b in ENVS:
        with np.load(f'raw_d{dur}_{b}.npz') as z:m=z['metrics']
        for j,c in enumerate(CELLS):
            key=(dur,b,*c);ALL[(dur,b,c[0],c[-2],c[-1])]=m[j]
            for k,seed in enumerate(SEEDS):o.writerow([*key,seed,'discovery' if k<32 else 'holdout',*m[j,k]])
            for split,sl in [('discovery',slice(0,32)),('holdout',slice(32,48)),('all',slice(None))]:
                v=m[j,sl];s.writerow([*key,split,len(v),*v.mean(axis=0)])
    f.close();g.close()
    f,o=write('paired098.csv',['duration','resource','H','G','lhs','rhs','split','metric','delta','low95','high95','n'])
    rng=np.random.default_rng(98001);n=0
    for dur,b in ENVS:
        for H,G in ((.3,0),(.3,1),(.6,1),(0,0)):
            names=[x[0] for x in D]
            pairs=[(x,'overlap') for x in names if x!='overlap']+[(x,'m_a0q0s0') for x in names if x.startswith('m_') and x!='m_a0q0s0']
            pairs += [('m_a4q1s1','m_a4q1s0'),('m_a4q1s1','m_a4q0s1'),('m_a4q1s1','m_a0q1s1'),('2_a4q1s1','1_a4q1s1'),('2_a4q1s0','1_a4q1s0'),('2_a0q0s0','1_a0q0s0'),('sep_a4','separation'),('reg_a4','reg100')]
            for x,y in pairs:
                delta=ALL[dur,b,x,H,G]-ALL[dur,b,y,H,G]
                for split,sl in [('discovery',slice(0,32)),('holdout',slice(32,48))]:
                    v=delta[sl];ix=rng.integers(0,len(v),(2000,len(v)));means=v[ix].mean(axis=1);lo,hi=np.percentile(means,[2.5,97.5],axis=0)
                    for i,metric in enumerate(MET):o.writerow([dur,b,H,G,x,y,split,metric,v[:,i].mean(),lo[i],hi[i],len(v)]);n+=1
    f.close();print('paired intervals',n,'seed-worlds',sum(map(len,ALL.values())))
if __name__=='__main__':main()
