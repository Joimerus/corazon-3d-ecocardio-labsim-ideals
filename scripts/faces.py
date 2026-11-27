import numpy as np, sys, json
sys.path.insert(0,'/home/claude/work/scripts'); from anat import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def faces():
    F={}
    cL=APEX+EZ*58
    F['A4C']=dict(model='A',c=cL,r=edir(AZ['A4C']+180),u=-EZ,hw=80,hh=86,title='Apical 4 cámaras')
    F['A2C']=dict(model='A',c=cL,r=edir(AZ['A2C']),u=-EZ,hw=80,hh=86,title='Apical 2 cámaras')
    n=np.cross(EZ,edir(AZ['PLAX']))
    F['PLAX']=dict(model='A',c=APEX+EZ*62+edir(AZ['PLAX'])*8,r=rot(EZ,n,25),u=rot(edir(AZ['PLAX']),n,25),hw=100,hh=80,title='Paraesternal eje largo')
    for k,t,hw in [('GV','PSAX grandes vasos',72),('MV','PSAX mitral',62),('PM','PSAX papilares',58),('AP','PSAX ápex',50)]:
        c,n=PL_B[k]; u=perp(ANT,n); r=np.cross(u,-n)
        cc=c if k=='GV' else c+edir(25)*14-((edir(25)*14)@n)*n
        if k=='GV': cc=c-r*8+u*4
        F[k]=dict(model='B',c=cc,r=r,u=u,hw=hw,hh=hw,title=t)
    return F
def bw(phiW,phiS,f,res=0.2,depth=0.0):
    n=np.cross(f['r'],f['u'])       # hacia el observador
    c=f['c']-n*depth
    w=sample(phiW,c,f['r'],f['u'],f['hw'],f['hh'],res=res,order=1)
    s=sample(phiS,c,f['r'],f['u'],f['hw'],f['hh'],res=res,order=1)
    # fuera de la rejilla -> exterior
    img=np.full(w.shape,0.33); img[s<0]=0.03; img[(s<0)&(w<0)]=0.96
    return img
def panel(models,fn,keys=None,depth=0.3):
    F=faces(); keys=keys or list(F)
    n=len(keys); ncol=4 if n>4 else n; nr=(n+ncol-1)//ncol
    fig,ax=plt.subplots(nr,ncol,figsize=(5*ncol,5*nr)); ax=np.atleast_2d(ax)
    for a in ax.ravel(): a.axis('off')
    for a,k in zip(ax.ravel(),keys):
        f=F[k]; pw,ps=models[f['model']]
        a.imshow(bw(pw,ps,f,depth=depth),cmap='gray',vmin=0,vmax=1,extent=[-f['hw'],f['hw'],-f['hh'],f['hh']]); a.set_title(f['title'],fontsize=13)
    plt.tight_layout(); plt.savefig(fn,dpi=75); plt.close()
if __name__=='__main__':
    M={}
    for m in sys.argv[2:]:
        M[m]=(np.load(C+'phiW_%s.npy'%m),np.load(C+'phiS_%s.npy'%m))
    if 'A' not in M: M['A']=M['B']
    if 'B' not in M: M['B']=M['A']
    panel(M,sys.argv[1])
