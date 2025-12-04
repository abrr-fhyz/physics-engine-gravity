import numpy as np
from util.object import Obj
from util.engine import Engine
from util.visualizer import Visualizer

#lore accurate terresterial orbits
# G = 66.743
# Ms = 1.9885e24
# Re = 695.7
# Mm = 3.285e17
# Rm = 2.439
# Mv = 4.867e18
# Rv = 6.051
# Mmr = 6.39e17
# Rmr = 3.389

engine = Engine(g_const=66.743, t=1e-11)
obj1 = Obj(np.array([0.0, 0.0, 0.0]), m=1.9885e24, r=695.7, color='yellow')
obj2 = Obj(np.array([50635.0, 0.0, 0.0]), m=3.285e17, r=2.439, v=np.array([0.0, 47.9e9, 0.0]), color='white')
obj3 = Obj(np.array([108340.0, 0.0, 0.0]), m=4.867e18, r=6.051, v=np.array([0.0, 35.0e9, 0.0]), color='#fdaa48')
obj4 = Obj(np.array([149600.0, 0.0, 0.0]), m= 5.9722e18, r=6.357, v=np.array([0.0, 29.8e9, 0.0]), color='#add8e6')
obj4_1 = Obj(np.array([149984.4, 0.0, 0.0]), m= 7.3476e16, r=1.737, v=np.array([0.0, 30.8201e9, 0.0]), color='white')
obj5 = Obj(np.array([219810.0, 0.0, 0.0]), m= 6.39e17, r=3.389, v=np.array([0.0, 24.07e9, 0.0]), color='orange')
obj5_1 = Obj(np.array([219819.375, 0.0, 0.0]), m= 1.072e10, r=0.0113, v=np.array([0.0, 26.21e9, 0.0]), color='white')
obj5_2 = Obj(np.array([219833.46, 0.0, 0.0]), m= 1.5e9, r=0.0062, v=np.array([0.0, 25.42e9, 0.0]), color='white')
engine.addObject(obj1)
engine.addObject(obj2)
engine.addObject(obj3)
engine.addObject(obj4)
engine.addObject(obj4_1)
engine.addObject(obj5)
engine.addObject(obj5_1)
engine.addObject(obj5_2)

#viz = Visualizer(engine, trail_length=10000000, dim=220000.0, update=False, grid=False, speedup=5)
#Focuses on Mars
viz = Visualizer(engine, trail_length=10000000, dim=50.0, update=True, grid=False, focus_on_object=6, speedup=2)
viz.run(frames=1000, interval=50)