from deBobControl import *
#from head import checkup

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

map = createLedMap()
checkupLedOn(map)
checkupLedBlink(map)
route(map, 0)

# A -> B -> E -> J -> M -> L -> H -> C
#fullEdge()

#turnoff()