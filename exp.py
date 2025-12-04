import numpy as np
import time
from util.object import Obj
from util.engine import Engine
from util.visualizer import Visualizer

#Blackhole Experiment
engine = Engine(g_const=6.6743e-11, t=3e-10)
for i in range (1, 5):
    for j in range (1, 5):
        for k in range(1, 5):
            obj = Obj(np.array([float(i), float(j), float(k)]), m=2e25)
            engine.addObject(obj)


viz = Visualizer(engine, trail_length=30, dim=6)
viz.run(frames=1000, interval=50)