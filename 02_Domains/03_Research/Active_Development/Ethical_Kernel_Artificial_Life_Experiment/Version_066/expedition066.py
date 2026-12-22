"""V066 controlled stochastic excursion model. No changes to parent ABM."""
from itertools import product
import gzip,json,hashlib
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
SEEDS=tuple(range(2201,2457))
CAPS=(8,16,32,64,96); DISTANCES=(3,6,9,12,15); AGES=(2,12,30,60)
FILLS=("low","high"); HORIZONS=(12,48); TURNOVER={"slow":(.015,.010),"fast":(.12,.08)}
POLICIES=("expire","split","aged","stale"); TTL=20; CARRY=96; INTAKE=6; LOCAL=1.; COST=.5
TMAX=max(AGES)+max(DISTANCES)+max(HORIZONS)
def observed_stock(c,fill):return round((.2 if fill=="low" else .8)*c)
def forecast(c,stock,age,d,p,q,policy):
    equilibrium=c*p/(p+q)
    if policy=="expire" and age>TTL:return None
    if policy=="split" and age>TTL:return equilibrium
    if policy=="stale":return float(stock)
    return equilibrium+(stock-equilibrium)*(1-p-q)**(age+d)
def choose(c,arrival,d,horizon,p,q):
    feasible=max(0,horizon-2*d)
    if arrival is None or not feasible:return 0,0.
    available=arrival;carried=0.;hbest=0;best=0.
    for h in range(1,feasible+1):
        consumed=min(INTAKE,available,CARRY-carried);carried+=consumed
        net=carried-LOCAL*(2*d+h)-COST*2*d
        if net>best+1e-10:hbest,best=h,net
        available=(available-consumed)*(1-q)+(c-available+consumed)*p
    return hbest,best
def transition(state,u,p,q):
    return np.where(state,u>=q,u<p)
def populations(draws,c,stock,p,q,arrivals):
    state=np.zeros((draws.shape[0],c),dtype=bool);state[:,:stock]=True
    results={}
    for t in range(1,max(arrivals)+1):
        state=transition(state,draws[:,t-1,:c],p,q)
        if t in arrivals:results[t]=state.copy()
    return results
def prefix(draws,state,arrival,d,p,q):
    """Simulate all feasible harvest lengths using a shared prefix, no policy input."""
    c=state.shape[1];current=state.copy();carried=np.zeros(len(state),dtype=np.int16)
    n=max(HORIZONS)-2*d
    values=np.zeros((len(state),n+1),dtype=np.int16)
    for h in range(1,n+1):
        if h>1:current=transition(current,draws[:,arrival+h-2,:c],p,q)
        quantity=np.minimum(np.minimum(current.sum(axis=1),INTAKE),CARRY-carried)
        mask=current & (np.cumsum(current,axis=1)<=quantity[:,None])
        assert np.array_equal(mask.sum(axis=1),quantity)
        current=current & ~mask
        carried+=quantity;values[:,h]=carried
    assert np.all(np.diff(values,axis=1)>=0) and np.max(values)<=CARRY
    assert np.all(np.diff(values,axis=1)<=INTAKE)
    return values
def compute():
    draws=np.stack([np.random.default_rng(s).random((TMAX,max(CAPS)),dtype=np.float32) for s in SEEDS])
    sha=hashlib.sha256(draws.tobytes()).hexdigest()
    arrival_times={a+d for a,d in product(AGES,DISTANCES)}
    for turn,(p,q) in TURNOVER.items():
        rows=[]
        for c,fill in product(CAPS,FILLS):
            stock=observed_stock(c,fill);states=populations(draws,c,stock,p,q,arrival_times)
            for a,d in product(AGES,DISTANCES):
                state=states[a+d];realised=prefix(draws,state,a+d,d,p,q)
                forecasts={policy:forecast(c,stock,a,d,p,q,policy) for policy in POLICIES}
                decisions={}
                for horizon in HORIZONS:
                    decisions[str(horizon)]={policy:{"h":h,"predicted_net":net} for policy,arr in forecasts.items() for h,net in [choose(c,arr,d,horizon,p,q)]}
                rows.append(dict(turnover=turn,capacity=c,fill=fill,stock=stock,age=a,distance=d,
                    arrival_stock=state.sum(axis=1).tolist(),harvest_prefix=realised.tolist(),forecasts=forecasts,decisions=decisions))
        assert len(rows)==200
        file=ROOT/f"results_{turn}.json.gz"
        with gzip.open(file,"wt",compresslevel=5) as f:json.dump(dict(seed_ids=SEEDS,uniform_sha256=sha,uniform_shape=draws.shape,rows=rows),f,separators=(",",":"))
        print(f"{turn}: {len(rows)} matched physical contexts; {len(rows)*len(HORIZONS)*len(POLICIES)*len(SEEDS)} policy-context-seed decisions",flush=True)
if __name__=="__main__":compute()
