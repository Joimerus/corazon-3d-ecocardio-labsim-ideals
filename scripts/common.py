import numpy as np
H=0.5                       # mm por vóxel
ORG=np.array([-90.0,-80.0,-75.0])   # origen de la rejilla (margen amplio)
SHAPE=(330,350,320)         # 165 x 150 x 160 mm
def grid_axes():
    return [ORG[i]+H*(np.arange(SHAPE[i])+0.5) for i in range(3)]
def w2i(p): return (np.asarray(p)-ORG)/H-0.5
def i2w(i): return ORG+H*(np.asarray(i)+0.5)
C='/home/claude/work/cache/'
