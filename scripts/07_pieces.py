"""Despiece exacto, capa negra bajo las caras vistas, alojamientos de imanes. Salida: cache/pieces_<M>.pkl + STL en marco de impresion."""
import numpy as np, sys, json, pickle, os
from scipy import ndimage as ndi
from skimage import measure
import manifold3d as m3
sys.path.insert(0,'scripts'); from anat import *
MODEL=sys.argv[1]; OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True)
T_BLACK=2.4; CLR=0.08; R_MAG=3.15; D_SEEN=4.0; D_HID=2.2; D_FLUSH=3.1
phiW=np.load(C+'phiW_%s.npy'%MODEL); phiS=np.load(C+'phiS_%s.npy'%MODEL); CH=np.load(C+'ch_%s.npy'%MODEL)
def mc(phi):
    idx=np.argwhere(phi<0); lo=np.maximum(idx.min(0)-2,0); hi=np.minimum(idx.max(0)+3,phi.shape)
    v,f,_,_=measure.marching_cubes(phi[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]],level=0.0,spacing=(H,H,H))
    v=v+ORG+H*(lo+0.5)
    M=m3.Manifold(m3.Mesh(vert_properties=v.astype(np.float32),tri_verts=f.astype(np.uint32)))
    if M.volume()<0: M=m3.Manifold(m3.Mesh(vert_properties=v.astype(np.float32),tri_verts=f[:,::-1].astype(np.uint32)))
    assert M.status()==m3.Error.NoError and M.volume()>0, M.status()
    return M
SOL=mc(phiS); print('solido %.0f ml, %d tri'%(SOL.volume()/1000,SOL.num_tri()))
phiB=np.maximum(phiS+1.0,-phiW); BLD=mc(phiB); print('sangre %.0f ml, %d tri'%(BLD.volume()/1000,BLD.num_tri()))
def trim(M,n,c,off=0.0):      # conserva el lado (p-c).n >= off
    n=unit(n); return M.trim_by_plane((float(n[0]),float(n[1]),float(n[2])),float(c@n+off))
# ---------------- definicion de piezas: lista de semiespacios (c,n) con n hacia dentro de la pieza
PIECES={}; SEEN={}; BASE={}     # SEEN[p]=(c,out) cara vista ; BASE[p]=(c,out) cara que apoya en la placa
IFACES=[]                       # (nombre, c, n, piezaA(lado +n), piezaB(lado -n), pieza_vista o None, extra)
if MODEL=='A':
    B_=[0.0,26.0,52.0,116.0,180.0,232.0,296.0,360.0]; names=['A%d'%i for i in range(1,8)]
    seen_az={'A1':0.0,'A2':52.0,'A3':116.0,'A4':180.0,'A6':232.0,'A7':296.0}
    for i,nm in enumerate(names):
        a0,a1=B_[i],B_[i+1]
        PIECES[nm]=[(APEX,edir(a0+90)),(APEX,edir(a1-90))]
        if nm in seen_az:
            a=seen_az[nm]; out=edir(a-90) if a==a0 else edir(a+90); SEEN[nm]=(APEX,out); BASE[nm]=SEEN[nm]
    BASE['A5']=(APEX,edir(180.0-90))
    for i,a in enumerate(B_[:-1]):
        pa=names[i]; pb=names[i-1]      # pa en el lado +edir(a+90), pb en el lado -
        sn=[p for p in (pa,pb) if p in seen_az and seen_az[p]==a]
        IFACES.append(dict(name='az%03d'%a,c=APEX,n=edir(a+90),pos=pa,neg=pb,seen=sn[0] if sn else None,az=a))
else:
    G=PL_B['GV']; Mv=PL_B['MV']; Pm=PL_B['PM']; Ap=PL_B['AP']; neg=lambda p:(p[0],-p[1])
    PIECES={'B1':[G],'B2':[neg(G),Mv],'B3':[neg(G),neg(Mv),Pm],'B4':[neg(G),neg(Pm),Ap],'B5':[neg(G),neg(Ap)]}
    SEEN={'B1':(G[0],-G[1]),'B2':(Mv[0],-Mv[1]),'B3':(Pm[0],-Pm[1]),'B4':(Ap[0],-Ap[1])}
    BASE=dict(SEEN); BASE['B5']=(Ap[0],Ap[1])
    IFACES=[dict(name='GV',c=G[0],n=G[1],pos='B1',neg='B2',seen='B1'),dict(name='MV',c=Mv[0],n=Mv[1],pos='B2',neg='B3',seen='B2'),
            dict(name='PM',c=Pm[0],n=Pm[1],pos='B3',neg='B4',seen='B3'),dict(name='AP',c=Ap[0],n=Ap[1],pos='B4',neg='B5',seen='B4')]
def inside(nm,P,margin):
    ok=np.ones(P.shape[:-1],bool)
    for c,n in PIECES[nm]: ok&=((P-c)@n)>=margin
    return ok
def samp(vol,P): 
    I=w2i(P); return ndi.map_coordinates(vol,[I[...,0],I[...,1],I[...,2]],order=1,mode='nearest')
# ---------------- posiciones de imanes
MAG=[]
for f in IFACES:
    n=unit(f['n']); a=perp(EZ if abs(n@EZ)<0.9 else E0,n); b=np.cross(n,a)
    ss=np.arange(-95,95.01,0.5); S,Tt=np.meshgrid(ss,ss,indexing='ij'); P0=f['c']+S[...,None]*a+Tt[...,None]*b
    ok=np.ones(S.shape,bool)
    for side,nm in ((+1,f['pos']),(-1,f['neg'])):
        for k in (0.4,2.5,5.0):
            P=P0+side*k*n; ok&=(samp(phiS,P)<-2.0)&inside(nm,P,min(k,1.5)-0.39)
    rho_ok=np.ones(S.shape,bool)
    if MODEL=='A': rho_ok=((P0-APEX)@edir(f['az']))>=(18.0 if f['az'] in (0.0,26.0,52.0) else 8.5)
    if f['seen']:
        side=+1 if f['seen']==f['pos'] else -1
        bl=np.ones(S.shape,bool)
        for k in (0.2,1.2,2.3): bl&=samp(phiW,P0+side*k*n)>0.4
        if f['name'] in ('MV','PM'):      # nada de imanes dentro del VI en estos cortes (se confundirian con la mitral o los papilares)
            I=np.round(w2i(P0)).astype(int); inb=((I>=0)&(I<np.array(CH.shape))).all(-1); I=np.clip(I,0,np.array(CH.shape)-1); bl&=inb&(CH[I[...,0],I[...,1],I[...,2]]==1)
        I=np.round(w2i(P0)).astype(int); I=np.clip(I,0,np.array(CH.shape)-1); bl&=CH[I[...,0],I[...,1],I[...,2]]!=7   # nunca dentro de la aorta descendente
        free=ndi.distance_transform_edt(bl,sampling=0.5); thr=R_MAG+1.8
        wh=np.ones(S.shape,bool)
        for k in (0.2,1.2,2.3): wh&=samp(phiW,P0+side*k*n)<-0.4
        wedt=ndi.distance_transform_edt(wh,sampling=0.5)
    else:
        free=ndi.distance_transform_edt(ok,sampling=0.5); thr=R_MAG+3.0; wedt=free
    edge=ndi.distance_transform_edt(ok,sampling=0.5)
    ok&=rho_ok
    for g in MAG: ok&=np.linalg.norm(P0-g['p'],axis=-1)>=14.0
    cand=ok&(free>=thr)&(edge>=R_MAG+2.5)
    TIERS=[R_MAG+5.0,R_MAG+3.5,R_MAG+2.6]
    nmag=3 if f['name']=='GV' else 2
    def pick(cand):
        cp=P0[cand]; pts=[]
        if len(cp)==0: return [],0
        cen=cp.mean(0); pts.append(cp[np.argmax(np.linalg.norm(cp-cen,axis=1))])
        while len(pts)<nmag:
            dmin=np.min([np.linalg.norm(cp-q,axis=1) for q in pts],axis=0); pts.append(cp[np.argmax(dmin)])
        return pts,min(np.linalg.norm(pts[i]-pts[j]) for i in range(len(pts)) for j in range(i))
    pts,sep=pick(cand); ci=np.argwhere(cand)
    if f['seen']:
        for tt in TIERS:
            c2=ok&(free>=tt)&(edge>=R_MAG+2.5); p2,s2=pick(c2)
            if len(p2) and s2>=max(40.0,0.6*sep): pts,sep,cand=p2,s2,c2; print('   holgura a estructuras %.1f mm'%(tt-R_MAG)); break
    if sep<35 and f['seen']:
        rel=ok&(free>=R_MAG+0.9)&(edge>=R_MAG+2.5); p3,s3=pick(rel)
        if len(p3) and s3>=35: pts,sep=p3,s3; print('   %s: imanes en sangre con margen reducido (0,75 mm)'%f['name'])
    if sep<35:
        # poco sitio en la sangre: primer iman en sangre (si hay) y el resto donde haya solido grueso
        wide=ok&(edge>=R_MAG+2.5)&((free>=thr)|(wedt>=R_MAG+1.2)); p2,s2=pick(wide)
        if len(pts) and len(P0[wide]):
            cp=P0[wide]; pts=pts[:1]
            while len(pts)<nmag:
                dmin=np.min([np.linalg.norm(cp-q,axis=1) for q in pts],axis=0); pts.append(cp[np.argmax(dmin)])
            sep=min(np.linalg.norm(pts[i]-pts[j]) for i in range(len(pts)) for j in range(i))
        else: pts,sep=p2,s2
        print('  aviso: algun iman fuera de la sangre en',f['name'])
    if len(pts)==0: print('SIN SITIO PARA IMANES en',f['name']); continue
    print('interfaz',f['name'],f['pos'],'|',f['neg'],'vista:',f['seen'],'candidatos',len(ci),'separacion min %.0f mm'%sep)
    for q in pts: MAG.append(dict(iface=f['name'],p=q,n=n,pos=f['pos'],neg=f['neg'],seen=f['seen']))
def cyl(p,d,depth,r=R_MAG):
    d=unit(d); x=perp(EZ if abs(d@EZ)<0.9 else E0,d); y=np.cross(d,x)
    Cy=m3.Manifold.cylinder(depth+0.6,r,r,48)
    Tm=np.zeros((3,4)); Tm[:,0]=x; Tm[:,1]=y; Tm[:,2]=d; Tm[:,3]=p-0.6*d
    return Cy.transform(Tm)
# ---------------- piezas
res={}
for nm,planes in PIECES.items():
    Pc=SOL; Bk=None
    for c,n in planes: Pc=trim(Pc,n,c,CLR)
    Bx=None
    if nm in SEEN:
        c,out=SEEN[nm]; Bx=BLD
        for c2,n2 in planes: Bx=trim(Bx,n2,c2,CLR-0.05)
        Bx=trim(Bx,out,c,-CLR-T_BLACK)
        parts=[p for p in Bx.decompose() if abs(p.volume())>=1.5]; Bx=m3.Manifold.compose(parts)   # fuera motas
        Bk=Bx^Pc
    holes=[]
    for mg in MAG:
        if nm not in (mg['pos'],mg['neg']): continue
        side=+1 if nm==mg['pos'] else -1
        depth=D_FLUSH if mg['seen'] is None else (D_SEEN if mg['seen']==nm else D_HID)
        holes.append(cyl(mg['p']+side*CLR*mg['n'],side*mg['n'],depth))
    if holes:
        Hh=m3.Manifold.batch_boolean(holes,m3.OpType.Add); Pc=Pc-Hh
        if Bk is not None: Bk=Bk-Hh
    Wh=Pc-Bx if Bx is not None else Pc
    Wh=Wh.simplify(0.02); 
    if Bk is not None: Bk=Bk.simplify(0.02)
    # limpieza: fuera cascarones diminutos
    def clean(M,vmin):
        parts=[p for p in M.decompose() if abs(p.volume())>=vmin]; drop=len(M.decompose())-len(parts)
        return (m3.Manifold.compose(parts) if parts else M),len(parts),drop
    Wh,nw,dw=clean(Wh,30.0)
    nb=db=0
    if Bk is not None: Bk,nb,db=clean(Bk,0.3)
    res[nm]=dict(white=Wh,black=Bk)
    print(nm,'blanco %.0f ml (%d cuerpos, %d descartados, %d tri)'%(Wh.volume()/1000,nw,dw,Wh.num_tri()),'| negro %.1f ml (%d cuerpos, %d descartados)'%((Bk.volume()/1000 if Bk is not None else 0),nb,db),'| imanes',len(holes))
# ---------------- exportar
def to_np(M): me=M.to_mesh(); return np.asarray(me.vert_properties)[:,:3].astype(np.float64),np.asarray(me.tri_verts)
def write_stl(fn,v,f):
    tri=v[f]; nrm=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); l=np.linalg.norm(nrm,axis=1,keepdims=True); nrm=nrm/np.maximum(l,1e-12)
    rec=np.zeros(len(f),dtype=[('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]); rec['n']=nrm; rec['v']=tri
    with open(fn,'wb') as fh: fh.write(b'MCE-IDEALS corazon eco v4'.ljust(80,b' ')); fh.write(np.uint32(len(f)).tobytes()); fh.write(rec.tobytes())
dump={}
for nm,d in res.items():
    c,out=BASE[nm]; out=unit(out); z=-out; x=perp(EZ if abs(z@EZ)<0.9 else E0,z); y=np.cross(z,x); Rm=np.stack([x,y,z])   # filas
    vw,fw=to_np(d['white']); pw=(vw-c)@Rm.T
    zmin=pw[:,2].min(); cxy=(pw[:,:2].min(0)+pw[:,:2].max(0))/2; shift=np.array([cxy[0],cxy[1],zmin])
    pw=pw-shift; write_stl('%s/%s_blanco.stl'%(OUT,nm),pw,fw)
    e=dict(white=(vw,fw),white_print=(pw,fw),R=Rm,c=c,shift=shift,size=pw.max(0)-pw.min(0),vol_w=d['white'].volume())
    if d['black'] is not None:
        vb,fb=to_np(d['black']); pb=(vb-c)@Rm.T-shift; write_stl('%s/%s_negro.stl'%(OUT,nm),pb,fb); e['black']=(vb,fb); e['black_print']=(pb,fb); e['vol_b']=d['black'].volume()
        print(nm,'z min negro %.2f  z max negro %.2f'%(pb[:,2].min(),pb[:,2].max()),'tam',e['size'].round(0))
    else: print(nm,'tam',e['size'].round(0))
    dump[nm]=e
pickle.dump(dict(pieces=dump,mag=MAG,ifaces=IFACES),open(C+'pieces_%s.pkl'%MODEL,'wb'))
print('imanes modelo',MODEL,':',2*len(MAG))
