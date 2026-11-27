"""Visor 3D autocontenido (three.js embebido) + pieza de prueba de imanes."""
import numpy as np, sys, pickle, json, base64, os
import fast_simplification, manifold3d as m3
sys.path.insert(0,'scripts'); from faces import *
OUT=sys.argv[1]
D={m:pickle.load(open(C+'pieces_%s.pkl'%m,'rb'))['pieces'] for m in 'AB'}
b64=lambda a: base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
meshes=[]
for m in 'AB':
    for nm,p in D[m].items():
        for col in ('white','black'):
            if col not in p: continue
            v,f=p[col]; tgt=1-min(1.0,(9000 if col=='white' else 5000)/len(f))
            v2,f2=fast_simplification.simplify(v.astype(np.float32),f.astype(np.int32),target_reduction=max(tgt,0.0)) if tgt>0.05 else (v,f)
            meshes.append(dict(model=m,piece=nm,color=col,v=b64(np.asarray(v2,np.float32)),f=b64(np.asarray(f2,np.uint32))))
F=faces(); VIS=dict(A4C=['A1','A2','A3','A4'],PLAX=['A6','A7','A1','A2'],A2C=['A7','A1','A2','A3'],GV=['B1'],MV=['B2'],PM=['B3'],AP=['B4'])
views={}
for k,f in F.items():
    n=np.cross(f['r'],f['u']); views[k]=dict(model=f['model'],title=f['title'],c=f['c'].tolist(),n=n.tolist(),u=f['u'].tolist(),vis=VIS[k],span=float(max(f['hw'],f['hh'])))
cen={m:np.mean([p['white'][0].mean(0) for p in D[m].values()],axis=0).tolist() for m in 'AB'}
pc={nm:p['white'][0].mean(0).tolist() for m in 'AB' for nm,p in D[m].items()}
three=open('viewer/package/build/three.min.js').read(); orbit=open('viewer/package/examples/js/controls/OrbitControls.js').read()
html='''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Corazón eco MCE-IDEALS · visor</title>
<style>html,body{margin:0;height:100%;background:#4a4f55;font-family:system-ui,sans-serif;color:#f2f2f2;overflow:hidden}
#bar{position:absolute;top:0;left:0;right:0;padding:8px 10px;display:flex;flex-wrap:wrap;gap:6px;align-items:center;background:rgba(20,22,25,.82);z-index:2}
#bar b{margin:0 6px 0 2px;font-size:14px}button{background:#e9e9e9;border:0;border-radius:6px;padding:7px 11px;font-size:14px;cursor:pointer;color:#111}
button.on{background:#ffb347}label{font-size:13px;margin-left:8px}#info{position:absolute;bottom:10px;left:12px;right:12px;font-size:14px;z-index:2;text-shadow:0 1px 2px #000}
canvas{display:block}</style></head><body>
<div id="bar"><b>Modelo A</b><button data-v="A">Entero</button><button data-v="A4C">Apical 4C</button><button data-v="A2C">Apical 2C</button><button data-v="PLAX">Eje largo</button>
<b>Modelo B</b><button data-v="B">Entero</button><button data-v="GV">PSAX grandes vasos</button><button data-v="MV">PSAX mitral</button><button data-v="PM">PSAX papilares</button><button data-v="AP">PSAX ápex</button>
<label><input type="checkbox" id="exp"> separar piezas</label></div>
<div id="info"></div>
<script>__THREE__</script><script>__ORBIT__</script>
<script>
const MESHES=__MESHES__, VIEWS=__VIEWS__, CEN=__CEN__, PC=__PC__;
function dec(s,T){const b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return new T(u.buffer);}
const scene=new THREE.Scene();scene.background=new THREE.Color(0x4a4f55);
const cam=new THREE.PerspectiveCamera(32,innerWidth/innerHeight,1,3000);
const ren=new THREE.WebGLRenderer({antialias:true});ren.setPixelRatio(Math.min(devicePixelRatio,2));ren.setSize(innerWidth,innerHeight);document.body.appendChild(ren.domElement);
const ctl=new THREE.OrbitControls(cam,ren.domElement);
scene.add(new THREE.HemisphereLight(0xffffff,0x555555,0.95));const dl=new THREE.DirectionalLight(0xffffff,0.55);scene.add(dl);
const objs=[];
for(const m of MESHES){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(dec(m.v,Float32Array),3));g.setIndex(new THREE.BufferAttribute(dec(m.f,Uint32Array),1));g.computeVertexNormals();
 const mat=new THREE.MeshStandardMaterial({color:m.color=='white'?0xf1f1ee:0x0d0d0d,roughness:0.85,metalness:0,side:THREE.DoubleSide});
 const o=new THREE.Mesh(g,mat);o.userData=m;scene.add(o);objs.push(o);}
let cur='A';
function show(k){cur=k;const v=VIEWS[k];const model=v?v.model:k;const ex=document.getElementById('exp').checked;
 for(const o of objs){const u=o.userData;o.visible=(u.model==model)&&(!v||v.vis.includes(u.piece));
   const c=CEN[model],p=PC[u.piece];const s=(ex&&!v)?0.45:0;o.position.set((p[0]-c[0])*s,(p[1]-c[1])*s,(p[2]-c[2])*s);}
 let c,n,u,d;if(v){c=v.c;n=v.n;u=v.u;d=v.span*4.2;}else{c=CEN[model];n=[0.25,-0.9,0.35];u=[0,0,1];d=520;}
 const L=Math.hypot(n[0],n[1],n[2]);cam.up.set(u[0],u[1],u[2]);cam.position.set(c[0]+n[0]/L*d,c[1]+n[1]/L*d,c[2]+n[2]/L*d);ctl.target.set(c[0],c[1],c[2]);ctl.update();
 document.querySelectorAll('button').forEach(b=>b.classList.toggle('on',b.dataset.v==k));
 document.getElementById('info').textContent=v?(v.title+' — orientación como en el ecógrafo. Arrastra para girar, rueda para acercar.'):('Modelo '+model+' montado. Elige un plano para abrirlo por ese corte.');}
document.querySelectorAll('button').forEach(b=>b.onclick=()=>show(b.dataset.v));document.getElementById('exp').onchange=()=>show(cur);
addEventListener('resize',()=>{cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();ren.setSize(innerWidth,innerHeight);});
show('A');(function loop(){requestAnimationFrame(loop);dl.position.copy(cam.position);ren.render(scene,cam);})();
</script></body></html>'''
html=html.replace('__THREE__',three).replace('__ORBIT__',orbit).replace('__MESHES__',json.dumps(meshes)).replace('__VIEWS__',json.dumps(views)).replace('__CEN__',json.dumps(cen)).replace('__PC__',json.dumps(pc))
os.makedirs(OUT+'/02_visor',exist_ok=True); open(OUT+'/02_visor/visor_corazon_v4.html','w').write(html); print('visor %.1f MB'%(len(html)/1e6))
# ---- pieza de prueba de imanes: bloque 46x30x9, cara inferior (como cara vista, prof. 4,0) y superior (prof. 2,2), diametros 6,2 / 6,3 / 6,4
blk=m3.Manifold.cube((46.0,30.0,9.0))
for i,d in enumerate((6.2,6.3,6.4)):
    x=9+14*i
    blk=blk-m3.Manifold.cylinder(4.5,d/2,d/2,48).translate((x,9,-0.5))        # abajo: 4,0 mm
    blk=blk-m3.Manifold.cylinder(2.7,d/2,d/2,48).translate((x,21,9-2.2))       # arriba: 2,2 mm
    for j in range(i+1): blk=blk-m3.Manifold.cylinder(1.0,0.9,0.9,16).translate((x-2.5*i/2+2.5*j,15,8.4))   # 1,2,3 puntos = 6,2 / 6,3 / 6,4
me=blk.to_mesh(); v=np.asarray(me.vert_properties)[:,:3]; f=np.asarray(me.tri_verts)
tri=v[f]; nrm=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); nrm/=np.maximum(np.linalg.norm(nrm,axis=1,keepdims=True),1e-12)
rec=np.zeros(len(f),dtype=[('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]); rec['n']=nrm; rec['v']=tri
os.makedirs(OUT+'/05_imanes',exist_ok=True)
with open(OUT+'/05_imanes/PRUEBA_imanes_6x3.stl','wb') as fh: fh.write(b'prueba imanes'.ljust(80,b' ')); fh.write(np.uint32(len(f)).tobytes()); fh.write(rec.tobytes())
print('pieza de prueba ok, vol %.1f'%blk.volume())
