import numpy as np,json
from pathlib import Path
from ecology097 import T,N,HOME,ENVS,POPCOUNT,conditions
import parent099 as parent
FEATURES=['const','demand/8','current_minrisk','current_maxrisk','current_slots/8','alive_min','alive_max','target_minrisk','target_maxrisk','target_slots/8']
def features(demand,p,k,alive,fp,fk):
    def pairmin(x):return np.minimum(x,np.roll(x,-1,axis=-1))
    def pairmax(x):return np.maximum(x,np.roll(x,-1,axis=-1))
    return np.stack((np.ones_like(k,float),demand/8,pairmin(p),pairmax(p),k/8,pairmin(alive),pairmax(alive),pairmin(fp),pairmax(fp),fk/8),axis=-1)
def sigmoid(x):return 1/(1+np.exp(-np.clip(x,-35,35)))
def fit(X,y):
    b=np.zeros(X.shape[1]);reg=np.eye(len(b));reg[0,0]=0.01
    for _ in range(25):
        p=sigmoid(X@b);v=p*(1-p)
        b+=np.linalg.solve(X.T@(X*v[:,None])+reg,X.T@(y-p)-reg@b)
    return b
def train(source=Path('../v099')):
    ans={}
    d=parent.stacked()
    for dur,b in ENVS:
        p,k=conditions(d,dur,b);k=POPCOUNT[k].transpose(1,0,2);p=p.transpose(1,0,2)
        with np.load(source/f'raw_d{dur}_{b}.npz') as z:
            assert np.array_equal(z['seeds'],parent.SEEDS)
            aa=z['stocks'];ss=z['service']
            for L in (2,4):
                j=next(i for i,c in enumerate(parent.CELLS) if c[0]==f'b0_l{L}_w1_r1' and c[-3:]==(.3,1,.9))
                alive=(aa[:-1,j]>0).reshape(T,len(parent.SEEDS),4,16).mean(-1)
                demand=ss[:,j,:,:,0];target=demand[L:]
                for mode in (1,2):
                    fp,fk=(p[:-L],k[:-L]) if mode==1 else (p[L:],k[L:])
                    X=features(demand[:-L],p[:-L],k[:-L],alive[:-L],fp,fk).reshape(-1,len(FEATURES))
                    y=target.ravel()
                    bs=np.stack([fit(X,(y>=i).astype(float)) for i in (1,2)])
                    ans[f'{dur}/{b}/{L}/{mode}']=bs.tolist()
    Path('coefficients100.json').write_text(json.dumps({'features':FEATURES,'source_commit':'241796669d220d29394130d718c181e95e72972e','training_seeds':parent.SEEDS.tolist(),'coeff':ans},indent=2)+'\n')
    return ans
def read():return json.loads(Path('coefficients100.json').read_text())['coeff']
def channels(d,idx,t,L,q,p0,k0):
    # Explicit synthetic exogenous forecast channel. Future actual categories accessed only here.
    tp=p0[idx,t+L];tk=k0[idx,t+L]
    rp=d['forecast_risk'][idx,t];rk=d['forecast_slots'][idx,t]
    fp=np.where(d['forecast_correct_risk'][idx,t]<q[:,None],tp,rp)
    fk=np.where(d['forecast_correct_slots'][idx,t]<q[:,None],tk,rk)
    return fp,fk,((fp==tp).sum(axis=1)+(fk==tk).sum(axis=1))
if __name__=='__main__':train()
