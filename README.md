## Overview

* `util.object` defines each object to be simulated.
* `util.engine` is the main physics engine and contains all simulation logic.
* `util.visualizer` runs the engine and visualizes gravitational interaction using Matplotlib.
* The physics engine is based on **Newtonian Mechanics**.
* `main.py` provides a simple visualization of a three-body system.
* The engine takes:

  * `g_const` for gravitational constant scaling
  * `t` for simulation timestep
  * `e` for elasticity
* The visualizer takes an engine object and optional parameters:

  * `focus_on_object`
  * `trail_length`
  * `bg`
  * `sphere_resolution`
  * `dim`
  * `update`
  * `grid`
  * `speedup`

