import numpy as np
from util.object import Obj
from util.engine import Engine
from util.visualizer import Visualizer
from threeJS.webServer import run_server

#Stable Binary Star System Experiment
engine = Engine(g_const=0.66743, t=0.06)
obj1 = Obj(np.array([-5.0, -5.0, -5.0]), m=10, r=1, v=np.array([0.2, 0.0, 0.3]))
obj2 = Obj(np.array([5.0, 5.0, 5.0]), m=10, r=1, v=np.array([0.2, 0.0, -0.3]), color='green')
engine.addObject(obj1)
engine.addObject(obj2)

viz = Visualizer(engine, trail_length=1000, dim=10.0, grid=False, speedup=2, sphere_resolution=20)
viz.run(frames=1000, interval=50)

#run_server(engine)