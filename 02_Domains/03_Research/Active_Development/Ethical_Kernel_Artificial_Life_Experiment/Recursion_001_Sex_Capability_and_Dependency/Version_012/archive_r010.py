"""Lossless factorization: shared input, repeated prefixes, deterministic ledgers.
Restore exact byte order and verify against original SHA-256. No quantization."""
import sys, hashlib, pathlib
import numpy as np
from analyse_r010 import F, SHAPE, BSHAPE
ROOT=pathlib.Path(__file__).resolve().parent
KEPT=('expired_A','expired_B','used_A','used_B','used_specialist','delivered','host_service','import_A','import_B','import_specialist','remote_origin','remote_host','transport','recovered_overflow_source','fresh_reserve_received','aged_reserve_sent','aged_reserve_received',*[f'B_expiry_offset_{i}' for i in range(1,9)])
INPUT_SHAPE=(48,2,4,120,4,6)
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  while b:=f.read(1<<20):h.update(b)
 return h.hexdigest()
def pack(x,out,k):
 flat=np.ascontiguousarray(x).reshape(-1,20)
 blocks,inv=np.unique(flat,axis=0,return_inverse=True)
 out[k+'_blocks']=blocks
 out[k+'_ix']=inv.astype(np.uint16 if len(blocks)<=65536 else np.uint32)
 out[k+'_shape']=np.array(x.shape,dtype=np.int32)
def unpack(f,k):
 return f[k+'_blocks'][f[k+'_ix']].reshape(tuple(f[k+'_shape']))
def make():
 raw=np.memmap(ROOT/'raw010.bin',dtype=np.uint8,mode='r',shape=SHAPE)
 out={'input':np.fromfile(ROOT/'worlds.bin',dtype=np.uint8).reshape(INPUT_SHAPE),'bounds':np.fromfile(ROOT/'bounds010.bin',dtype='<u2').reshape(BSHAPE),'original_sha':np.array(sha(ROOT/'raw010.bin'))}
 for k in KEPT:
  i=F[k]
  pack(raw[:,:,:,0,:,:,:,i],out,k+'_quiet')
  pack(raw[:,:,:,1:,:,40:,:,i],out,k+'_shock')
 np.savez_compressed(ROOT/'factor_raw.npz',**out)
 print('Factored archive', (ROOT/'factor_raw.npz').stat().st_size,flush=True)
def restore(dest):
 with np.load(ROOT/'factor_raw.npz',allow_pickle=False) as f:
  dst=np.memmap(dest,dtype=np.uint8,mode='w+',shape=SHAPE)
  dst[:]=0
  for k in KEPT:
   q=unpack(f,k+'_quiet');r=unpack(f,k+'_shock')
   dst[:,:,:,0,:,:,:,F[k]]=q
   dst[:,:,:,1:,:,:40,:,F[k]]=q[:,:,:,None,:,:40,:]
   dst[:,:,:,1:,:,40:,:,F[k]]=r
  inp=f['input'][:,:,[0,2,3]]
  for i,k in enumerate(('demand','arrival_A','arrival_B','equipment','specialist','infra')):
   dst[...,F[k]]=inp[:,:,:,None,None,:,:,i]
  dst[:,:,:,1:,:,40:80,:,F['arrival_B']]=0
  dst[...,F['transport_capacity']]=24
  dst[:,:,:,2,:,40:80,:,F['transport_capacity']]=6
  dst[...,F['used_equipment']]=dst[...,F['host_service']]
  dst[...,F['used_infra']]=dst[...,F['host_service']]
  for res in ('A','B'):
   stock=np.full(SHAPE[:5]+(4,),12,dtype=np.int16)
   for t in range(120):
    d=dst[...,t,:,:]
    d[...,F['start_'+res]]=stock
    avail=stock-d[...,F['expired_'+res]]
    accepted=np.minimum(d[...,F['arrival_'+res]],36-avail)
    overflow=d[...,F['arrival_'+res]]-accepted
    d[...,F['accepted_'+res]]=accepted;d[...,F['overflow_'+res]]=overflow
    stock=avail+accepted-d[...,F['used_'+res]]
    if res=='B':
     stock=stock+d[...,F['fresh_reserve_received']]+d[...,F['aged_reserve_received']]-d[...,F['aged_reserve_sent']]
     d[...,F['reserve_movements']]=d[...,F['fresh_reserve_received']]+d[...,F['aged_reserve_received']]
     d[...,F['final_discarded_B']]=overflow-d[...,F['recovered_overflow_source']]
    assert ((stock>=0)&(stock<=36)).all()
    d[...,F['end_'+res]]=stock
  dst.flush();del dst
  actual=sha(dest);expected=str(f['original_sha'])
  print('Restored SHA256',actual,flush=True)
  assert actual==expected,(actual,expected)
  # Create original exogenous input/bounds or compare the existing byte-exact files.
  for name,k in [('worlds.bin','input'),('bounds010.bin','bounds')]:
   path=ROOT/name
   if path.exists():assert path.read_bytes()==f[k].tobytes()
   else:f[k].tofile(path)
  print('PASS exact byte-for-byte restoration of raw ledger, input, and bounds',flush=True)
if __name__=='__main__':
 if sys.argv[1]=='pack':
  make();restore(ROOT/'restored_raw010.bin')
 elif sys.argv[1]=='restore':restore(ROOT/'raw010.bin')
 else:raise ValueError(sys.argv[1])
