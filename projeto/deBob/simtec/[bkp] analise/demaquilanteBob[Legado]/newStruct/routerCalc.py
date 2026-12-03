from mapCircuit import *

"""
Circuit Map 3x3 (minimal possible for 2D visualization with led's)
 --A-- --B--
|     |     |
C     D     E
|     |     |
 --F-- --G--
|     |     |
H     I     J
|     |     |
 --L-- --M--

"""

a = 0
b = 1
c = 2
d = 3
e = 4
f = 5
g = 6
h = 7
i = 8
j = 9
l = 10
m = 11

def defSpots():
	return null
# A -> B -> E -> J -> M -> L -> H -> C

def fullEdge(mapBob):

	#spotsRow = mapBob #inutil
	
	#if True:
	spotsRow = [mapBob[a], mapBob[b], mapBob[e], mapBob[j], mapBob[m], mapBob[l], mapBob[h], mapBob[c]]
	print("Route Ok, Full Edge")

	return spotsRow

	#else:
	#	spotsRow = []
	#	return spotsRow