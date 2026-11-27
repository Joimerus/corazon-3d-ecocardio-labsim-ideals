import numpy as np, sys, json
sys.path.insert(0,'scripts'); from geom import *
L=np.load(C+'labels.npy'); cav=np.load(C+'cav_raw.npy')
def plane_of(lbl):
    idx=np.argwhere(L==lbl); p=i2w(idx); c=p.mean(0)
    w,v=np.linalg.eigh(np.cov((p-c).T)); n=v[:,0]
    rad=np.sqrt(w[1:]*2)  # semiejes aprox (disco: var=r^2/4 -> r=2*sqrt(var))
    return c,n,2*np.sqrt(w[1:]),v[:,1:]
R={}
for name,l in [('MV',7),('TV',8),('AV',9),('PV',10)]:
    c,n,ax,vv=plane_of(l); R[name]=dict(c=c.tolist(),n=n.tolist(),semi=ax.tolist()); print(name,c.round(1),n.round(2),'semiejes',ax.round(1))
com={k:i2w(np.array(ndi.center_of_mass(cav==i))) for k,i in [('RV',1),('LV',2),('RA',3),('LA',4)]}
mv=np.array(R['MV']['c'])
lv=i2w(np.argwhere(cav==2)); d=np.linalg.norm(lv-mv,axis=1); apex=lv[d.argmax()]
# afinar: eje = apex->mv; apex = punto mas lejano a lo largo del eje
ez=unit(mv-apex)
for it in range(3):
    t=(lv-mv)@ez; far=lv[t<np.percentile(t,0.05)]; apex=far.mean(0); ez=unit(mv-apex)
print('apex cav',apex.round(1),'long',np.linalg.norm(mv-apex).round(1),'ez',ez.round(2))
for k in R:
    n=np.array(R[k]['n']); 
print('angulo eje VI vs normal AV',np.degrees(np.arccos(abs(np.dot(ez,R['AV']['n'])))).round(1))
print('angulo eje VI vs normal MV',np.degrees(np.arccos(abs(np.dot(ez,R['MV']['n'])))).round(1))
R['apex']=apex.tolist(); R['ez']=ez.tolist(); R['com']={k:v.tolist() for k,v in com.items()}
json.dump(R,open(C+'landmarks.json','w'),indent=1)
print(com)
