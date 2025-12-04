import numpy as np

from util.object import Obj
from util.engine import Engine
from util.visualizer import Visualizer

#Stable Binary Star System Experiment but one is small
engine = Engine(g_const=0.66743, t=0.06)
obj1 = Obj(np.array([-15.0, -15.0, -15.0]), m=10, r=5, v=np.array([0.5, 0.0, 0.5]), color='red')
obj2 = Obj(np.array([7.0, 7.0, 7.0]), m=50, r=0.5, v=np.array([0.2, 0.0, -0.3]), color='white')
engine.addObject(obj1)
engine.addObject(obj2)

viz = Visualizer(engine, trail_length=1000, dim=20.0, grid=False, speedup=2, sphere_resolution=20)
viz.run(frames=1000, interval=50)
