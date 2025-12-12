import numpy as np

from util.object import Obj
from util.engine import Engine
from util.visualizer import Visualizer
from threeJS.webServer import run_server

#lore accurate martian system
# G = 66.743
# Mmr = 6.39e17
# Rmr = 3.389
# Mp = 1.072e10
# Rp = 0.01127
# Md = 1.5e9
# Rd = 0.0062

engine = Engine(g_const=66.743, t=1e-10)
obj1 = Obj(np.array([0.0, 0.0, 0.0]), m= 6.39e17, r=3.389, v=np.array([0.0, 0.0, 0.0]), color='orange', objectName="Mars")
obj2 = Obj(np.array([9.375, 0.0, 0.0]), m= 1.072e10, r=0.0113, v=np.array([0.0, 2.14e9, 0.0]), color='white', objectName="Phobos")
obj3 = Obj(np.array([23.46, 0.0, 0.0]), m= 1.5e9, r=0.0062, v=np.array([0.0, 1.35e9, 0.0]), color='white', objectName="Deimos")
engine.addObject(obj1)
engine.addObject(obj2)
engine.addObject(obj3)

#viz = Visualizer(engine, trail_length=10000, dim=30.0, update=False, grid=False)
#viz.run(frames=1000, interval=50)
run_server(engine, port = 5000)