## Overview

* `util.object` defines each object to be simulated.
* `util.engine` is the main physics engine and contains all simulation logic.
* `util.visualizer` runs the engine and visualizes gravitational interaction using Matplotlib.
* The physics engine is based on **Newtonian Mechanics**.
* `main.py` provides a simple visualization of a three-body system.

* An object requires only a mandatory `position` parameter. It can also take the following optional parameters:
  * `m` for mass, default is 1
  * `r` for radius, defalt is 0.5
  * `v` for velocity, default is [0, 0, 0]
  * `color`, default is Red
  * `objectName`, default is None.

* The engine takes:

  * `g_const` for gravitational constant scaling
  * `t` for simulation timestep
  * `e` for elasticity

* The visualizer (python) takes an engine object and optional parameters:

  * `focus_on_object`
  * `trail_length`
  * `bg`
  * `sphere_resolution`
  * `dim`
  * `update`
  * `grid`
  * `speedup`

* For a significantly faster and cleaner viewing experience, use the ThreeJS visualizer, however it lacks the fine controlling potential of the python visualizer.

