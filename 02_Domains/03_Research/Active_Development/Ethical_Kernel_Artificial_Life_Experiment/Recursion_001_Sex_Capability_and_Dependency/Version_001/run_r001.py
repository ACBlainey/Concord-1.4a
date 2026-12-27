"""Parallel execution, identical simulation semantics, ordered archive output."""
import concurrent.futures as cf
from model_r001 import *
def seed_run(args):
    r,seed=args
    rows=[];events=[]
    for d in DESIGNS:
        a,e=simulate(seed,r,d);rows.append(a);events.extend([d[0],seed,*row] for row in e)
    return r,seed,np.stack(rows),events
def main():
    with cf.ProcessPoolExecutor(max_workers=6) as pool:
        for r in ENVS:
            raw=np.zeros((len(DESIGNS),len(SEEDS),T+1,len(MET)),np.int32)
            with gzip.open(f'lives_r{r:.2f}.csv.gz','wt',newline='') as f:
                out=csv.writer(f);out.writerow(['design','seed','id','sex','cap','birth','mother','father','last_tick','status','age','last_energy','harvest','actions','contribution','children'])
                for k,(_,seed,a,e) in enumerate(pool.map(seed_run,[(r,int(seed)) for seed in SEEDS])):
                    assert seed==SEEDS[k];raw[:,k]=a;out.writerows(e)
                    if (k+1)%8==0:print('regrowth',r,'seeds done',k+1,flush=True)
            np.savez_compressed(f'raw_r{r:.2f}.npz',series=raw,metrics=np.array(MET),designs=np.array(DESIGNS),seeds=SEEDS,regrowth=r)
            print(r,len(SEEDS)*len(DESIGNS),'complete',flush=True)
if __name__=='__main__':main()
