import numpy as np, sys, json
sys.path.insert(0,'/home/claude/work/scripts'); from geom import *
R=json.load(open(C+'landmarks.json'))
APEX=np.array(R['apex']); EZ=np.array(R['ez']); MV=np.array(R['MV']['c']); TV=np.array(R['TV']['c']); AV=np.array(R['AV']['c']); PV=np.array(R['PV']['c'])
COM={k:np.array(v) for k,v in R['com'].items()}
ANT=np.array([0,-1.0,0]); LEFT=np.array([1.0,0,0]); SUP=np.array([0,0,1.0])
def az_of(p):  # azimut alrededor del eje largo; 0 = direccion a la tricúspide
    e0=perp(TV-APEX,EZ); e1=np.cross(EZ,e0)
    v=p-APEX; return np.degrees(np.arctan2(v@e1,v@e0))
E0=perp(TV-APEX,EZ); E1=np.cross(EZ,E0)
def edir(az): a=np.deg2rad(az); return np.cos(a)*E0+np.sin(a)*E1
