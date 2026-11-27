"""Sello LabSim-IDEALS: QR + logos incrustados en negro, enrasados, en la cara de cama de A5 y B5.
Uso: python3 11_sellos.py <dir_stl_entrada> <dir_stl_salida> <dir_logos> <url>
El dibujo se coloca en espejo para que se lea bien mirando la cara desde fuera."""
import sys, os, numpy as np, trimesh, segno, cv2, json
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import Polygon, MultiPolygon, box
from shapely.ops import unary_union
from shapely import affinity
from shapely.prepared import prep
IN,OUT,LOGOS,URL=sys.argv[1:5]; os.makedirs(OUT,exist_ok=True)
QRMAX=24.4  # el QR no pasa de ~24 mm: deja sitio a los logos
QRECC='l'    # correccion L: con esta URL da 29x29 modulos de 0,83 mm (con M serian 33x33 de 0,73 mm)
DEPTH=0.8        # mm de negro (4 capas de 0,2)
MINSTROKE=0.5    # trazo negro minimo imprimible (boquilla 0,4)
EDGE=2.0; MAGCLR=1.5  # margen al borde de la cara y a los alojamientos de imanes
PXMM=24          # resolucion de rasterizado

def bitmap_polys(mask, px_per_mm):
    """mascara booleana (filas=v hacia abajo) -> MultiPolygon en mm (v hacia arriba), origen abajo-izq."""
    m=(mask.astype(np.uint8)*255)
    cs,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE)
    H=mask.shape[0]; polys=[]
    if h is None: return MultiPolygon()
    h=h[0]
    def tomm(c): c=c[:,0,:].astype(float); return np.c_[c[:,0]/px_per_mm,(H-c[:,1])/px_per_mm]
    for i,c in enumerate(cs):
        if h[i][3]==-1 and len(c)>=3:
            holes=[]; k=h[i][2]
            while k!=-1:
                if len(cs[k])>=3: holes.append(tomm(cs[k]))
                k=h[k][0]
            polys.append(Polygon(tomm(c),holes).buffer(0))
    return unary_union(polys)

def logo_geom(path, width_mm, band=0):
    im=Image.open(path).convert('RGBA'); bg=Image.new('RGBA',im.size,(255,255,255,255)); bg.alpha_composite(im)
    a=np.array(bg.convert('L'))<128
    rows=np.where(a.any(1))[0]; # bandas de tinta; band 0 = logotipo, sin la letra pequena
    br=[]; s=rows[0]; p=rows[0]
    for r in rows[1:]:
        if r!=p+1: br.append((s,p+1)); s=r
        p=r
    br.append((s,p+1)); r0,r1=br[band]
    a=a[r0:r1]; cols=np.where(a.any(0))[0]; a=a[:,cols[0]:cols[-1]+1]
    scale=width_mm*PXMM/a.shape[1]
    big=cv2.resize(a.astype(np.uint8)*255,(int(a.shape[1]*scale),int(a.shape[0]*scale)),interpolation=cv2.INTER_AREA)>127
    # engrosar trazos finos (p.ej. el contorno de "ls" de IDEALS) hasta MINSTROKE sin tocar los gruesos
    r=max(1,int(round(MINSTROKE*PXMM/2)))
    K=lambda d: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*d+1,2*d+1))
    u=big.astype(np.uint8)
    opened=cv2.morphologyEx(u,cv2.MORPH_OPEN,K(r))                 # lo que sobrevive es trazo grueso
    thin=big & (cv2.dilate(opened,K(r+3))==0)                      # trazo fino lejos de cualquier trazo grueso
    grown=cv2.dilate(thin.astype(np.uint8),K(r))>0
    big=big|grown
    g=bitmap_polys(big,PXMM).simplify(0.03)
    return g

def qr_geom(url, size_mm):
    q=segno.make(url.upper(),error=QRECC,micro=False); M=np.array(q.matrix,dtype=bool); n=M.shape[0]; s=size_mm/n
    sq=[box(j*s,(n-1-i)*s,(j+1)*s,(n-i)*s) for i in range(n) for j in range(n) if M[i,j]]
    return unary_union(sq), n, s

def text_geom(txt, height_mm):
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',200)
    l,t,r,b=f.getbbox(txt); im=Image.new('L',(r-l+20,b-t+20),0); ImageDraw.Draw(im).text((10-l,10-t),txt,font=f,fill=255)
    a=np.array(im)>127; rows=np.where(a.any(1))[0]; cols=np.where(a.any(0))[0]; a=a[rows[0]:rows[-1]+1,cols[0]:cols[-1]+1]
    sc=height_mm*PXMM/a.shape[0]; big=cv2.resize(a.astype(np.uint8)*255,(int(a.shape[1]*sc),int(a.shape[0]*sc)),interpolation=cv2.INTER_AREA)>127
    return bitmap_polys(big,PXMM).simplify(0.03)

def norm(g):
    x0,y0,_,_=g.bounds; return affinity.translate(g,-x0,-y0)
def wh(g): x0,y0,x1,y1=g.bounds; return x1-x0,y1-y0

def build_block(Q, template, url, with_text):
    """Devuelve (geometria negra, rectangulos de reserva) en mm para un QR de lado Q."""
    qr,n,s=qr_geom(url,Q); qz=2*s  # zona blanca alrededor del QR
    gap=0.12*Q
    items=[]
    if template=='col':     # logo IDEALS / QR / logo LabSim (/ texto)
        W=Q*1.25
        li=norm(logo_geom(LOGOS+'/IDEALS.png',W)); ll=norm(logo_geom(LOGOS+'/LabSim.png',W*0.9))
        y=0; parts=[]
        if with_text:
            t=norm(text_geom('CC BY-NC-SA 4.0',0.11*Q)); tw,th=wh(t)
            parts.append(affinity.translate(t,(W-tw)/2,y)); y+=th+gap
        lw,lh=wh(ll); parts.append(affinity.translate(ll,(W-lw)/2,y)); y+=lh+gap+qz
        parts.append(affinity.translate(qr,(W-Q)/2,y)); y+=Q+qz+gap
        iw,ih=wh(li); parts.append(affinity.translate(li,(W-iw)/2,y)); y+=ih
        g=unary_union(parts); return g,box(0,0,max(W,Q+2*qz),y)
    if template=='row':     # QR a la izquierda; a la derecha IDEALS / LabSim (/ texto)
        W=Q*1.55
        li=norm(logo_geom(LOGOS+'/IDEALS.png',W)); ll=norm(logo_geom(LOGOS+'/LabSim.png',W*0.9))
        parts=[affinity.translate(qr,qz,qz)]; x=Q+2*qz+gap
        iw,ih=wh(li); lw,lh=wh(ll)
        col=[li,ll]; hs=[ih,lh]
        if with_text:
            t=norm(text_geom('CC BY-NC-SA 4.0',0.11*Q)); col.append(t); hs.append(wh(t)[1])
        total=sum(hs)+gap*(len(hs)-1); y=(Q+2*qz-total)/2 if total<Q+2*qz else 0
        H=max(Q+2*qz,total)
        for gg,hh in zip(col[::-1],hs[::-1]):
            ww=wh(gg)[0]; parts.append(affinity.translate(gg,x+(W-ww)/2,y)); y+=hh+gap
        return unary_union(parts),box(0,0,x+W,H)

def bed_face(mesh):
    z0=mesh.bounds[0,2]
    sec=mesh.section(plane_origin=[0,0,z0+0.05],plane_normal=[0,0,1])
    p2,_=sec.to_2D(to_2D=np.eye(4)); 
    region=unary_union(list(p2.polygons_full))
    return region,z0

def fit(region, blockrect, angles):
    """Mayor escala ya fijada: busca angulo y posicion donde el rectangulo cabe en region."""
    pr=prep(region); best=None
    bw,bh=blockrect.bounds[2],blockrect.bounds[3]
    minx,miny,maxx,maxy=region.bounds
    for ang in angles:
        r=affinity.rotate(blockrect,ang,origin=(bw/2,bh/2))
        for cx in np.arange(minx,maxx,1.5):
            for cy in np.arange(miny,maxy,1.5):
                rr=affinity.translate(r,cx-bw/2,cy-bh/2)
                if pr.contains(rr):
                    d=region.exterior.distance(rr.centroid) if hasattr(region,'exterior') else 0
                    if best is None or d>best[0]: best=(d,ang,cx,cy)
    return best

def stamp(name, url):
    m=trimesh.load(f'{IN}/{name}_blanco.stl'); region,z0=bed_face(m)
    # alojamientos de imanes en la cara de cama: huecos de la seccion
    allowed=region.buffer(-EDGE)
    holes=[Polygon(i) for g in getattr(region,'geoms',[region]) for i in g.interiors]
    allowed=allowed.difference(unary_union([h.buffer(MAGCLR) for h in holes])) if holes else allowed
    view=affinity.scale(allowed,-1,1,origin=(0,0))   # vista desde fuera (espejo)
    def best_fit(region,geom_fn,lo,hi,angles):
        sol=None
        while hi-lo>0.4:
            S=(lo+hi)/2; g,rect=geom_fn(S); f=fit(region,rect,angles)
            if f: lo=S; sol=(S,g,rect,f)
            else: hi=S
        return sol
    def place(sol):
        S,g,rect,(d,ang,cx,cy)=sol; bw,bh=rect.bounds[2],rect.bounds[3]
        T=lambda x: affinity.translate(affinity.rotate(x,ang,origin=(bw/2,bh/2)),cx-bw/2,cy-bh/2)
        return T(g),T(rect),ang
    def qr_block(Q):
        qr,n,sz=qr_geom(url,Q); qz=2*sz
        return affinity.translate(qr,qz,qz),box(0,0,Q+2*qz,Q+2*qz)
    def logo_block(path):
        def f(W):
            g=norm(logo_geom(path,W)); w,h=wh(g); return g,box(-0.8,-0.8,w+0.8,h+0.8)
        return f
    def text_block(H):
        g=norm(text_geom('CC BY-NC-SA 4.0',H)); w,h=wh(g); return g,box(-0.8,-0.8,w+0.8,h+0.8)
    rem=view; parts=[]
    s_qr=best_fit(rem,qr_block,10,QRMAX,list(range(0,90,5)))
    gq,rq,aq=place(s_qr); Q=s_qr[0]; parts.append(gq); rem=rem.difference(rq.buffer(0.6))
    sizes={'QR_mm':round(Q,1)}
    # logos y texto alineados con el QR (mismo angulo o girados 90/180/270)
    al=[(aq+k) % 360 for k in (0,90,270)]   # nunca boca abajo respecto al QR
    for key,fn,lo,hi in [('IDEALS_mm',logo_block(LOGOS+'/IDEALS.png'),8,60),('LabSim_mm',logo_block(LOGOS+'/LabSim.png'),8,60),('texto_mm',text_block,3.0,5)]:
        sol=best_fit(rem,fn,lo,hi,al)
        if sol is None: sizes[key]=None; continue
        g,r,_=place(sol); parts.append(g); rem=rem.difference(r.buffer(0.6)); sizes[key]=round(sol[0],1)
    gv=unary_union(parts).buffer(0.03,join_style=2)  # sin vertices en pinza (esquinas de QR que se tocan)
    template='libre'; with_text=sizes['texto_mm'] is not None; ang=aq
    gx=affinity.scale(gv,-1,1,origin=(0,0))          # de vuelta a coordenadas de la pieza
    assert allowed.buffer(0.01).contains(gx.buffer(0)), 'el sello se sale de la zona permitida'
    # extruir e incrustar
    import manifold3d as mf
    rings=[]
    for p in getattr(gx,'geoms',[gx]):
        p=Polygon(p.exterior.coords,[i.coords for i in p.interiors]); p=affinity.scale(p,1,1)
        from shapely.geometry.polygon import orient
        p=orient(p,1.0); rings.append(np.array(p.exterior.coords)[:-1]); rings+= [np.array(i.coords)[:-1] for i in p.interiors]
    cs=mf.CrossSection(rings,mf.FillRule.EvenOdd)
    ink=cs.extrude(DEPTH+0.02).translate((0,0,z0-0.02))
    piece=mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices,dtype=np.float32),tri_verts=np.asarray(m.faces,dtype=np.uint32)))
    assert piece.status()==mf.Error.NoError, piece.status()
    def tm(M):
        o=M.to_mesh(); return trimesh.Trimesh(o.vert_properties[:,:3],o.tri_verts,process=False)
    black=tm((piece^ink).simplify(0.002)); white=tm((piece-ink).simplify(0.002))
    for t,mm in [('blanco',white),('negro',black)]:
        mm.export(f'{OUT}/{name}_{t}.stl'); rl=trimesh.load(f'{OUT}/{name}_{t}.stl')
        print('  releido',t,'estanco',rl.is_watertight,'euler',rl.euler_number,'cuerpos',rl.body_count)
        assert rl.is_watertight, (name,t,'no estanco')
    info=dict(pieza=name,**sizes,modulos=qr_geom(url,Q)[1],
              modulo_mm=round(qr_geom(url,Q)[2],2),angulo=ang,area_negra_mm2=round(gx.area,1),
              cuerpos_blancos=len(white.split(only_watertight=False)))
    print(info); return info,view,gv,region
if __name__=='__main__':
    res={}
    for n in ['A5','B5']:
        info,view,gv,region=stamp(n,URL); res[n]=info
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        fig,ax=plt.subplots(figsize=(8,6)); 
        face=affinity.scale(region,-1,1,origin=(0,0))
        for p in getattr(face,'geoms',[face]):
            ax.fill(*p.exterior.xy,color='#f4f4f4',ec='#999'); [ax.fill(*h.xy,color='#bbb') for h in p.interiors]
        for p in getattr(gv,'geoms',[gv]):
            ax.fill(*p.exterior.xy,color='k',lw=0); [ax.fill(*h.xy,color='#f4f4f4',lw=0) for h in p.interiors]
        ax.set_aspect('equal'); ax.axis('off'); ax.set_title(f'{n}: cara vista desde fuera (QR {info["QR_mm"]} mm)')
        fig.savefig(f'{OUT}/sello_{n}.png',dpi=150,bbox_inches='tight'); plt.close()
    json.dump(res,open(f'{OUT}/sellos.json','w'),indent=1,ensure_ascii=False)
