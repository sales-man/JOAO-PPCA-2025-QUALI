from time import sleep
#from mapCircuit import *
from routerCalc import *

"""
Circuit Map 3x3 (minimal possible for 2D visualization with led's)
 --A-- --B-- 			--A---B---C---D---E--
|     |     |			|	|	|	|	|	|
C     D     E			F	G	H	I	J	K
|     |     |			|	|	|	|	|	|
 --F-- --G-- 			--L---M---N---O---P--
|     |     |			|	|	|	|	|	|
H     I     J			Q	R	S	T	U	V
|     |     |			|	|	|	|	|	|
 --L-- --M-- 			--W---X---Y---Z---9--

"""
#mapLed = []

#class Head:

#not implemented, maybe insert the execution of createMap()
def load():

	return null

def createLedMap():
	map = minLedMap3x3(17, 26, 27, 16, 22)
	return map

#maybe a full checkup method implementation
#def checkup():
	#
	#return null

"""
def checkupLedOn():
	#createMap()

	#17, 26, 27, 16, 22
	mapLed = minLedMap3x3(17, 26, 27, 16, 22)

	mapLed[0].[0].on()
	mapLed[2].[0].on()
	mapLed[3].[0].on()
	mapLed[4].[0].on()
	mapLed[10].[0].on()
	#to insert a interaction command
	sleep(4)

	#mapLed[0][1].on()
	#mapLed[1][0].on()
	#mapLed[1][1].on()

	mapLed[0].[0].off()
	mapLed[2].[0].off()
	mapLed[3].[0].off()
	mapLed[4].[0].off()
	mapLed[10].[0].off()
	sleep(2)

	#mapLed[0][1].off()
	#mapLed[1][0].off()
	#mapLed[1][1].off()
	#return 0
"""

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

"""
def checkupLedBlink():
	print("All LEDs blink once")

	#17, 26, 27, 16, 22
	#createMap()


	mapLed[0].[0].on()
	mapLed[2].[0].on()
	mapLed[3].[0].on()
	mapLed[4].[0].on()
	mapLed[10].[0].on()
	sleep(1)

	mapLed[0].[0].off()
	mapLed[2].[0].off()
	mapLed[3].[0].off()
	mapLed[4].[0].off()
	mapLed[10].[0].off()
	sleep(1)
"""

def checkupLedBlink(map):
	print("All LEDs blink once")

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
	#maybe insert a interaction command
	sleep(1)

	spotA[0].off()
	spotA[1].off()
	spotF[0].off()
	spotM[0].off()
	spotM[1].off()
	sleep(1)

"""
def turnoff():
	mapLed[0].[0].off()
	mapLed[2].[0].off()
	mapLed[3].[0].off()
	mapLed[4].[0].off()
	mapLed[10].[0].off()

	#return false
"""

def turnoff(map):
	spotA = map[0]
	spotF = map[5]
	spotM = map[11]

	spotA[0].off()
	spotA[1].off()
	spotF[0].off()
	spotM[0].off()
	spotM[1].off()
	sleep(1)

#not implemented
#
def forward():

	return null
def turnLeft():

	return null
def turnRight():

	return null
def backward():

	return null
def uTurn():

	return null
def obstacle():

	return null
def localizer():

	return null
#

#maybe without startSpot, only spotRow
#def route(startSpot, spotsRow, algMethod):
	#
	#return null

#ALGMETHOD
#			Op.: 0 = fullEdge
#			Op.: x = yyy
#			Op.: k = zzz
#			Op.: i = jjj
#to implement with 'case'
def route(mapBob, algMethod):

	#METHOD 0 _ fullEdge
	if algMethod == 0:
		spotsRow = fullEdge(mapBob)
		#spotIn = spotsRow[0]

		#while i <= 11, i++:
		for spotIn in spotsRow:
			#spotIn = spotsRow[i]
			spotIn[0].on()
			blink3(spotIn[1])
			spotIn[0].off()
			#i = i + 1
			#spotIn = spotsRow[i]

	print("Voyage Accomplished")

	infiniteEdge(spotsRow)

def infiniteEdge(spotsRow):
	i = 1

	while True:		
		print("Infinite Edge round: ", i)

		for spotIn in spotsRow:
			#spotIn = spotRow[i]
			#spotIn[0].on()
			#spotIn = spotsRow[i]
			spotIn[0].on()
			blink3(spotIn[1])
			spotIn[0].off()

			#if i == spotsRow.length()
			"""
			if i != 11:
				i++
				spotIn = spotsRow[i]

			else:
				i = 0
				spotIn = spotsRow[11]
				print('Ok')
			"""
		i += 1

def blink3(led):
	for i in range(3):
		led.on()
		sleep(1)
		led.off()
		sleep(1)
