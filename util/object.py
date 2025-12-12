import numpy as np
from collections import deque

class Obj:
	def __init__(self, p, m = 1, r = 0.5, v = np.array([0.0, 0.0, 0.0]), color='red', objectName = None):
		self.mass = m
		self.position = p
		self.velocity = v
		self.radius = r
		self.force = np.array([0.0, 0.0, 0.0])
		self.color = color
		self.name = objectName
		self.isBlackHole = False
		self.threshold = 15
		self.previousCollisions = deque(maxlen = self.threshold * 2)

	def setID(self, idx):
		self.identifier = idx

	def recordCollision(self, otherObj):
		self.previousCollisions.append(otherObj.identifier)

	def mergeCondition(self, otherObj):
		if self.mass < otherObj.mass:
			return False
		x = otherObj.identifier
		count = sum (1 for idx in self.previousCollisions if idx == x)
		if count == self.threshold:
			return True
		else:
			return False