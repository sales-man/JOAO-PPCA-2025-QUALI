#from head import checkup
import control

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
##__execution code__begin__##

map = control.createMap(0, '3x3', [17, 26, 27, 16, 22])
control.checkupLedOn(map)
control.checkupLedBlink(map)
control.route(map, 0)

# A -> B -> E -> J -> M -> L -> H -> C
#fullEdge()

#turnoff()

##___execution code___end__##
#############################
