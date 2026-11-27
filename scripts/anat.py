"""Estructuras anatomicas (valvulas, papilares, cuerdas, tronco pulmonar, aorta descendente) como campos de distancia."""
import numpy as np, sys, json
from scipy import ndimage as ndi
sys.path.insert(0,'/home/claude/work/scripts'); from views import *
nA=np.array(R['AV']['n']); nA=nA if nA@EZ>0 else -nA          # eje de la raiz aortica (aguas abajo)
nT=np.array(R['TV']['n']); nT=nT if nT@EZ>0 else -nT          # hacia la auricula
nP0=np.array(R['PV']['n']); nP0=nP0 if nP0[2]>0 else -nP0
AZ=dict(A4C=0.0,PLAX=52.0,A2C=116.0)
# ---- planos del modelo B
H_GV=10.0
C_GV=AV+nA*H_GV
_dT=perp(TV-C_GV,nA); TILT_TV=9.0
N_GV=unit(nA*np.cos(np.deg2rad(TILT_TV))+_dT*np.sin(np.deg2rad(TILT_TV)))
U_GV=perp(ANT,N_GV); R_GV=np.cross(U_GV,-N_GV)
DIVE=perp(nA,EZ)                    # direccion hacia la que bajan los planos inclinados
def tilted(z_axis,tilt):
    n=rot(EZ,np.cross(EZ,DIVE),tilt); return APEX+EZ*z_axis, n
PL_B=dict(GV=(C_GV,N_GV), MV=tilted(72.0,24.0), PM=tilted(36.0,6.0), AP=tilted(15.0,0.0))

def region(center,half):
    center=np.asarray(center,float); half=np.asarray(half,float)*np.ones(3)
    lo=np.maximum(np.floor(w2i(center-half)).astype(int),0); hi=np.minimum(np.ceil(w2i(center+half)).astype(int)+1,SHAPE)
    sl=tuple(slice(lo[i],hi[i]) for i in range(3)); ax=grid_axes()
    X,Y,Z=np.meshgrid(ax[0][sl[0]],ax[1][sl[1]],ax[2][sl[2]],indexing='ij')
    return sl,np.stack([X,Y,Z],-1)
def smooth(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def march(mask_fn,o,d,rmax=70,step=0.25):
    """primer radio en el que mask_fn(puntos) deja de ser True"""
    rr=np.arange(0,rmax,step); P=o[None]+rr[:,None]*d[None]; m=mask_fn(P)
    bad=np.where(~m)[0]; return rr[bad[0]] if len(bad) else rmax
def mask_sampler(mask):
    def f(P):
        I=np.round(w2i(P)).astype(int); ok=((I>=0)&(I<np.array(SHAPE))).all(1); out=np.zeros(len(P),bool)
        out[ok]=mask[I[ok,0],I[ok,1],I[ok,2]]; return out
    return f
def capsule(P,a,b,ra,rb=None):
    rb=ra if rb is None else rb
    ab=b-a; t=np.clip(((P-a)@ab)/(ab@ab),0,1); d=np.linalg.norm(P-a-t[...,None]*ab,axis=-1)
    return d-(ra+(rb-ra)*t)

class AVValve:
    """valvula auriculoventricular abierta (diastole): embudo de velos colgando del anillo"""
    def __init__(s,c,n_atr,e0,labelmask,leaf,comm,Lc=7.5,Gc=3.5,w=28.0,name=''):
        s.c=c; s.n=unit(n_atr); s.e0=perp(e0,s.n); s.e1=np.cross(s.n,s.e0); s.leaf=leaf; s.comm=comm; s.Lc=Lc; s.Gc=Gc; s.w=w; s.belly=1.3
        p=i2w(np.argwhere(labelmask)); v=p-c; z=v@s.n; q=v-z[:,None]*s.n; rho=np.linalg.norm(q,axis=1); th=np.degrees(np.arctan2(q@s.e1,q@s.e0))%360
        bins=np.arange(0,360,6); ra=[];za=[]
        for b in bins:
            m=(np.abs((th-b+180)%360-180)<6)
            r95=np.percentile(rho[m],96); ra.append(r95); za.append(z[m&(rho>0.75*r95)].mean())
        ra=np.array(ra);za=np.array(za)
        k=np.array([1,2,3,2,1.])/9
        ra=np.convolve(np.r_[ra[-2:],ra,ra[:2]],k,'valid'); za=np.convolve(np.r_[za[-2:],za,za[:2]],k,'valid')
        s.bins=np.r_[bins,360.]; s.ra=np.r_[ra,ra[0]]; s.za=np.r_[za,za[0]]
        print(name,'anillo r %.1f-%.1f z %.1f..%.1f'%(ra.min(),ra.max(),za.min(),za.max()))
    def prof(s,th):
        th=np.asarray(th)%360; ra=np.interp(th,s.bins,s.ra); za=np.interp(th,s.bins,s.za)
        L=np.zeros_like(th,dtype=float); G=np.zeros_like(L)
        cm=np.array(s.comm)%360
        dc=np.min(np.abs((th[...,None]-cm+180)%360-180),axis=-1); S=smooth(dc/s.w)
        for (a0,a1,Lm,Gm) in s.leaf:
            m=((th-a0)%360)<=((a1-a0)%360)
            L=np.where(m,s.Lc+(Lm-s.Lc)*S,L); G=np.where(m,s.Gc+(Gm-s.Gc)*S,G)
        return ra,za,L,G
    def point(s,th,k):
        ra,za,L,G=s.prof(np.array(th,float)); zt=np.sqrt(L**2-G**2); a=np.deg2rad(th)
        rho=ra-G*k**1.3+s.belly*np.sin(np.pi*k); z=za-k*zt
        return s.c+rho*(np.cos(a)*s.e0+np.sin(a)*s.e1)+z*s.n
    def sdf(s,P,t0=1.15,t1=0.6):
        v=P-s.c; z=v@s.n; q=v-z[...,None]*s.n; rho=np.linalg.norm(q,axis=-1); th=np.degrees(np.arctan2(q@s.e1,q@s.e0))
        ra,za,L,G=s.prof(th); zeta=za-z; zt=np.sqrt(L**2-G**2)
        best=np.full(rho.shape,1e9)
        # anclaje en la pared
        for e in (2.0,1.0):
            d=np.hypot(rho-(ra+e),zeta)-t0; best=np.minimum(best,d)
        for k in np.linspace(0,1,44):
            d=np.hypot(rho-(ra-G*k**1.3+s.belly*np.sin(np.pi*k)),zeta-k*zt)-(t0+t1*k**5); best=np.minimum(best,d)
        return best

class Semilunar:
    """valvula sigmoidea cerrada: 3 cuspides en bolsillo con zona de coaptacion"""
    def __init__(s,c,a,e0,Rfun,Hlow=5.0,Htop=11.0,Hc=15.0,tb=0.85,tp=1.05):
        s.c=c; s.a=unit(a); s.e0=perp(e0,s.a); s.e1=np.cross(s.a,s.e0); s.Rfun=Rfun; s.Hlow=Hlow; s.Htop=Htop; s.Hc=Hc; s.tb=tb; s.tp=tp
    def hb(s,u,v):
        v=np.clip(v,0,1); return s.Hlow*(1-v**1.2*(1-u**2.5))+(s.Hc-s.Hlow)*v**6*u**3
    def sdf(s,P):
        v_=P-s.c; h=v_@s.a; q=v_-h[...,None]*s.a; rho=np.linalg.norm(q,axis=-1); th=np.degrees(np.arctan2(q@s.e1,q@s.e0))%360
        Rr=s.Rfun(th); D=(th%120)-60; u=np.abs(D)/60; v=rho/Rr
        hb=s.hb(u,v); e=0.02
        dv=(s.hb(u,v+e)-s.hb(u,np.maximum(v-e,0)))/(2*e)/Rr
        du=(s.hb(np.minimum(u+e,1),v)-s.hb(np.maximum(u-e,0),v))/(2*e)/np.maximum(rho*np.deg2rad(60),1.0)
        belly=np.abs(h-hb)/np.sqrt(1+dv**2+du**2)-s.tb
        dperp=rho*np.abs(np.sin(np.deg2rad(60-np.abs(D))))
        vc=np.clip(v,0,1)
        hlo=s.Hlow+(s.Hc-s.Hlow)*vc**6-0.6; hhi=s.Htop+(s.Hc-s.Htop)*vc
        plate=np.maximum.reduce([dperp-s.tp,hlo-h,h-hhi])
        nod=np.hypot(rho,h-(s.Hlow+s.Htop)/2-0.5)-1.7
        out=np.minimum.reduce([belly,plate,nod])
        return np.maximum(out,rho-(Rr+1.5))

class EllipseMV:
    """Mitral del modelo B: cada velo baja del anillo a una elipse ('boca de pez') situada en el plano del corte PSAX mitral."""
    def __init__(s,base,plane,a=12.5,b=4.8,ext=3.5,t=1.15,belly=1.6,shift=(0.0,0.0),hv=4.0,bpost=None,p=1.0):
        s_hv=hv; s_bant=b; s_bpost=b if bpost is None else bpost; s_p=p
        from scipy.spatial import cKDTree
        c,n=plane; n=unit(n)
        rc=np.mean([base.point(th,0.0) for th in range(0,360,3)],axis=0)
        s0=((c-rc)@n)/(EZ@n); O=rc+EZ*s0                     # centro: eje del anillo en el plano
        pc=[]
        for th in base.comm:
            p=base.point(th,0.0); p=p+EZ*(((c-p)@n)/(EZ@n)); pc.append(p)
        ex=unit(perp(pc[1]-pc[0],n)); ey=np.cross(n,ex)
        mid=(pc[0]+pc[1])/2; O=O+ex*((mid-O)@ex)              # centrar la elipse entre las comisuras
        ant=base.point(52.0,0.0)
        if (ant-O)@ey<0: ey=-ey                                # +ey = lado del velo anterior
        O=O+shift[0]*ex+shift[1]*ey
        c1,c2=[th%360 for th in base.comm]                    # c2 (-32) -> phi 0 ; anterior -> 90 ; c1 (136) -> 180 ; posterior -> 270
        # el comm[0]=136, comm[1]=-32; el velo anterior va de -32 a 136
        s.pts=[]
        for th in np.arange(0,360,0.75):
            da=(th-(-32))%360
            if da<=168: phi=da/168*180.0                       # anterior: -32..136 -> 0..180
            else: phi=180+(da-168)/192*180.0                   # posterior: 136..328 -> 180..360
            # signo: phi 0 en la comisura -32; queremos que el anterior quede en +ey
            pe=np.deg2rad(phi); sp=np.sin(pe); bb=s_bant if sp>0 else s_bpost
            T=O+a*np.cos(pe)*s._sx(pc,O,ex)+bb*np.sign(sp)*np.abs(sp)**s_p*ey
            A=base.point(th,0.0)
            hA=(A-T)@n; hv=min(s_hv,0.6*hA)                      # tramo final vertical (perpendicular al corte)
            M=T+n*hv
            for k in np.linspace(0,1,36):                        # anillo -> M, con algo de panza
                q=A+(M-A)*k; out=perp(q-O,n)
                if np.linalg.norm(out)>1e-6: q=q+belly*np.sin(np.pi*k)*unit(out)
                s.pts.append(q)
            for k in np.linspace(0,1,int((hv+ext)/0.3)+2):     # M -> por debajo del plano, recto
                s.pts.append(M-n*(hv+ext)*k)
        s.pts=np.array(s.pts); s.tree=cKDTree(s.pts); s.t=t; s.O=O; s.ex=ex; s.ey=ey; s.n=n; s.a=a; s.b=b
    @staticmethod
    def _sx(pc,O,ex):
        return ex if (pc[1]-O)@ex<0 else -ex                   # phi=0 en la comisura -32 (pc[1])
    def sdf(s,P):
        d,_=s.tree.query(P.reshape(-1,3),k=1,distance_upper_bound=12.0); d=np.minimum(d,12.0)
        return (d-s.t).reshape(P.shape[:-1])
