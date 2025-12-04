import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D
from collections import deque

from util.engine import Engine
from util.object import Obj

class Visualizer:
	def __init__(self, engine, trail_length=50, dim=100.0, update=True, grid=True, focus_on_object=0, frame_rate=100, speedup=1, sphere_resolution=10, bg=None):
		self.engine = engine
		self.trail_length = trail_length
		self.frameUpdate = update
		self.trails = {} 
		self.trail_lines = {}  
		self.dim = dim
		self.focus_on_object = focus_on_object
		self.frame_rate = frame_rate
		if self.focus_on_object != 0:
			self.frame_rate = 1
		self.speedup = speedup
		
		self.sphere_resolution = sphere_resolution
		self.sphere_cache = {}
		
		for obj in engine.objects:
			self.trails[obj.identifier] = deque(maxlen=trail_length)
		
		self.fig = plt.figure(figsize=(16, 14))
		self.fig.canvas.manager.set_window_title("Gravity Simulation Visualizer")
		self.ax = self.fig.add_subplot(111, projection='3d')

		if bg is not None:
			self.bg = bg
		else:
			self.bg = '#141414'
		self.fig.patch.set_facecolor(self.bg)
		self.ax.set_facecolor(self.bg)
		self.ax.xaxis.pane.fill = False
		self.ax.yaxis.pane.fill = False
		self.ax.zaxis.pane.fill = False
		self.ax.xaxis.pane.set_edgecolor(self.bg)
		self.ax.yaxis.pane.set_edgecolor(self.bg)
		self.ax.zaxis.pane.set_edgecolor(self.bg)
		
		if grid:
			self.ax.grid(True, color='black', alpha=0.9)
		else:
			self.ax.set_axis_off()

		self.ax.set_xlim(-1 * self.dim, self.dim)
		self.ax.set_ylim(-1 * self.dim, self.dim)
		self.ax.set_zlim(-1 * self.dim, self.dim)
		self.ax.set_xticklabels([])
		self.ax.set_yticklabels([])
		self.ax.set_zticklabels([])
		self.ax.set_box_aspect([1, 1, 1])
		
		plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
		
		# Pre-generate base sphere mesh
		self._generate_base_sphere()
		
		self.spheres = []
		for obj in engine.objects:
			sphere = self._create_sphere(obj)
			self.spheres.append(sphere)
		
		for obj in engine.objects:
			line, = self.ax.plot([], [], [], alpha=0.3, linewidth=1, color=obj.color)
			self.trail_lines[obj.identifier] = line
	
	def _generate_base_sphere(self):
		res = self.sphere_resolution
		u = np.linspace(0, 2 * np.pi, res)
		v = np.linspace(0, np.pi, res)
		self.base_x = np.outer(np.cos(u), np.sin(v))
		self.base_y = np.outer(np.sin(u), np.sin(v))
		self.base_z = np.outer(np.ones(np.size(u)), np.cos(v))
	
	def _create_sphere(self, obj):
		pos = obj.position
		r = obj.radius
		x = pos[0] + r * self.base_x
		y = pos[1] + r * self.base_y
		z = pos[2] + r * self.base_z
		
		return self.ax.plot_surface(x, y, z, color=obj.color, alpha=0.8, shade=True)
	
	def init(self):
		return list(self.trail_lines.values())
	
	def update(self, frame):
		for _ in range(10 * self.speedup):
			self.engine.runSimulationStep()
		
		current_obj_ids = {obj.identifier for obj in self.engine.objects}
		
		removed_ids = set(self.trails.keys()) - current_obj_ids
		if removed_ids:
			for obj_id in removed_ids:
				if obj_id in self.trail_lines:
					self.trail_lines[obj_id].remove()
					del self.trail_lines[obj_id]
				if obj_id in self.trails:
					del self.trails[obj_id]
		
		for obj in self.engine.objects:
			if obj.identifier not in self.trails:
				self.trails[obj.identifier] = deque(maxlen=self.trail_length)
				line, = self.ax.plot([], [], [], alpha=0.3, linewidth=1, color=obj.color)
				self.trail_lines[obj.identifier] = line
		
		while self.spheres:
			self.spheres.pop().remove()
		
		for obj in self.engine.objects:
			sphere = self._create_sphere(obj)
			self.spheres.append(sphere)
			self.trails[obj.identifier].append(obj.position.copy())
			trail_deque = self.trails[obj.identifier]
			if len(trail_deque) > 1:
				trail_array = np.array(trail_deque)
				self.trail_lines[obj.identifier].set_data(trail_array[:, 0], trail_array[:, 1])
				self.trail_lines[obj.identifier].set_3d_properties(trail_array[:, 2])

		if frame % self.frame_rate == 0 and self.frameUpdate:
			self._update_view_limits()
		
		return list(self.trail_lines.values())
	
	def _update_view_limits(self):
		if self.focus_on_object == 0:
			if not self.engine.objects:
				return
			positions = np.array([obj.position for obj in self.engine.objects])
		else:
			obj = self.engine.findObject(self.focus_on_object)
			if obj is None:
				return
			positions = np.array([obj.position])
		
		if len(positions) > 0:
			margin = self.dim
			x_range = [positions[:, 0].min() - margin, positions[:, 0].max() + margin]
			y_range = [positions[:, 1].min() - margin, positions[:, 1].max() + margin]
			z_range = [positions[:, 2].min() - margin, positions[:, 2].max() + margin]
			
			self.ax.set_xlim(x_range)
			self.ax.set_ylim(y_range)
			self.ax.set_zlim(z_range)
			
			self.ax.set_box_aspect([
				x_range[1] - x_range[0],
				y_range[1] - y_range[0],
				z_range[1] - z_range[0]
			])

	def run(self, frames=1000, interval=50):
		anim = FuncAnimation(self.fig, self.update, init_func=self.init,
							frames=frames, interval=interval, blit=False)
		plt.show()