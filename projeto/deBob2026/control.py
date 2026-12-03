from time import sleep
#from mapCircuit import *
#from router import *
import router
import mapping

##########################################################################
##	Circuit Map 3x3 (minimal possible for 2D visualization with led's)	##
##																		##
##		 --A-- --B-- 			--A---B---C---D---E--					##
##		|     |     |			|	|	|	|	|	|					##
##		C     D     E			F	G	H	I	J	K					##
##		|     |     |			|	|	|	|	|	|					##
##		 --F-- --G-- 			--L---M---N---O---P--					##
##		|     |     |			|	|	|	|	|	|					##
##		H     I     J			Q	R	S	T	U	V					##
##		|     |     |			|	|	|	|	|	|					##
##		 --L-- --M-- 			--W---X---Y---Z---9--					##
##																		##
##########################################################################

#############################
##____global attributes____##

#mapLed = []

##____global attributes____##
#############################

#class Head:

##########################################
##########________METHODS________#########

def load():#not implemented, maybe insert the execution of createMap()

	return None

def createMap(mapType, tam, gpios):
	map = mapping.mapMaiden(mapType, tam, gpios)#U+1F918

	return map

#def checkup():#maybe a full checkup method implementation
	#
	#return null

def checkupLedOn(map):
	print("All LEDs light On")
	
	#17, 26, 27, 16, 22
	#createMap()

	#mapLed = map

	spotA = map[0]
	spotF = map[5]
	spotM = map[11]

	spotA[0].on()
	spotA[1].on()
	spotF[0].on()
	spotM[0].on()
	spotM[1].on()
	#to insert a interaction command
	sleep(4)

	spotA[0].off()
	spotA[1].off()
	spotF[0].off()
	spotM[0].off()
	spotM[1].off()
	sleep(2)

def checkupLedBlink(map):
	print("All LEDs blink once")

	spotA = map[0]
	spotF = map[5]
	spotM = map[11]

	spotA[0].on()
	spotA[1].on()
	spotF[0].on()
	spotM[0].on()
	spotM[1].on()
	#maybe insert a interaction command
	sleep(1)

	spotA[0].off()
	spotA[1].off()
	spotF[0].off()
	spotM[0].off()
	spotM[1].off()
	sleep(1)

def turnoff(map):#rewrite
	spotA = map[0]
	spotF = map[5]
	spotM = map[11]

	spotA[0].off()
	spotA[1].off()
	spotF[0].off()
	spotM[0].off()
	spotM[1].off()
	sleep(1)

def route(mapBob, algMethod):#to implement with switch case

	##########################
	##		algMethod		##
	##	Op.: 0 = fullEdge	##
	##	Op.: x = yyy		##
	##	Op.: k = zzz		##
	##	Op.: i = jjj		##
	##########################

	######################################
	##	 ALGMETHOD Op.: 0 = fullEdge 	##

	if algMethod == 0:
		spotsRow = router.fullEdge(mapBob)
		voyage(spotsRow)

		infiniteVoyage(spotsRow)#to remove	

	##	 ALGMETHOD Op.: 0 = fullEdge 	##
	######################################

def voyage(spotsRow):

	for spotIn in spotsRow:
		spotIn[0].on()
		blink(spotIn[1], 3)
		spotIn[0].off()

	print("Voyage Accomplished")

def infiniteVoyage(spotsRow):
	while True:
		voyage(spotsRow)

##############################
##		not_implemented		##

def forward():

	return None
def turnLeft():

	return None
def turnRight():

	return None
def backward():

	return None
def uTurn():

	return None
def obstacle():

	return None
def localizer():

	return None

##		not_implemented		##
##############################

#def route(startSpot, spotsRow, algMethod):#maybe without startSpot, only spotsRow
	#
	#return null

def blink(led, n):
	for i in range(n):
		led.on()
		sleep(1)
		led.off()
		sleep(1)

##########________METHODS________#########
##########################################
