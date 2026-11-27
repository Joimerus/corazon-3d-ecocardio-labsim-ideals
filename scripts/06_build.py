import numpy as np, sys, json
from scipy import ndimage as ndi
sys.path.insert(0,'scripts'); from anat import *
MODEL=sys.argv[1]
L=np.load(C+'labels.npy'); ch=np.load(C+'chamber.npy'); wall=np.load(C+'wall.npy')
info={}
def inmask(m): return mask_sampler(m)
# ---------- 1. tronco pulmonar (en el plano GV)
cP=PV-((PV-C_GV)@N_GV)*N_GV; cP=cP+5.0*unit(cP-C_GV); aP=unit(perp(nP0,N_GV))
t1=rot(aP,N_GV,35); t2=rot(aP,N_GV,-35); bend=t1 if (t1@-U_GV)>(t2@-U_GV) else t2
p0=cP-12*aP; p1=cP+(14 if MODEL=='B' else 9)*aP; p2=p1+(20 if MODEL=='B' else 3)*bend
print('PV en pantalla GV: x %.1f y %.1f ; aP (%.2f,%.2f) bend (%.2f,%.2f)'%((cP-C_GV)@R_GV,(cP-C_GV)@U_GV,aP@R_GV,aP@U_GV,bend@R_GV,bend@U_GV))
sl,P=region((p0+p2)/2,45)
d=np.minimum(capsule(P,p0,p1,1.0,1.0),capsule(P,p1,p2,1.0,1.0))+1.0
chs=ch[sl]; Ls=L[sl]; ws=wall[sl]
prot=np.isin(Ls,[1,3,4,5,18,19,20,21,22,23,24])|np.isin(chs,[2,3,4,5])
lum=((d<11.5)&(((P-cP)@aP)>-13)|(capsule(P,cP,cP-12*nP0,10.5)<0))&~prot
lum&=~(capsule(P,p1,p2,0,0)>11.5)|(d<11.5)
endcap=(np.linalg.norm(P-p2,axis=-1)<11.5)&(((P-p2)@bend)>-0.0)   # extremo redondeado
wl=(d<14.2)&~lum&(chs==0)
chs[lum&(chs==0)]=6; ws[lum]=False; ws|=wl
ch[sl]=chs; wall[sl]=ws
info['PA']=dict(c=cP.tolist(),a=aP.tolist())
# ---------- 2. aorta toracica descendente
solid=wall|(ch>0); sm=inmask(solid)
if MODEL=='A':
    # arco centrado en el eje largo del VI, detras de la AI: corta en perpendicular (seccion redonda)
    # los tres semiplanos donde debe verse: A4C (az 180), eje largo (az 232) y A2C (az 296)
    zD=((MV-APEX)@EZ)+14.0
    azs=np.arange(160.0,316.1,2.0); rr=np.arange(0,130,0.5); Rm=[]; F0=[]
    for az in azs:
        far=0.0
        for dz in (-12,-6,0,6,12):
            m=sm(APEX[None]+EZ*(zD+dz)+rr[:,None]*edir(az)[None]); i=np.where(m)[0]
            if len(i): far=max(far,rr[i[-1]])
            if dz==0: F0.append(rr[i[-1]] if len(i) else 0.0)
        Rm.append(far)
    Rm=np.array(Rm); Rm=np.maximum.reduce([np.roll(Rm,s) for s in range(-3,4)]); Rm[:3]=Rm[3]; Rm[-3:]=Rm[-4]
    Rm=np.convolve(np.r_[[Rm[0]]*7,Rm,[Rm[-1]]*7],np.ones(15)/15,'valid')
    # radio por tramos con pendiente nula en los tres planos (cruce perpendicular = seccion redonda)
    nodes=np.array([164.0,180.0,232.0,296.0,312.0])
    Rn=np.array([Rm[np.abs(azs-a)<=8].max() for a in nodes])+1.0+12.0
    Rn[0]=Rn[1]; Rn[-1]=Rn[-2]
    def Rof(az):
        az=np.clip(az,nodes[0],nodes[-1]); i=np.clip(np.searchsorted(nodes,az)-1,0,len(nodes)-2)
        t=(az-nodes[i])/(nodes[i+1]-nodes[i]); s=t*t*(3-2*t); return Rn[i]+(Rn[i+1]-Rn[i])*s
    RD=np.array([Rof(a) for a in azs]); print('  radios en los planos',dict(zip(nodes.astype(int).tolist(),Rn.round(1).tolist())))
    path=lambda az: APEX+EZ*zD+edir(az)*Rof(az)
    print('DAo arco: radio %.0f-%.0f mm, z %.0f'%(RD.min(),RD.max(),zD))
    def polyline_dist(a0,a1,step=2.0):
        D=np.full(SHAPE,1e3,np.float32); A=np.arange(a0,a1+1e-6,step)
        for x,y in zip(A[:-1],A[1:]):
            p,q=path(x),path(y); sl,P=region((p+q)/2,np.linalg.norm(q-p)/2+14)
            D[sl]=np.minimum(D[sl],capsule(P,p,q,0.0))
        return D
    dO=polyline_dist(164.0,312.0); dL=polyline_dist(170.0,306.0)
    # puente de tejido continuo (aleta de 6 mm) desde el tubo hasta la pared auricular
    F0=np.array(F0); dF=np.full(SHAPE,1e3,np.float32)
    for az in np.arange(166.0,310.1,2.0):
        p=path(az); q=APEX+EZ*zD+edir(az)*(np.interp(az,azs,F0)-3.0)
        sl,P=region((p+q)/2,np.abs(p-q)/2+5); dF[sl]=np.minimum(dF[sl],capsule(P,p,q,0.0))
    free=(ch==0)&~wall
    lum=(dL<9.5)&free; ch[lum]=7; wall|=((dO<12.0)|(dF<3.0))&free&~lum
    del dF
    near=dO<18.0; idx=np.argwhere(near); lo=idx.min(0); hi=idx.max(0)+1; sl=tuple(slice(lo[i],hi[i]) for i in range(3))
    s_=wall[sl]|(ch[sl]>0)
    heart=solid[sl]; dh=ndi.distance_transform_edt(~heart,sampling=H)     # solo se rellena el hueco entre tubo y corazon
    dil=ndi.distance_transform_edt(~s_,sampling=H)<=3.5; clo=ndi.distance_transform_edt(dil,sampling=H)>3.5
    wall[sl]|=clo&~s_&near[sl]&(dh<6.0)
    del dO,dL,near,dh
    info['DAo']=dict(z=zD,az=[164,312])
else:
    dax=N_GV; o=C_GV+(COM['LA']-C_GV)-((COM['LA']-C_GV)@N_GV)*N_GV; back=-U_GV
    rout=march(sm,o,back,rmax=90)
    cD=o+back*(rout+0.5+12.0)
    a_=cD-14*dax; b_=cD+14*dax
    sl,P=region(cD,30)
    d=capsule(P,a_,b_,0.0)
    chs=ch[sl]; ws=wall[sl]
    free=(chs==0)&~ws
    lum=(capsule(P,cD-11.5*dax,cD+11.5*dax,0.0)<9.5)&free
    chs[lum]=7; ws|=(d<12.0)&free&~lum
    ch[sl]=chs; wall[sl]=ws
    sl,P=region(cD,40); s_=wall[sl]|(ch[sl]>0)
    dil=ndi.distance_transform_edt(~s_,sampling=H)<=3.5; clo=ndi.distance_transform_edt(dil,sampling=H)>3.5
    wall[sl]|=clo&~s_
    info['DAo']=cD.tolist(); print('DAo centro',cD.round(1),'rout',rout)
blood=ch>0; wall&=~blood
# ---------- 3. campo de pared
def sfield(m,sig=1.0):
    f=(ndi.distance_transform_edt(~m,sampling=H)-ndi.distance_transform_edt(m,sampling=H)).astype(np.float32)
    return ndi.gaussian_filter(np.clip(f,-4,4),sig)
phiW=sfield(wall)
def add(sl,sdf):
    phiW[sl]=np.minimum(phiW[sl],sdf.astype(np.float32))
def add_smooth(sl,sdf,k=3.5):
    a=phiW[sl]; bb=sdf.astype(np.float32); h=np.clip(0.5+0.5*(bb-a)/k,0,1)
    phiW[sl]=(bb*(1-h)+a*h-k*h*(1-h)).astype(np.float32)
def papilar(axis_pt,d_in,rwall,z0,z1,r0,r1,lean,n=9,k=3.5):
    """musculo papilar: cono con base ancha fundida en la pared y punta libre redondeada.
    axis_pt(z)=punto del eje del VI/VD a la altura z; d_in=direccion hacia la cavidad (desde la pared);
    rwall(z)=distancia desde axis_pt(z) hasta el endocardio en sentido -d_in"""
    T=np.linspace(0,1,n); C=[];Rr=[]
    for t in T:
        z=z0+(z1-z0)*t; r=r0+(r1-r0)*t**0.8; s=0.35*r+lean*t**2
        C.append(axis_pt(z)-d_in*(rwall(z)-s)); Rr.append(r)
    lo=np.min(C,0)-r0-6; hi=np.max(C,0)+r0+6; sl,P=region((lo+hi)/2,(hi-lo)/2)
    D=np.full(P.shape[:-1],1e3,np.float32)
    for i in range(n-1): D=np.minimum(D,capsule(P,C[i],C[i+1],Rr[i],Rr[i+1]))
    add_smooth(sl,D,k)
    tdir=unit(C[-1]-C[-2]); return C[-1]+tdir*Rr[-1]*0.6
# ---------- 4. mitral
if MODEL=='B':   # boca de pez en lente (esquema de libro) justo en el plano del PSAX mitral
    mvg=AVValve(MV,EZ,E0,L==7,leaf=[(-32,136,25.0,-3.8),(136,328,17.5,-5.3)],comm=[136,-32],Gc=0.0,w=24.0,name='MV')
    mv=EllipseMV(mvg,PL_B['MV'],a=16.0,b=7.5,bpost=6.0,p=1.6)
else:
    mv=AVValve(MV,EZ,E0,L==7,leaf=[(-23,127,22.0,6.5),(127,337,13.0,5.0)],comm=[127,-23],Gc=2.5,name='MV')
sl,P=region(MV-EZ*10,38); sdm=mv.sdf(P)
if MODEL=='B':   # que el velo no pase a la rodaja B3 (quedaria un anillo suelto)
    cm,nm_=PL_B['MV']; sdm=np.maximum(sdm,-((P-cm)@nm_)-0.05)
add(sl,sdm)
# ---------- 5. tricuspide
e0T=perp(MV-TV,nT); e1T=np.cross(nT,e0T); angAV=np.degrees(np.arctan2((AV-TV)@e1T,(AV-TV)@e0T)); print('TV: angulo hacia Ao %.0f'%angAV)
class TVv(AVValve): pass
tv=AVValve.__new__(AVValve)
if angAV<0:
    # espejo: se usa normal invertida para que el lado aortico quede en angulos positivos
    AVValve.__init__(tv,TV,-nT,e0T,L==8,leaf=[(300,55,15.0,7.5),(55,215,22.0,9.0),(215,300,17.0,7.0)],comm=[55,215,300],name='TV')
    tv.n=-tv.n; tv.za=-tv.za   # volver a normal auricular conservando el sentido de giro
    tv.e1=-np.cross(tv.n,tv.e0)
else:
    AVValve.__init__(tv,TV,nT,e0T,L==8,leaf=[(300,55,15.0,7.5),(55,215,22.0,9.0),(215,300,17.0,7.0)],comm=[55,215,300],name='TV')
sl,P=region(TV-nT*8,36); sd=tv.sdf(P)
if MODEL=='B':
    cm,nm_=PL_B['MV']; sd=np.maximum(sd,3.5-(P-cm)@nm_)
add(sl,sd)
# ---------- 6. aortica y pulmonar
lumAo=inmask((ch==5)|(ch==2))
def Rfun_from(mask_fn,c,a,e0,hs):
    e0=perp(e0,a); e1=np.cross(a,e0); bins=np.arange(0,360,5.0); rr=[]
    for b in bins:
        dd=np.cos(np.deg2rad(b))*e0+np.sin(np.deg2rad(b))*e1
        rr.append(np.median([march(mask_fn,c+a*h,dd,rmax=30) for h in hs]))
    rr=np.array(rr); k=np.ones(3)/3; rr=np.convolve(np.r_[rr[-1:],rr,rr[:1]],k,'valid'); bb=np.r_[bins,360.]; rr=np.r_[rr,rr[0]]
    print('  radio luz %.1f-%.1f'%(rr.min(),rr.max()))
    return lambda th: np.interp(th%360,bb,rr)
RA=Rfun_from(lumAo,AV,nA,-U_GV,[3,6,9,12])
e0a=perp(-U_GV,nA); e1a=np.cross(nA,e0a); pa_=perp(edir(AZ['PLAX']),nA); th_ant=np.degrees(np.arctan2(pa_@e1a,pa_@e0a))%360
e0a=rot(e0a,nA,th_ant-150); print('valvula aortica: giro %.0f grados'%(th_ant-150))
RA=Rfun_from(lumAo,AV,nA,e0a,[3,6,9,12])
av=Semilunar(AV,nA,e0a,RA,Hlow=7.5,Htop=12.5,Hc=16.0)
sl,P=region(AV+nA*8,26); add(sl,av.sdf(P))
eP=perp(np.cross(aP,N_GV),aP)       # comisura hacia fuera del plano -> el plano GV corta una cuspide por el centro
pv=Semilunar(cP,aP,rot(np.cross(N_GV,aP),aP,-150),lambda th: 11.5+0*th,Hlow=7.0,Htop=11.5,Hc=14.0)
sl,P=region(cP+aP*6,22); add(sl,pv.sdf(P))
# ---------- 7. papilares del VI (conos anatomicos fundidos en la pared)
lv=inmask(ch==2)
def rendo(az,z): return march(lv,APEX+EZ*z,edir(az),rmax=60)
PMs={}
for nm,az in ([('AL',180.0),('PM',296.0)] if MODEL=='A' else [('AL',166.0),('PM',302.0)]):
    tip=papilar(lambda z: APEX+EZ*z, -edir(az), lambda z,az=az: rendo(az,z), 26.0, 48.0, 6.8, 3.2, 7.0)
    PMs[nm]=tip
info['PM']={k:v.tolist() for k,v in PMs.items()}
# ---------- 8. solo modelo A: cuerdas en los planos, papilar y banda moderadora del VD
if MODEL=='A':
    rc=0.8
    def chord(a,b):
        sl,P=region((a+b)/2,np.abs(a-b)/2+4); add(sl,capsule(P,a,b,rc))
    for nm,az in [('AL',180.0),('PM',296.0)]:
        tip=PMs[nm]
        for a2,k in [(az,1.0),(az,0.72),(az+180,1.0),(az+180,0.8)]:
            chord(tip,mv.point(a2,k))
    # PLAX: papilar pequeno en la pared inferolateral con cuerdas a ambos velos
    az=AZ['PLAX']+180
    h0=papilar(lambda z: APEX+EZ*z, -edir(az), lambda z: rendo(az,z), 28.0, 47.0, 5.0, 2.8, 5.0)
    for a2,k in [(az,1.0),(az,0.72),(az+180,1.0),(az+180,0.82)]: chord(h0,mv.point(a2,k))
    # VD en el plano A4C
    rvm=inmask(ch==1); d0=edir(AZ['A4C'])
    def rv_int(z):
        rr=np.arange(0,95,0.25); m=rvm(APEX[None]+EZ*z+rr[:,None]*d0[None]); i=np.where(m)[0]; return (rr[i[0]],rr[i[-1]]) if len(i) else (None,None)
    s1,f1=rv_int(28); s2,f2=rv_int(40)
    tipR=papilar(lambda z: APEX+EZ*z, -d0, lambda z: rv_int(z)[1], 22.0, 40.0, 5.2, 2.8, 6.0)
    zb=25.0; pb=APEX+EZ*zb+d0*(rv_int(zb)[1]-3.0)        # base del papilar anterior
    s3,f3=rv_int(15); mb0=APEX+EZ*15+d0*(s3-0.5)
    sl,P=region((mb0+pb)/2,np.abs(mb0-pb)/2+6); add_smooth(sl,capsule(P,mb0,pb,1.9,1.6),2.0)
    n4=edir(AZ['A4C']+90)
    def inplane(th0):      # angulo local de la tricuspide cuyo velo cae en el plano A4C
        ths=np.arange(th0-40,th0+40.5,0.5); dd=[abs((tv.point(t,0.6)-APEX)@n4) for t in ths]; return float(ths[int(np.argmin(dd))])
    thA=inplane(180.0); thS=inplane(0.0); print('TV en plano A4C: anterior %.1f, septal %.1f'%(thA,thS))
    for th,k in [(thA,1.0),(thA,0.75)]: chord(tipR,tv.point(th,k))
    ts=tv.point(thS,1.0); ts=ts-((ts-APEX)@n4)*n4; zt=(ts-APEX)@EZ; s5,f5=rv_int(zt-9)
    chord(ts,APEX+EZ*(zt-9)+d0*(s5-0.5))
    info['rv']=dict(s=[s1,s2],f=[f1,f2])
# ---------- 9. solido y guardado
solid=wall|blood|(phiW<0)
solid=ndi.binary_fill_holes(solid)
phiS=sfield(solid)
np.save(C+'phiW_%s.npy'%MODEL,phiW); np.save(C+'phiS_%s.npy'%MODEL,phiS); np.save(C+'ch_%s.npy'%MODEL,ch)
json.dump(info,open(C+'info_%s.json'%MODEL,'w'))
print('solido %.0f ml, blanco %.0f ml'%((phiS<0).sum()*H**3/1000,((phiW<0)&(phiS<0)).sum()*H**3/1000))
