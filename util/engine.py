import time
import math 
import numpy as np
from collections import deque
from util.object import Obj
	
class Engine:
	def __init__(self, g_const = 66.6743, e = 0.7, t = 1e-9):
		self.objects = []
		self.g_const = g_const
		self.t = t
		self.elasticity = e
		self.counter = 1
		#constants
		c = 3e8 * (self.g_const / 6.6743e-11)
		self.schwarzchild = 2 * self.g_const / (c * c)
		self.t_half = 0.5 * t
		self.t_square = t * t

	def addObject(self, obj):
		obj.setID(self.counter)
		self.schwarzchildCheck(obj, initial = True)
		self.objects.append(obj)
		self.counter += 1

	def removeObject(self, obj):
		if obj in self.objects:
			self.objects.remove(obj)

	def combineObjects(self, object1, object2):
		r = math.pow(object1.radius, 4) + math.pow(object2.radius, 4)
		r = math.pow(r, 1/4)
		m = object1.mass + object2.mass
		dist = object1.position - object2.position
		dist_scal = np.linalg.norm(dist)
		n = dist / dist_scal
		p = (object2.mass / m) * n
		object1.mass = m
		object1.radius = r
		object1.position += p
		self.removeObject(object2)
		self.schwarzchildCheck(object1)

	def schwarzchildCheck(self, object, initial = False):
		# rs = 2GM/c^2
		# c = 3e8 * (g_const/realG)
		if object.isBlackHole:
			return
		rs = self.schwarzchild * object.mass
		if object.radius <= rs:
			self.createBlackHole(object, initial)

	def createBlackHole(self, object, initial = False):
		object.color = 'black'
		object.isBlackHole = True
		if initial:
			return
		self.checkCollision()

	def fixPosition(self, object1, object2, normal, dist):
		x = (1 - dist)
		rr = object1.radius + object2.radius
		r1 = x * object1.radius / rr
		r2 = x * object2.radius / rr
		object1.position += r1 * normal
		object2.position -= r2 * normal

	def detForce(self, x1, m1, x2, m2):
		num = self.g_const * m1 * m2
		distance = x2 - x1
		scal_dist = np.linalg.norm(distance)
		unit_dist = distance / scal_dist
		f = num / (np.dot(distance, distance))
		f *= unit_dist
		return f

	def calculateForce(self):
		for obj in self.objects:
			obj.force[:] = 0.0

		lim = len(self.objects)
		for idx in range(0, lim):
			thisObj = self.objects[idx]
			for jdx in range(idx+1, lim):
				otherObj = self.objects[jdx]
				f = self.detForce(thisObj.position, thisObj.mass, otherObj.position, otherObj.mass)
				thisObj.force += f
				otherObj.force -= f

	def calculatePosition(self):
		# velocity verlet
		for thisObj in self.objects:
			acc = thisObj.force / thisObj.mass
			thisObj.velocity += self.t_half * acc 
			thisObj.position += thisObj.velocity * self.t
		self.calculateForce()
		for thisObj in self.objects:
			acc = thisObj.force / thisObj.mass
			thisObj.velocity += self.t_half * acc

	def checkCollision(self):
		for idx, thisObj in enumerate(self.objects):
			for otherObj in self.objects[idx:]:
				if thisObj is not otherObj:
					dist = thisObj.position - otherObj.position
					if np.dot(dist, dist) <= (thisObj.radius + otherObj.radius) ** 2:
						self.handleCollision(thisObj, otherObj)

	def handleCollision(self, object1, object2):
		if object1.isBlackHole and object2.isBlackHole == False:
			self.combineObjects(object1, object2)
			return
		if object2.isBlackHole and object1.isBlackHole == False:
			self.combineObjects(object2, object1)
			return
		# n = (obj1 - obj2) / |(obj1 - obj2)|
		# relVel = (v1 - v2) * n
		# e = - (v1 - v2) / (u1 - u2)
		# v1 = u1 + j/m1 (j = m*(v-u) ); v1 = u1 + j/m1 * n and v2  = u2 - j/m2 * n
		# So, e = - [(u1 - u2) + j (1/m1 + 1/m2)] / (u1 - u2)
		# e * relVel = - [relVel + j(1/m1 + 1/m2)]
		dist = object1.position - object2.position
		dist_scal = np.linalg.norm(dist)
		n = dist / dist_scal
		if dist_scal < 1.0:
			self.fixPosition(object1, object2, n, dist_scal)
		relVel = np.dot(object1.velocity - object2.velocity, n)
		if relVel > 0:
			return
		j = - (1 + self.elasticity) * relVel / (1/object1.mass + 1/object2.mass)
		temp = object1.velocity + (j/object1.mass) * n
		object1.velocity = temp
		temp2 = object2.velocity - (j/object2.mass) * n
		object2.velocity = temp2
		object1.recordCollision(object2)
		object2.recordCollision(object1)
		if object1.mergeCondition(object2):
			self.combineObjects(object1, object2)
			return
		if object2.mergeCondition(object1):
			self.combineObjects(object2, object1)
			return
		
	def findObject(self, x):
		for obj in self.objects:
			if obj.identifier == x:
				return obj
		return None

	def runSimulationStep(self):
		self.calculateForce()
		self.calculatePosition()
		self.checkCollision()