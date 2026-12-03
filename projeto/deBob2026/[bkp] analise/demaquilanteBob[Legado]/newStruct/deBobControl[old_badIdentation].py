
    from time import sleep
    #from mapCircuit import *
    from routerCalc import *

    mapLed = []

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

    #class Head:

    def load():
        return null

    def checkupLedOn():
        #17, 26, 27, 16, 22
        mapLed = minLedMap3x3(17, 26, 27, 16, 22)
        mapLed[0][0].on()
        mapLed[2][0].on()
        mapLed[3][0].on()
        mapLed[4][0].on()
        mapLed[10][0].on()
        """
        #mapLed[0][1].on()
        #mapLed[1][0].on()
        #mapLed[1][1].on()
        """
        #to insert a interaction command
        sleep(4)
        mapLed[0][0].off()
        mapLed[2][0].off()
        mapLed[3][0].off()
        mapLed[4][0].off()
        mapLed[10][0].off()
        sleep(2)

        #mapLed[0][1].off()
        #mapLed[1][0].off()
        #mapLed[1][1].off()
        #return 0

    #checkup()

    def checkupLedBlink():
        #17, 26, 27, 16, 22
        createMap()
        mapLed[0][0].on()
        mapLed[2][0].on()
        mapLed[3][0].on()
        mapLed[4][0].on()
        mapLed[10][0].on()
        sleep(1)
        mapLed[0][0].off()
        mapLed[2][0].off()
        mapLed[3][0].off()
        mapLed[4][0].off()
        mapLed[10][0].off()
        sleep(1)

    def turnoff():
        mapLed[0][0].off()
        mapLed[2][0].off()
        mapLed[3][0].off()
        mapLed[4][0].off()
        mapLed[10][0].off()
        #return false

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



    def createMap():
        #to develop
        mapLed = minLedMap3x3(17, 26, 27, 16, 22)

    #maybe without startSpot, only spotRow
    def route(startSpot, spotRow, algMethod):
        return null

    #algMethod 0 = fullEdge
    #algMethod x = yyy
    #algMethod x = yyy
    #algMethod x = yyy
    def route(mapBob, algMethod):
        spotRow = []

        #method 0 _ fullEdge
        if algMethod == 0:
            spotsRow = fullEdge(mapBob)
            i = 0
            spotIn = spotsRow[i]
            

            while i < 12:            
                spotIn[0].on()
                blink3(spotIn[1])
                spotIn = spotsRow[i]

    def infiniteEdge(spotsRow):
        i = 0
        spotIn = spotsRow[i]
        

        #while spotsRow[0] to spotsRow.length():
        while i < 12:        
            spotIn[0].on()
            blink3(spotIn[1])
            spotIn[0].off()
            i++

            #if i == spotsRow.length()
            if i < 12:
                i = 0

            spotIn = spotsRow[i]

    def blink3(led):
        i = 0
        while i < 3:
            led.on()
            led.off()
            i++  