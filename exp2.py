import numpy as np
from util.object import Obj
from util.engine import Engine
from util.visualizer import Visualizer
from threeJS.webServer import run_server

#Star System with Two Planets
engine = Engine(g_const=0.66743, t=0.01)
obj1 = Obj(np.array([1.0, 1.0, 1.0]), m=1000, r=4.5, v=np.array([0.0, 0.0, 0.0]))
obj2 = Obj(np.array([10.0, 10.0, 10.0]), m=2, r=1, v=np.array([7.6, 0.0, 0.0]), color='green')
obj3 = Obj(np.array([15.0, 15.0, 15.0]), m=2, r=1, v=np.array([5.6, 0.0, 0.0]), color='green')
engine.addObject(obj1)
engine.addObject(obj2)
engine.addObject(obj3)

#viz = Visualizer(engine, trail_length=1000, dim=30, update=False, speedup=3, sphere_resolution=20)
#viz.run(frames=1000, interval=50)

run_server(engine)