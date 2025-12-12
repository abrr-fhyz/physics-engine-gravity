import numpy as np

from util.object import Obj
from util.engine import Engine
from util.visualizer import Visualizer

from threeJS.webServer import run_server

# 3 Bodies in Space

engine = Engine(g_const=6.6743, t=0.01)
obj1 = Obj(np.array([-4.0, 7.0, 4.0]), m=5, r=0.25, v=np.array([-2.0, 0.0, 0.0]))
obj2 = Obj(np.array([1.0, 1.0, 4.0]), m=5, r=0.25, v=np.array([0.0, 1.5, 0.0]), color='yellow')
obj3 = Obj(np.array([7.0, -4.0, 7.0]), m=5, r=0.25, v=np.array([0.0, 0.0, -1.5]), color='green')
engine.addObject(obj1)
engine.addObject(obj2)
engine.addObject(obj3)

viz = Visualizer(engine, trail_length=400, dim=10, grid = False)
viz.run(frames=1000, interval=50)

#run_server(engine, port = 5000)