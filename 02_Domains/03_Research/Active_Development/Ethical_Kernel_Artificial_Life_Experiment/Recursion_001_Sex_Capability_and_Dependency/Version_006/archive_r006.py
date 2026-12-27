"""Lossless factorization of raw results; regenerate all material arrays exactly.
Usage: python archive_r006.py pack OR python archive_r006.py verify
"""
import hashlib, pathlib, sys, json
import numpy as np
from model_r006 import material
ROOT=pathlib.Path(__file__).resolve().parent
def hash_array(a): return hashlib.sha256(a.tobytes(order='C')).hexdigest()
def reconstruct(daily,amps):
    s,c,t,f=daily.shape
    result=np.empty((s,c,len(amps),t,6),dtype=np.float64)
    for i in range(s):
        for j in range(c):
            for k,a in enumerate(amps):
                result[i,j,k]=material(daily[i,j],a)
    return result
if sys.argv[1]=='pack':
    for source in sorted(ROOT.glob('raw_n*_onset*.npz')):
        raw=np.load(source); restored=reconstruct(raw['daily'],raw['amplitudes'])
        assert np.array_equal(restored,raw['material'])
        meta={k:raw[k] for k in raw.files if k!='material'}
        meta['material_sha256']=hash_array(raw['material'])
        np.savez_compressed(ROOT/('factor_'+source.name),**meta)
        print(source.name,hash_array(restored),flush=True)
elif sys.argv[1]=='verify':
    for source in sorted(ROOT.glob('factor_raw*.npz')):
        raw=np.load(source); restored=reconstruct(raw['daily'],raw['amplitudes'])
        assert hash_array(restored)==str(raw['material_sha256'])
        print(source.name,'PASS',flush=True)
else: raise SystemExit('pack or verify')
