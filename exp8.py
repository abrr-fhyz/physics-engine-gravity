import numpy as np

from util.object import Obj
from util.engine import Engine
from util.visualizer import Visualizer
from threeJS.webServer import run_server

engine = Engine(g_const=66.743, t=1e-10)
#Jovian System

objJ = Obj(np.array([0.0, 0.0, 0.0]), m=1.898e21, r=69.911, color='#d4ae7e', objectName="Jupiter")
obj_io = Obj(np.array([421.7, 0.0, 0.0]), m=8.93e16, r=1.8216, v=np.array([0.0, 17.3e9, 0.0]), color='#f4d35e', objectName="Io")
obj_europa = Obj(np.array([671.0, 0.0, 0.0]), m=4.80e16, r=1.5608, v=np.array([0.0, 13.7e9, 0.0]), color='#cfe8ff', objectName="Europa")
obj_ganymede = Obj(np.array([1070.4, 0.0, 0.0]), m=1.4819e17, r=2.634, v=np.array([0.0, 10.9e9, 0.0]), color='#c2c0b4', objectName="Ganymede")
obj_callisto = Obj(np.array([1882.7, 0.0, 0.0]), m=1.0759e17, r=2.410, v=np.array([0.0, 8.2e9, 0.0]), color='#8f7351', objectName="Calisto")

engine.addObject(objJ)
engine.addObject(obj_io)
engine.addObject(obj_europa)
engine.addObject(obj_ganymede)
engine.addObject(obj_callisto)

#viz = Visualizer(engine, trail_length=10000000, dim=1900.0, update=False, grid=False, speedup=5)
#viz.run(frames=1000, interval=50)

run_server(engine, port = 5000)
