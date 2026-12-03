
from gpiozero import LED
from time import sleep

gpio0 = 17
gpio1 = 26
gpio2 = 27
gpio3 = 16
gpio4 = 22

activeGpios = [gpio0, gpio1, gpio2, gpio3, gpio4]

ledGreenTop = LED(activeGpios[0])
ledRedCenter = LED(activeGpios[2])
ledGreenBotton = LED(activeGpios[4])
ledYellowLeft = LED(activeGpios[1])
ledYellowRight = LED(activeGpios[3])

#class Head:

def load():
    return null
def checkupLedOn():
    #while True:
    ledGreenTop.on()
    ledRedCenter.on()
    ledGreenBotton.on()
    ledYellowLeft.on()
    ledYellowRight.on()
    #to insert a interaction command
    sleep(4)

    ledGreenTop.off()
    ledRedCenter.off()
    ledGreenBotton.off()
    ledYellowLeft.off()
    ledYellowRight.off()
    sleep(2)

    #False

    #return 0

def checkupLedBlink():
    ledGreenTop.on()
    ledRedCenter.on()
    ledGreenBotton.on()
    ledYellowLeft.on()
    ledYellowRight.on()
    sleep(1)

    ledGreenTop.off()
    ledRedCenter.off()
    ledGreenBotton.off()
    ledYellowLeft.off()
    ledYellowRight.off()
    sleep(1)

#checkup()

def turnoff():
    ledGreenTop.off()
    ledRedCenter.off()
    ledGreenBotton.off()
    ledYellowLeft.off()
    ledYellowRight.off()
    #return false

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