"""Deterministic no-trip, continuously alive, forced-unresolved path, independent of model class."""
from pathlib import Path
import numpy as np,json,csv,glob
ROOT=Path(__file__).resolve().parent
from model085 import CONTROL085,STARTUPS,REGIMES085,SEEDS,ROUNDS,FIELDS,MFIELDS,TFIELDS,SFIELDS,BFIELDS
def hypothetical(name):
    T=int(name[1:]) if name.startswith('T') else 800
    H=int(name[-1]) if name.startswith(('StartH','HoldH')) else 4
    advance=int(name[1:].split('C')[0].split('Recur')[0]) if name.startswith('A') else 0
    K=int(name[-1]) if name in ('A8C2','A8C8') else 4
    release=24 if name=='Fast24' else 48
    readings=[];bw=cw=0;records=[]
    for t in range(ROUNDS):
        active=readings[-80:];w=round(sum(calib*round(1000*2**(-(t-when)/H)) for when,calib in active)/1000)
        bcap=min(48,t+1);ccap=min(48,48*(t+1)//release+advance)
        low=min(48-bw,bcap-bw);high=min(48-cw,ccap-cw,K)
        assert min(low,high)>=0
        records.append(dict(policy=name,round0=t,threshold=T,half_life=H,weight=w,background_count=low,confirmation_count=high,background_before=48-bw,confirmation_before=48-cw,confirmation_release=ccap,reachable=int(w>=T)))
        bw+=low;cw+=high;readings.extend([(t,60)]*low+[(t,90)]*high)
    return records
def write(name,rows):
    with open(ROOT/name,'w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]));out.writeheader();out.writerows(rows)
if __name__=='__main__':
    names=('c4_pace_hi1_strict',)+STARTUPS
    theory={n:hypothetical(n) for n in names};write('reachability_curves085.csv',[r for n in names for r in theory[n]])
    results=[]
    for n,rows in theory.items():
        hits=[r['round0'] for r in rows if r['reachable']]
        results.append(dict(policy=n,threshold=rows[0]['threshold'],startup_half=rows[0]['half_life'],first_theoretical_round0=hits[0] if hits else -1,peak_hypothetical_weight=max(r['weight'] for r in rows),sensor_cost_before_cross=96-rows[hits[0]]['background_before']-rows[hits[0]]['confirmation_before'] if hits else -1))
    checks=0
    for path in sorted(ROOT.glob('raw_*.npz')):
        with np.load(path) as z:
            md=json.loads(str(z['metadata']));m=z['memory'];r=z['results'];b=z['budgets'];q=z['boot'];s=z['sensor']
            for n,rows in theory.items():
                j=md['policies'].index(n);target=np.array([x['weight'] for x in rows]);counts=np.array([[x['background_count'],x['confirmation_count']] for x in rows])
                for k in range(len(SEEDS)):
                    warm=np.flatnonzero(q[j,k,:,TFIELDS.index('first_warm')]);actual=warm[0] if len(warm) else ROUNDS
                    alive=r[j,k,:,FIELDS.index('alive')];prealive=np.r_[60,alive[:-1]]
                    stopped=np.flatnonzero(prealive==0);stop=int(stopped[0]) if len(stopped) else ROUNDS
                    end=min(actual,stop,ROUNDS)
                    np.testing.assert_array_equal(m[j,k,:min(end+1,ROUNDS),MFIELDS.index('weight')],target[:min(end+1,ROUNDS)])
                    np.testing.assert_array_equal(b[j,k,:end][:,[BFIELDS.index('low_funded'),BFIELDS.index('high_funded')]],counts[:end])
                    checks+=1
    write('reachability085.csv',results)
    print(checks,'strict trajectories checked against uninterrupted counterfactual up to first threshold or cessation',flush=True)
    for r in results:print(r,flush=True)
