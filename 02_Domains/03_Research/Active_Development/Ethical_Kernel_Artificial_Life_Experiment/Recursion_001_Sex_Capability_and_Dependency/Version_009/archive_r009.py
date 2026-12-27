"""V009 exact lossless raw factorization: derive bookkeeping, dedup prefixes and blocks."""
import numpy as np,pathlib,hashlib,sys
from analyse_r009 import SHAPE,FIELDS,F,BSHAPE
ROOT=pathlib.Path(__file__).resolve().parent
KEPT=('expired_A','expired_B','used_A','used_B','used_specialist','delivered','host_service','import_A','import_B','import_specialist','remote_origin','remote_host','transport')
def sha_file(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for chunk in iter(lambda:f.read(1<<20),b''):h.update(chunk)
 return h.hexdigest()
def pack_block(data,name,x):
 a=np.ascontiguousarray(x);block=a.reshape(-1,20)
 vals,inv=np.unique(block,return_inverse=True,axis=0)
 data[name+'_blocks']=vals;data[name+'_idx']=inv.astype(np.uint16 if len(vals)<=65536 else np.uint32);data[name+'_shape']=a.shape
def unpack_block(f,name):return f[name+'_blocks'][f[name+'_idx']].reshape(tuple(f[name+'_shape']))
def pack():
 raw=np.memmap(ROOT/'raw.bin',dtype='uint8',mode='r',shape=SHAPE)
 data={'raw_sha256':sha_file(ROOT/'raw.bin'),'input':np.fromfile(ROOT/'worlds.bin',dtype='uint8').reshape(48,2,4,120,4,6),'bounds':np.fromfile(ROOT/'bounds.bin',dtype='<u2').reshape(BSHAPE)}
 for k in KEPT:
  x=raw[...,F[k]]
  pack_block(data,k+'_quiet',x[:,:,:,0])
  pack_block(data,k+'_shock',x[:,:,:,1:,:,40:])
  print('packed',k,flush=True)
 np.savez_compressed(ROOT/'factor_raw.npz',**data)
def restore(verify):
 f=np.load(ROOT/'factor_raw.npz')
 dst=np.memmap(ROOT/'restored_raw.bin',mode='w+',dtype='uint8',shape=SHAPE)
 inp=f['input']
 shape=SHAPE[:-1]
 # exact exogenous schedule from stored bytes. Shared policy axis.
 for i,k in enumerate(('demand','arrival_A','arrival_B','equipment','specialist','infra')):
  dst[...,F[k]]=inp[:,:,:,None,None,:,:,i]
 dst[:,:,:,1,:,40:80,:,F['arrival_B']]=0
 for ei,k in [(2,'equipment'),(3,'specialist'),(4,'infra')]:dst[:,:,:,ei,:,40:80,:,F[k]]//=2
 dst[...,F['transport_capacity']]=24;dst[:,:,:,5,:,40:80,:,F['transport_capacity']]=6
 for k in KEPT:
  q=unpack_block(f,k+'_quiet');r=unpack_block(f,k+'_shock')
  dst[:,:,:,0,...,F[k]]=q
  dst[:,:,:,1:,:,:40,:,F[k]]=q[:,:,:,None,:,:40]
  dst[:,:,:,1:,:,40:,:,F[k]]=r
  print('restored',k,flush=True)
 for res in ['A','B']:
  stock=np.full(shape[:5]+(4,),12,dtype=np.int16)
  for t in range(120):
   d=dst[...,t,:,:]
   d[...,F['start_'+res]]=stock
   available=stock-d[...,F['expired_'+res]]
   arrived=d[...,F['arrival_'+res]].astype(np.int16)
   accept=np.minimum(arrived,36-available)
   stock=available+accept-d[...,F['used_'+res]]
   assert (stock>=0).all() and (stock<=36).all()
   d[...,F['accepted_'+res]]=accept
   d[...,F['overflow_'+res]]=arrived-accept
   d[...,F['end_'+res]]=stock
 dst[...,F['used_equipment']]=dst[...,F['host_service']]
 dst[...,F['used_infra']]=dst[...,F['host_service']]
 dst.flush();digest=sha_file(ROOT/'restored_raw.bin')
 assert digest==str(f['raw_sha256']),(digest,str(f['raw_sha256']))
 if verify:
  assert sha_file(ROOT/'raw.bin')==digest
  assert np.array_equal(np.fromfile(ROOT/'worlds.bin',dtype='uint8').reshape(inp.shape),inp)
  assert np.array_equal(np.fromfile(ROOT/'bounds.bin',dtype='<u2').reshape(BSHAPE),f['bounds'])
 else:
  inp.tofile(ROOT/'worlds.bin');f['bounds'].tofile(ROOT/'bounds.bin')
  dst=None;(ROOT/'restored_raw.bin').rename(ROOT/'raw.bin')
 print('PASS exact raw/world input/bound restoration SHA256',digest,flush=True)
if __name__=='__main__':
 if sys.argv[1]=='pack':pack()
 elif sys.argv[1]=='verify':restore(True)
 elif sys.argv[1]=='restore':restore(False)
