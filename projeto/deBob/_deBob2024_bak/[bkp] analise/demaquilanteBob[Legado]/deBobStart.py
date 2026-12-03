from head import *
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

#led1, led2, led3, led4 = load()

#i = 0
#while i == 0:
	#checkup()
	#ledGreenTop.on()
	#sleep(1)
	#ledGreenTop.off()
	#sleep(1)
	#i = 1

led1 = ledGreenTop
led0 = ledRedCenter
led4 = ledGreenBotton
led2 = ledYellowLeft
led3 = ledYellowRight

checkupLedOn()
checkupLedBlink()

# A -> B -> E -> J -> M -> L -> H -> C
def fullEdge():
	led1.on()
	led2.on()
	sleep(1)
	led2.off()
	sleep(1)
	led2.on()
	sleep(1)
	led2.off()
	sleep(1)
	led2.on()
	sleep(1)
	led2.off()
	led1.off()

	led1.on()
	led3.on()
	sleep(1)
	led3.off()
	sleep(1)
	led3.on()
	sleep(1)
	led3.off()
	sleep(1)
	led3.on()
	sleep(1)
	led3.off()
	led1.off()

	led3.on()
	led1.on()
	sleep(1)
	led1.off()
	sleep(1)
	led1.on()
	sleep(1)
	led1.off()
	sleep(1)
	led1.on()
	sleep(1)
	led1.off()
	led3.off()

	led3.on()
	led4.on()
	sleep(1)
	led4.off()
	sleep(1)
	led4.on()
	sleep(1)
	led4.off()
	sleep(1)
	led4.on()
	sleep(1)
	led4.off()
	led3.off()

	led4.on()
	led3.on()
	sleep(1)
	led3.off()
	sleep(1)
	led3.on()
	sleep(1)
	led3.off()
	sleep(1)
	led3.on()
	sleep(1)
	led3.off()
	led4.off()

	led4.on()
	led2.on()
	sleep(1)
	led2.off()
	sleep(1)
	led2.on()
	sleep(1)
	led2.off()
	sleep(1)
	led2.on()
	sleep(1)
	led2.off()
	led4.off()

	led2.on()
	led4.on()
	sleep(1)
	led4.off()
	sleep(1)
	led4.on()
	sleep(1)
	led4.off()
	sleep(1)
	led4.on()
	sleep(1)
	led4.off()
	led2.off()

	led2.on()
	led1.on()
	sleep(1)
	led1.off()
	sleep(1)
	led1.on()
	sleep(1)
	led1.off()
	sleep(1)
	led1.on()
	sleep(1)
	led1.off()
	led2.off()

	turnoff()

fullEdge()