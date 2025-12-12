import numpy as np
from util.object import Obj
from util.engine import Engine
from util.visualizer import Visualizer
from threeJS.webServer import run_server

#lore accurate earth-moon orbit
# G = 66.743
# Me = 5.9722e18
# Re = 6.357
# Mm = 7.3476e16
# Rm = 1.737
# D = 384.4

engine = Engine(g_const=66.743, t=3e-10)
obj1 = Obj(np.array([0.0, 0.0, 0.0]), m= 5.9722e18, r=6.357, color='blue', objectName="Earth")
obj2 = Obj(np.array([384.4, 0.0, 0.0]), m= 7.3476e16, r=1.737, v=np.array([0.0, 1.0201e9, 0.0]), color='white', objectName="Moon")
engine.addObject(obj1)
engine.addObject(obj2)

#viz = Visualizer(engine, trail_length=10000, dim=400.0, update=False, grid=False)
#viz.run(frames=1000, interval=50)

run_server(engine)