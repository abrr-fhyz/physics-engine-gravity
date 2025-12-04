import numpy as np

from util.object import Obj
from util.engine import Engine
from util.visualizer import Visualizer

#Two Blackholes in a dance
engine = Engine(g_const = 6.6743e-11, t=1e-10)
obj1 = Obj(np.array([10.0, 10.0, 10.0]), m=10e26, v=np.array([7e6, 0.0, 0.0]))
obj2 = Obj(np.array([-10.0, -10.0, -10.0]), m=10e26, v=np.array([-7e6, 0.0, 0.0]))
engine.addObject(obj1)
engine.addObject(obj2)

bg = '#3F3F3F'
viz = Visualizer(engine, trail_length=10000, dim=5.0, grid=False, sphere_resolution=20, speedup=5, bg=bg)
viz.run(frames=1000, interval=50)
