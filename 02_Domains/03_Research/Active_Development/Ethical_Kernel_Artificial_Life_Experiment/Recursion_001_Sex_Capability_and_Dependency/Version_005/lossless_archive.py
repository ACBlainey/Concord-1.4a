"""Lossless portable encoding of raw result arrays and life histories; decoder reconstructs original values (NPZ and gzip container byte metadata may differ)."""
import numpy as np, lzma, gzip, io, sys, shutil
from pathlib import Path
from model_r005 import ENVS
def encode(r):
    stem=f'raw_r{r:.2f}'
    with np.load(stem+'.npz') as z:
        a=z['series']
        d=np.diff(a,axis=2,prepend=np.zeros_like(a[:,:,:1,:]))
        assert d.min()>=-32768 and d.max()<=32767
        b=io.BytesIO();np.savez(b,delta=d.astype('<i2').transpose(0,1,3,2),**{k:z[k] for k in z.files if k!='series'})
    Path(stem+'.delta.xz').write_bytes(lzma.compress(b.getvalue(),preset=6))
    with gzip.open(f'lives_r{r:.2f}.csv.gz','rb') as f,lzma.open(f'lives_r{r:.2f}.csv.xz','wb',preset=6) as g:shutil.copyfileobj(f,g)
def decode(r,verify=False):
    stem=f'raw_r{r:.2f}'
    with np.load(io.BytesIO(lzma.decompress(Path(stem+'.delta.xz').read_bytes()))) as z:
        a=np.cumsum(z['delta'].transpose(0,1,3,2),axis=2,dtype=np.int32)
        meta={k:z[k] for k in z.files if k!='delta'}
        if verify:
            with np.load(stem+'.npz') as original:assert np.array_equal(a,original['series']) and all(np.array_equal(v,original[k]) for k,v in meta.items())
        else:np.savez_compressed(stem+'.npz',series=a,**meta)
    if verify:
        with lzma.open(f'lives_r{r:.2f}.csv.xz','rb') as f,gzip.open(f'lives_r{r:.2f}.csv.gz','rb') as g:
            while True:
                a=f.read(1048576);b=g.read(1048576);assert a==b
                if not a:break
    else:
        with lzma.open(f'lives_r{r:.2f}.csv.xz','rb') as f,gzip.open(f'lives_r{r:.2f}.csv.gz','wb') as g:shutil.copyfileobj(f,g)
if __name__=='__main__':
    for r in ENVS:
        if sys.argv[1]=='encode':encode(r);decode(r,True);print(r,'lossless value and life-history byte identity verified',flush=True)
        elif sys.argv[1]=='decode':decode(r)
