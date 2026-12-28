"""Exact original V012 raw ledger factorization and verified restoration."""
import sys,pathlib
import numpy as np
from archive_r010 import pack,unpack,sha,KEPT,INPUT_SHAPE
from analyse_r012 import F,SHAPE,BSHAPE,supply
ROOT=pathlib.Path(__file__).resolve().parent
def make():
 raw=np.memmap(ROOT/'raw012.bin',dtype=np.uint8,mode='r',shape=SHAPE)
 out={'input':np.fromfile(ROOT/'worlds.bin',dtype=np.uint8).reshape(INPUT_SHAPE),'bounds':np.fromfile(ROOT/'bounds012.bin',dtype='<u2').reshape(BSHAPE),'original_sha':np.array(sha(ROOT/'raw012.bin'))}
 for k in KEPT:
  i=F[k];pack(raw[:,:,:,0,:,:,:,i],out,k+'_quiet');pack(raw[:,:,:,1:,:,40:,:,i],out,k+'_shock')
 np.savez_compressed(ROOT/'factor_raw.npz',**out)
 print('Factored archive', (ROOT/'factor_raw.npz').stat().st_size,flush=True)
def restore(dest):
 with np.load(ROOT/'factor_raw.npz',allow_pickle=False) as f:
  dst=np.memmap(dest,dtype=np.uint8,mode='w+',shape=SHAPE);dst[:]=0
  for k in KEPT:
   q=unpack(f,k+'_quiet');r=unpack(f,k+'_shock')
   dst[:,:,:,0,:,:,:,F[k]]=q
   dst[:,:,:,1:,:,:40,:,F[k]]=q[:,:,:,None,:,:40,:]
   dst[:,:,:,1:,:,40:,:,F[k]]=r
  inp=f['input'][:,:,[0,2,3]]
  for i,k in [(0,'demand'),(1,'arrival_A'),(3,'equipment'),(4,'specialist'),(5,'infra')]:dst[...,F[k]]=inp[:,:,:,None,None,:,:,i]
  gross=inp[...,2]
  for p in range(SHAPE[4]):
   for e in range(SHAPE[3]):
    s=supply(gross,e,p)
    dst[:,:,:,e,p,:,:,44:58]=s[...,:14]
    dst[:,:,:,e,p,:,:,F['arrival_B']]=s[...,14]
  dst[...,F['transport_capacity']]=24;dst[:,:,:,4,:,40:80,:,F['transport_capacity']]=6
  dst[...,F['used_equipment']]=dst[...,F['host_service']];dst[...,F['used_infra']]=dst[...,F['host_service']]
  for res in ('A','B'):
   stock=np.full(SHAPE[:5]+(4,),12,dtype=np.int16)
   for t in range(120):
    d=dst[...,t,:,:];d[...,F['start_'+res]]=stock;avail=stock-d[...,F['expired_'+res]]
    accepted=np.minimum(d[...,F['arrival_'+res]],36-avail);overflow=d[...,F['arrival_'+res]]-accepted
    d[...,F['accepted_'+res]]=accepted;d[...,F['overflow_'+res]]=overflow;stock=avail+accepted-d[...,F['used_'+res]]
    if res=='B':
     stock=stock+d[...,F['fresh_reserve_received']]+d[...,F['aged_reserve_received']]-d[...,F['aged_reserve_sent']]
     d[...,F['reserve_movements']]=d[...,F['fresh_reserve_received']]+d[...,F['aged_reserve_received']]
     d[...,F['final_discarded_B']]=overflow-d[...,F['recovered_overflow_source']]
    assert ((stock>=0)&(stock<=36)).all();d[...,F['end_'+res]]=stock
  dst.flush();del dst
  actual=sha(dest);expected=str(f['original_sha']);print('Restored SHA256',actual,flush=True)
  assert actual==expected,(actual,expected)
  for name,k in [('worlds.bin','input'),('bounds012.bin','bounds')]:
   path=ROOT/name
   if path.exists():assert path.read_bytes()==f[k].tobytes()
   else:f[k].tofile(path)
  print('PASS byte-for-byte original raw, input, bounds',flush=True)
if __name__=='__main__':
 if sys.argv[1]=='pack':make();restore(ROOT/'restored_raw012.bin')
 elif sys.argv[1]=='restore':restore(ROOT/'raw012.bin')
 else:raise ValueError(sys.argv[1])
