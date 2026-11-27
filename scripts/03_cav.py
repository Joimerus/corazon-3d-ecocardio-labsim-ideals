import numpy as np, sys
from scipy import ndimage as ndi
sys.path.insert(0,'scripts'); from common import *
L=np.load(C+'labels.npy')
solid=L>0
lab,n=ndi.label(~solid)
sizes=ndi.sum(np.ones_like(lab),lab,range(1,n+1))
ext=lab[0,0,0]
print('componentes vacias',n)
order=np.argsort(-sizes)
cav=np.zeros(SHAPE,np.uint8)
k=0
for o in order[:14]:
    l=o+1
    if l==ext: print('exterior',sizes[o]*H**3/1000); continue
    if sizes[o]*H**3<300: continue
    k+=1; cav[lab==l]=k
    com=i2w(np.array(ndi.center_of_mass(lab==l)))
    # etiquetas de pared vecinas
    nb=ndi.binary_dilation(lab==l,iterations=2)&solid
    u,c=np.unique(L[nb],return_counts=True)
    print(k,'vol %.1f ml'%(sizes[o]*H**3/1000),'com',com.round(1),dict(zip(u.tolist(),c.tolist())))
np.save(C+'cav_raw.npy',cav)
