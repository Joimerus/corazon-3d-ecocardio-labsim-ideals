"""Pared limpia, luces de vasos, tapas, engrosado minimo y relleno de surcos. Salidas: wall.npy (bool), chamber.npy (uint8)"""
import numpy as np, sys
from scipy import ndimage as ndi
sys.path.insert(0,'scripts'); from geom import *
L=np.load(C+'labels.npy'); cav=np.load(C+'cav_raw.npy')
valve=(L>=7)&(L<=10)
wall=(L>0)&~valve
# grosor por etiqueta
edt=ndi.distance_transform_edt(wall,sampling=H)
for l in [1,2,3,4,5,6]:
    v=edt[L==l]; print('etq',l,'semi-grosor p50 %.2f p90 %.2f max %.2f'%(np.percentile(v,50),np.percentile(v,90),v.max()))
del edt
def fill2d(mask):
    out=np.zeros_like(mask)
    for ax in range(3):
        m=np.moveaxis(mask,ax,0); o=np.moveaxis(out,ax,0)
        for i in range(m.shape[0]):
            if m[i].any(): o[i]|=ndi.binary_fill_holes(m[i])&~m[i]
    return out
ao=fill2d((L==5)|(L==9)); pa=fill2d((L==6)|(L==10))
ao&=~(L>0); pa&=~(L>0)
ao&=(cav==0); pa&=(cav==0)
# quedarse con el componente mayor
def biggest(m):
    lab,n=ndi.label(m); 
    if n==0: return m
    s=ndi.sum(m,lab,range(1,n+1)); return lab==(1+np.argmax(s))
ao=biggest(ao); pa=biggest(pa)
print('luz Ao %.1f ml, AP %.1f ml'%(ao.sum()*H**3/1000,pa.sum()*H**3/1000))
ch=cav.copy()            # 1 VD 2 VI 3 AD 4 AI 5 Ao 6 AP
ch[ao]=5; ch[pa]=6
# los planos valvulares pasan a ser sangre: se reparten a la camara mas cercana
vidx=np.argwhere(valve)
d,ind=ndi.distance_transform_edt(ch==0,return_indices=True)
near=ch[ind[0][valve],ind[1][valve],ind[2][valve]]
ch[valve]=near
del d,ind
blood=ch>0
# tapas en los extremos abiertos de los vasos (1,5 mm)
ext=~(wall|blood)
lab,n=ndi.label(ext); ext=lab==lab[0,0,0]
cap=ndi.binary_dilation(blood,iterations=3)&ext
wall|=cap
# huecos internos que no son camara -> pared
other=~(wall|blood|ext); print('huecos internos a pared',other.sum()); wall|=other
# engrosado minimo hacia fuera (+0,5 mm en todo; +1 mm en auriculas y vasos)
ext=~(wall|blood)
thin=(L>=3)&(L<=6)|(L>=11)
grow=(ndi.binary_dilation(wall,iterations=1)|ndi.binary_dilation(thin,iterations=2))&ext
wall|=grow
# relleno de surcos exteriores (cierre r=3 mm)
solid=wall|blood
r=3.0
dil=ndi.distance_transform_edt(~solid,sampling=H)<=r
clo=ndi.distance_transform_edt(dil,sampling=H)>r
fill=clo&~solid; print('relleno de surcos %.1f ml'%(fill.sum()*H**3/1000))
wall|=fill
np.save(C+'wall.npy',wall); np.save(C+'chamber.npy',ch)
for i,nm in enumerate(['VD','VI','AD','AI','Ao','AP'],1): print(nm,'%.1f ml'%((ch==i).sum()*H**3/1000))
print('solido %.1f ml'%((wall|blood).sum()*H**3/1000))
