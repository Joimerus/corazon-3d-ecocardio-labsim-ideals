import numpy as np, sys, json
sys.path.insert(0,'/home/claude/work/scripts'); from views import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
AZ=dict(A4C=0.0,PLAX=52.0,A2C=116.0)
def view_defs(P=None):
    V={}
    cL=APEX+EZ*45
    V['A4C']=dict(c=cL+EZ*10,r=edir(AZ['A4C']+180),u=-EZ,hw=75,hh=80)
    V['A2C']=dict(c=cL+EZ*10,r=edir(AZ['A2C']),u=-EZ,hw=75,hh=80)
    V['PLAX']=dict(c=cL+EZ*25,r=EZ,u=edir(AZ['PLAX']),hw=85,hh=70)
    return V
def panel(vol,V,fn,cmap='gray',order=0,vmax=None,titles=None,ncol=4):
    n=len(V); nr=(n+ncol-1)//ncol
    fig,ax=plt.subplots(nr,ncol,figsize=(4.2*ncol,4.2*nr)); ax=np.atleast_2d(ax)
    for a in ax.ravel(): a.axis('off')
    for a,(k,v) in zip(ax.ravel(),V.items()):
        im=sample(vol,np.asarray(v['c']),np.asarray(v['r']),np.asarray(v['u']),v['hw'],v['hh'],order=order)
        a.imshow(im,cmap=cmap,vmin=0,vmax=vmax if vmax else im.max(),extent=[-v['hw'],v['hw'],-v['hh'],v['hh']],interpolation='nearest'); a.set_title(k,fontsize=10)
    plt.tight_layout(); plt.savefig(fn,dpi=80); plt.close()
