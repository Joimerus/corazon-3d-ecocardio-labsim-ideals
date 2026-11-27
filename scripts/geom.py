import numpy as np, sys, json
from scipy import ndimage as ndi
sys.path.insert(0,'/home/claude/work/scripts'); from common import *
def unit(v): v=np.asarray(v,float); return v/np.linalg.norm(v)
def perp(v,ax): ax=unit(ax); return unit(v-np.dot(v,ax)*ax)
def sample(vol,c,r,u,hw,hh,res=0.25,order=0):
    xs=np.arange(-hw,hw+1e-6,res); ys=np.arange(hh,-hh-1e-6,-res)
    X,Y=np.meshgrid(xs,ys)
    Pw=c[None,None,:]+X[...,None]*r+Y[...,None]*u
    I=w2i(Pw)
    return ndi.map_coordinates(vol,[I[...,0],I[...,1],I[...,2]],order=order,mode='constant',cval=0)
def rot(v,ax,deg):
    ax=unit(ax); a=np.deg2rad(deg); v=np.asarray(v,float)
    return v*np.cos(a)+np.cross(ax,v)*np.sin(a)+ax*np.dot(ax,v)*(1-np.cos(a))
