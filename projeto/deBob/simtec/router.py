#from mapping import *
import mapping

##########################################################################
##	Circuit Map 3x3 (minimal possible for 2D visualization with led's)	##
##																		##
##		 --A-- --B-- 													##
##		|     |     |													##
##		C     D     E													##
##		|     |     |													##
##		 --F-- --G-- 													##
##		|     |     |													##
##		H     I     J													##
##		|     |     |													##
##		 --L-- --M-- 													##
##																		##
##########################################################################

#############################
##____global attributes____##

a, b, c, d, e, f, g, h, i, j, l, m = 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11

##____global attributes____##
#############################


##########################################
##########________METHODS________#########

#to develop
def defSpots():

	return None

#	A -> B -> E -> J -> M -> L -> H -> C
#	0 -> 1 -> 4 -> 9 -> 11-> 10-> 7 -> 3
def fullEdge(mapBob):#to rewrite

	spotsRow = [mapBob[a], mapBob[b], mapBob[e], mapBob[j], mapBob[m], mapBob[l], mapBob[h], mapBob[c]]
	print("Route Ok, Full Edge")

	return spotsRow

##########________METHODS________#########
##########################################