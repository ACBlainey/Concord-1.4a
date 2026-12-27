"""Lossless bitwise dictionary and fixed-block factorization of raw NPZ arrays."""
import numpy as np, pathlib, hashlib, sys
ROOT=pathlib.Path(__file__).resolve().parent
# arrays with an innermost record dimension; compress each column independently.
COLUMN={'daily','recipient_care','people','metrics','training_records','qualification'}
def sha(x):return hashlib.sha256(np.ascontiguousarray(x).tobytes()).hexdigest()
def compact_dtype(n):
 return np.uint8 if n<=256 else np.uint16 if n<=65536 else np.uint32 if n<=4294967296 else np.uint64
def pack():
 src=np.load(ROOT/'raw.npz'); data={}
 for key in src.files:
  a=src[key]
  if key not in COLUMN:
   data[key]=a;continue
  data[key+'__shape']=a.shape;data[key+'__dtype']=a.dtype.str;data[key+'__sha']=sha(a)
  for col in range(a.shape[-1]):
   x=np.ascontiguousarray(a[...,col]); flat=x.ravel().view(np.dtype('u'+str(x.dtype.itemsize)))
   # exact raw bit patterns, preserving signed zero.
   vals,inv=np.unique(flat,return_inverse=True)
   inv=inv.astype(compact_dtype(len(vals)))
   # Dedup exact contiguous 10-value blocks (full time windows or labour rows).
   block=10 if len(inv)%10==0 else 1
   blocks,ids=np.unique(inv.reshape(-1,block),axis=0,return_inverse=True)
   data[f'{key}__{col}__values']=vals
   data[f'{key}__{col}__blocks']=blocks
   data[f'{key}__{col}__idx']=ids.astype(compact_dtype(len(blocks)))
  print('packed',key,a.shape,sha(a),flush=True)
 np.savez_compressed(ROOT/'factor_raw.npz',**data)
def unpack(check_original=False):
 f=np.load(ROOT/'factor_raw.npz'); out={}
 for key in f.files:
  if '__' in key:continue
  out[key]=f[key]
 for key in COLUMN:
  shape=tuple(f[key+'__shape']);dtype=np.dtype(str(f[key+'__dtype']));a=np.empty(shape,dtype=dtype)
  for col in range(shape[-1]):
   vals=f[f'{key}__{col}__values'];blocks=f[f'{key}__{col}__blocks'];idx=f[f'{key}__{col}__idx']
   x=vals[blocks[idx].ravel()].view(dtype).reshape(shape[:-1])
   a[...,col]=x
  assert sha(a)==str(f[key+'__sha'])
  out[key]=a
  print('verified',key,sha(a),flush=True)
 if check_original:
  old=np.load(ROOT/'raw.npz')
  assert set(old.files)==set(out)
  for k in out:assert old[k].dtype==out[k].dtype and old[k].shape==out[k].shape and sha(old[k])==sha(out[k]),k
  print('PASS all arrays bytewise identical to original')
 else:
  np.savez_compressed(ROOT/'restored_raw.npz',**out)
  print('PASS reconstructed raw arrays')
if __name__=='__main__':
 if sys.argv[1]=='pack':pack()
 elif sys.argv[1]=='verify':unpack(True)
 elif sys.argv[1]=='restore':unpack()
