"""Rehace las 4 placas 3MF (formato PrusaSlicer, blanco = filamento 1, negro = filamento 2) a partir de los STL.
Uso: python3 12_placas_desde_stl.py <dir_stl> <dir_salida>. Posiciones iguales que en v4.3 (girada90 = 90° en Z)."""
import sys, os, zipfile, json, numpy as np, trimesh
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
STL,OUT=sys.argv[1:3]; os.makedirs(OUT,exist_ok=True)
POS={'Placa_A-1':[('A1',81.3,47.1,0),('A2',81.5,140.0,0),('A4',78.5,220.1,0)],
     'Placa_A-2':[('A3',80.8,39.1,0),('A7',80.4,127.7,0),('A6',77.5,199.9,0),('A5',198.3,77.5,1)],
     'Placa_B-1':[('B1',77.0,67.3,0),('B4',59.4,181.7,0),('B5',171.4,178.4,0)],
     'Placa_B-2':[('B2',64.7,63.4,0),('B3',65.4,181.2,0)]}
MODEL='<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:slic3rpe="http://schemas.slic3r.org/3mf/2017/06">\n <metadata name="slic3rpe:Version3mf">1</metadata>\n <metadata name="Title">%s</metadata>\n <metadata name="Designer">Barreiro López J, Ramos Valenzuela S, Zaragoza Vidal M · LabSim-IDEALS</metadata>\n <metadata name="LicenseTerms">CC BY-NC-SA 4.0</metadata>\n <resources>\n%s </resources>\n <build>\n%s </build>\n</model>\n'
CT='<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n <Default Extension="config" ContentType="text/xml"/>\n</Types>\n'
RELS='<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n</Relationships>\n'
fig,axs=plt.subplots(1,4,figsize=(24,6.5)); summary={}
for ax,(pname,items) in zip(axs,POS.items()):
    res=[];build=[];cfg=['<?xml version="1.0" encoding="UTF-8"?>\n<config>\n']; summary[pname]={}
    ax.set_xlim(0,256); ax.set_ylim(0,256); ax.set_aspect('equal'); ax.set_title(pname.replace('_',' '),fontsize=15); ax.set_facecolor('#dcdcdc')
    for oid,(nm,cx,cy,rot) in enumerate(items,1):
        Rz=np.array([[0,-1,0],[1,0,0],[0,0,1.0]]) if rot else np.eye(3); off=np.array([cx,cy,0.0])
        parts=[('blanco',1)]+([('negro',2)] if os.path.exists(f'{STL}/{nm}_negro.stl') else [])
        V=[];F=[];vols=[];nv=0;nf=0
        for lab,ext in parts:
            m=trimesh.load(f'{STL}/{nm}_{lab}.stl'); v=m.vertices@Rz.T+off; f=m.faces+nv
            V.append(v);F.append(f);vols.append((nf,nf+len(f)-1,f'{nm}_{lab}',ext)); nv+=len(v); nf+=len(f)
            if lab=='blanco': ax.triplot(v[:,0],v[:,1],m.faces[::9],color='#888',lw=0.15)
            else:
                low=v[m.faces][:,:,2].max(1)<0.05; ax.tripcolor(v[:,0],v[:,1],m.faces[low],facecolors=np.zeros(low.sum()),cmap='gray',vmin=0,vmax=1)
        V=np.vstack(V);F=np.vstack(F)
        assert V[:,0].min()>=0 and V[:,0].max()<=256 and V[:,1].min()>=0 and V[:,1].max()<=256, (pname,nm,'fuera de la placa')
        vs=''.join('    <vertex x="%.4f" y="%.4f" z="%.4f"/>\n'%tuple(q) for q in V)
        ts=''.join('    <triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(q) for q in F)
        res.append('  <object id="%d" type="model" name="%s">\n   <mesh>\n   <vertices>\n%s   </vertices>\n   <triangles>\n%s   </triangles>\n   </mesh>\n  </object>\n'%(oid,nm,vs,ts))
        build.append('  <item objectid="%d" transform="1 0 0 0 1 0 0 0 1 0 0 0" printable="1"/>\n'%oid)
        cfg.append(' <object id="%d" instances_count="1">\n  <metadata type="object" key="name" value="%s"/>\n'%(oid,nm))
        for a,b,vn,ext in vols:
            cfg.append('  <volume firstid="%d" lastid="%d">\n   <metadata type="volume" key="name" value="%s"/>\n   <metadata type="volume" key="volume_type" value="ModelPart"/>\n   <metadata type="volume" key="extruder" value="%d"/>\n  </volume>\n'%(a,b,vn,ext))
        cfg.append(' </object>\n'); summary[pname][nm]=dict(x=cx,y=cy,girada90=bool(rot),colores=len(parts))
        ax.text(cx,V[:,1].max()+2,nm,ha='center',fontsize=12,color='#b00000')
    with zipfile.ZipFile(f'{OUT}/{pname}.3mf','w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml',CT); z.writestr('_rels/.rels',RELS)
        z.writestr('3D/3dmodel.model',MODEL%(pname,''.join(res),''.join(build))); z.writestr('Metadata/Slic3r_PE_model.config',''.join(cfg)+'</config>\n')
    print(pname,list(summary[pname]))
plt.tight_layout(); plt.savefig(f'{OUT}/placas_resumen.png',dpi=60); json.dump(summary,open(f'{OUT}/posiciones.json','w'),indent=1)
