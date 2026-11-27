"""Placas 3MF (objeto multi-pieza: blanco = filamento 1, negro = filamento 2), imagen de placas y posiciones."""
import numpy as np, sys, pickle, json, zipfile, os
sys.path.insert(0,'scripts'); from common import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
D={m:pickle.load(open(C+'pieces_%s.pkl'%m,'rb'))['pieces'] for m in 'AB'}
BED=256.0; MARG=8.0; GAP=12.0
GAP=16.0
# (modelo, pieza, x0, y0, girar90)  -- x0,y0 = esquina inferior izquierda
PLATES={'Placa_A-1':[('A','A1',8,8,0),('A','A2',8,None,0),('A','A4',8,None,0)],
        'Placa_A-2':[('A','A3',8,8,0),('A','A7',8,98,0),('A','A6',8,None,0),('A','A5',172,8,1)],
        'Placa_B-1':[('B','B1',8,8,0),('B','B4',8,None,0),('B','B5',132,150,0)],
        'Placa_B-2':[('B','B2',8,8,0),('B','B3',8,None,0)]}
def layout(items):
    pos={}; ytop=None
    for m,nm,x0,y0,rot in items:
        sx,sy,_=D[m][nm]['size']
        if rot: sx,sy=sy,sx
        if y0 is None: y0=ytop+GAP
        assert x0+sx<=BED-MARG+0.5 and y0+sy<=BED-MARG+0.5, ('no cabe',nm,x0+sx,y0+sy)
        pos[nm]=(x0+sx/2,y0+sy/2,rot,sx,sy)
        if x0==8: ytop=y0+sy
    # comprobacion de separaciones
    ks=list(pos)
    for i in range(len(ks)):
        for j in range(i):
            a=pos[ks[i]]; b=pos[ks[j]]; dx=abs(a[0]-b[0])-(a[3]+b[3])/2; dy=abs(a[1]-b[1])-(a[4]+b[4])/2
            assert max(dx,dy)>=GAP-0.01, ('separacion',ks[i],ks[j],dx,dy)
    return pos
MODEL_XML='<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:slic3rpe="http://schemas.slic3r.org/3mf/2017/06">\n <metadata name="slic3rpe:Version3mf">1</metadata>\n <metadata name="Title">%s</metadata>\n <metadata name="Designer">MCE-IDEALS</metadata>\n <metadata name="LicenseTerms">CC BY 4.0</metadata>\n <resources>\n%s </resources>\n <build>\n%s </build>\n</model>\n'
CT='<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n <Default Extension="config" ContentType="text/xml"/>\n</Types>\n'
RELS='<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n</Relationships>\n'
summary={}
fig,axs=plt.subplots(1,4,figsize=(24,6.5))
for ax,(pname,items) in zip(axs,PLATES.items()):
    pos=layout(items); res=[]; build=[]; cfg=['<?xml version="1.0" encoding="UTF-8"?>\n<config>\n']; summary[pname]={}
    ax.set_xlim(0,BED); ax.set_ylim(0,BED); ax.set_aspect('equal'); ax.set_title(pname.replace('_',' '),fontsize=15); ax.set_facecolor('#dcdcdc')
    for oid,(m,nm,_x,_y,_r) in enumerate(items,1):
        p=D[m][nm]; cx,cy,rot,sxx,syy=pos[nm]; off=np.array([cx,cy,0.0])
        Rz=np.array([[0,-1,0],[1,0,0],[0,0,1.0]]) if rot else np.eye(3)
        parts=[('blanco',p['white_print'],1)]+([('negro',p['black_print'],2)] if 'black_print' in p else [])
        V=[];F=[];vols=[];nv=0;nf=0
        for label,(v,f),ext in parts:
            V.append(v@Rz.T+off); F.append(f+nv); vols.append((nf,nf+len(f)-1,'%s_%s'%(nm,label),ext)); nv+=len(v); nf+=len(f)
        V=np.vstack(V);F=np.vstack(F)
        vs=''.join('    <vertex x="%.4f" y="%.4f" z="%.4f"/>\n'%tuple(q) for q in V)
        ts=''.join('    <triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(q) for q in F)
        res.append('  <object id="%d" type="model" name="%s">\n   <mesh>\n   <vertices>\n%s   </vertices>\n   <triangles>\n%s   </triangles>\n   </mesh>\n  </object>\n'%(oid,nm,vs,ts))
        build.append('  <item objectid="%d" transform="1 0 0 0 1 0 0 0 1 0 0 0" printable="1"/>\n'%oid)
        cfg.append(' <object id="%d" instances_count="1">\n  <metadata type="object" key="name" value="%s"/>\n'%(oid,nm))
        for a,b,vn,ext in vols:
            cfg.append('  <volume firstid="%d" lastid="%d">\n   <metadata type="volume" key="name" value="%s"/>\n   <metadata type="volume" key="volume_type" value="ModelPart"/>\n   <metadata type="volume" key="extruder" value="%d"/>\n  </volume>\n'%(a,b,vn,ext))
        cfg.append(' </object>\n')
        summary[pname][nm]=dict(x=round(cx,1),y=round(cy,1),girada90=bool(rot),size=[round(float(q),1) for q in p['size']])
        # dibujo: silueta
        wv,wf=p['white_print']; wv=wv@Rz.T; ax.triplot(wv[:,0]+cx,wv[:,1]+cy,wf[::7],color='#888888',lw=0.15)
        if 'black_print' in p:
            bv,bf=p['black_print']; bv=bv@Rz.T; low=(bv[bf][:,:,2].max(1)<0.05); ax.tripcolor(bv[:,0]+cx,bv[:,1]+cy,bf[low],facecolors=np.zeros(low.sum()),cmap='gray',vmin=0,vmax=1)
        ax.text(cx,cy+syy/2+2,nm,ha='center',fontsize=12,color='#b00000')
    with zipfile.ZipFile('%s/%s.3mf'%(OUT,pname),'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml',CT); z.writestr('_rels/.rels',RELS)
        z.writestr('3D/3dmodel.model',MODEL_XML%(pname,''.join(res),''.join(build))); z.writestr('Metadata/Slic3r_PE_model.config',''.join(cfg)+'</config>\n')
    print(pname,{k:(v['x'],v['y']) for k,v in summary[pname].items()})
plt.tight_layout(); plt.savefig(OUT+'/placas_resumen.png',dpi=60)
json.dump(summary,open(OUT+'/posiciones.json','w'),indent=1)
