import numpy as np, sys
sys.path.insert(0,'scripts'); from common import *
d=np.load(C+'mesh.npz'); P=d['pts'].astype(np.float64); T=d['tets']; ids=d['ids']
v0=P[T[:,0]]; M=np.stack([P[T[:,1]]-v0,P[T[:,2]]-v0,P[T[:,3]]-v0],axis=2)
Mi=np.linalg.inv(M)
lo=np.floor(w2i(P[T].min(1))).astype(int); hi=np.ceil(w2i(P[T].max(1))).astype(int)
print('max bbox vox',(hi-lo).max(0), np.percentile((hi-lo).max(1),[50,99,100]))
L=np.zeros(SHAPE,np.uint8)
n=int((hi-lo).max())+1
for dx in range(n):
  for dy in range(n):
    for dz in range(n):
        idx=lo+np.array([dx,dy,dz])
        ok=(idx<=hi).all(1)
        if not ok.any(): continue
        ii=idx[ok]; p=i2w(ii)-v0[ok]
        b=np.einsum('nij,nj->ni',Mi[ok],p)
        ins=(b>=-1e-6).all(1)&(b.sum(1)<=1+1e-6)
        ii=ii[ins]; L[ii[:,0],ii[:,1],ii[:,2]]=ids[ok][ins]
print('voxeles pared',(L>0).sum()*H**3/1000,'cm3')
np.save(C+'labels.npy',L)
