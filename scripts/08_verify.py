"""Cortes dibujados a partir de las MALLAS finales (no de los voxeles): lo que de verdad se imprime."""
import numpy as np, sys, pickle, os
import manifold3d as m3
sys.path.insert(0,'scripts'); from faces import *
from matplotlib.path import Path; from matplotlib.patches import PathPatch
D={m:pickle.load(open(C+'pieces_%s.pkl'%m,'rb')) for m in 'AB'}
def man(vf): return m3.Manifold(m3.Mesh(vert_properties=vf[0].astype(np.float32),tri_verts=vf[1].astype(np.uint32)))
MAN={m:{nm:dict(white=man(p['white']),black=man(p['black']) if 'black' in p else None) for nm,p in D[m]['pieces'].items()} for m in 'AB'}
VISIBLE=dict(A4C=['A1','A2','A3','A4'],PLAX=['A6','A7','A1','A2'],A2C=['A7','A1','A2','A3'],GV=['B1'],MV=['B2'],PM=['B3'],AP=['B4'])
def polys(M,f,depth):
    n=np.cross(f['r'],f['u']); Tm=np.zeros((3,4)); Tm[0,:3]=f['r']; Tm[1,:3]=f['u']; Tm[2,:3]=n; Tm[:,3]=-Tm[:,:3]@f['c']
    return M.transform(Tm).slice(-depth).to_polygons()
def draw(ax,pl,color):
    if not pl: return
    verts=[];codes=[]
    for p in pl:
        p=np.asarray(p); verts+=list(p)+[p[0]]; codes+=[Path.MOVETO]+[Path.LINETO]*(len(p)-1)+[Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(verts,codes),facecolor=color,edgecolor='none'))
def face(ax,k,depth=0.25,bg='#555555'):
    f=faces()[k]; ax.set_facecolor(bg)
    for nm in VISIBLE[k]:
        d=MAN[f['model']][nm]
        draw(ax,polys(d['white'],f,depth),'#f4f4f4')
        if d['black'] is not None: draw(ax,polys(d['black'],f,depth),'#0a0a0a')
    ax.set_xlim(-f['hw'],f['hw']); ax.set_ylim(-f['hh'],f['hh']); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True); F=faces(); keys=['A4C','A2C','PLAX','GV','MV','PM','AP']
    fig,axs=plt.subplots(2,4,figsize=(24,12.5))
    for a in axs.ravel(): a.axis('off')
    for a,k in zip(axs.ravel(),keys):
        a.axis('on'); face(a,k); a.set_title(F[k]['title'],fontsize=18)
        fg,a1=plt.subplots(figsize=(8,8*F[k]['hh']/F[k]['hw'])); face(a1,k); fg.subplots_adjust(0,0,1,1); fg.savefig('%s/%s.png'%(out,k),dpi=110); plt.close(fg)
    axs[1,3].text(0.0,0.5,'Corazón eco MCE-IDEALS · v4\n\nCaras reales de las piezas (malla final),\nen orientación ecográfica.\nLos huecos grises redondos son los\nalojamientos de los imanes (Ø 6,3 mm).\n\nModelo A (7 cuñas): 4C, 2C, eje largo\nModelo B (5 rodajas): eje corto',fontsize=15,va='center')
    fig.tight_layout(); fig.savefig('%s/00_hoja_cortes.png'%out,dpi=65)
