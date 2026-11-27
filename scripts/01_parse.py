import numpy as np, sys
f='/home/claude/data/rodero/ext/average.vtk'
NP=379158; NC=1766006
pts=np.loadtxt(f,skiprows=5,max_rows=NP,dtype=np.float32)
cells=np.loadtxt(f,skiprows=2145172,max_rows=NC,dtype=np.int32)
ids=np.loadtxt(f,skiprows=3911181,max_rows=NC,dtype=np.int32)
print(pts.shape,cells.shape,ids.shape, cells[:2])
assert (cells[:,0]==4).all()
np.savez_compressed('cache/mesh.npz',pts=pts,tets=cells[:,1:],ids=ids)
print('bbox',pts.min(0),pts.max(0))
for l in np.unique(ids):
    m=ids==l; p=pts[np.unique(cells[m,1:])]
    print(l,m.sum(),'centro',p.mean(0).round(1),'ext',(p.max(0)-p.min(0)).round(1))
