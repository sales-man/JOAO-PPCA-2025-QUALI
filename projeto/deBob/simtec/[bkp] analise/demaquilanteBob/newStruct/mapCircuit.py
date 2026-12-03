from gpiozero import LED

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

"""
gpio0 = 17
gpio1 = 26
gpio2 = 27
gpio3 = 16
gpio4 = 22
"""

"""
ioTopLed = 17
ioLeftLed = 26
ioCenterLed = 27
ioRightLed = 16
ioBottonLed = 22
"""

#ledMap = []

"""
def minLedMap3x3 (ioTopLed, ioLeftLed, ioCenterLed, ioRightLed, ioBottonLed):

	spotA = [LED(ioTopLed), LED(ioLeftLed)]
	spotB = [LED(ioTopLed), LED(ioRightLed)]
	spotC = [LED(ioLeftLed), LED(ioTopLed)]
	spotD = [LED(ioCenterLed), LED(ioTopLed)]
	spotE = [LED(ioRightLed), LED(ioTopLed)]
	spotF = [LED(ioCenterLed), LED(ioLeftLed)]
	spotG = [LED(ioCenterLed), LED(ioRightLed)]
	spotH = [LED(ioLeftLed), LED(ioBottonLed)]
	spotI = [LED(ioCenterLed), LED(ioBottonLed)]
	spotJ = [LED(ioRightLed), LED(ioBottonLed)]
	spotL = [LED(ioBottonLed), LED(ioLeftLed)]
	spotM = [LED(ioBottonLed), LED(ioRightLed)]

	ledMap = [spotA, spotB, spotC, spotD, spotE, spotF, spotG, spotH, spotI, spotJ, spotL, spotM]
	
	return ledMap
"""

def minLedMap3x3 (ioTopLed, ioLeftLed, ioCenterLed, ioRightLed, ioBottonLed):
	topL = LED(ioTopLed)
	leftL = LED(ioLeftLed)
	centerL = LED(ioCenterLed)
	rightL = LED(ioRightLed)
	bottonL = LED(ioBottonLed)

	spotA = [topL, leftL]
	spotB = [topL, rightL]
	spotC = [leftL, topL]
	spotD = [centerL, topL]
	spotE = [rightL, topL]
	spotF = [centerL, leftL]
	spotG = [centerL, rightL]
	spotH = [leftL, bottonL]
	spotI = [centerL, bottonL]
	spotJ = [rightL, bottonL]
	spotL = [bottonL, leftL]
	spotM = [bottonL, rightL]

	"""
	spotA = [LED(ioTopLed), LED(ioLeftLed)]
	spotB = [LED(ioTopLed), LED(ioRightLed)]
	spotC = [LED(ioLeftLed), LED(ioTopLed)]
	spotD = [LED(ioCenterLed), LED(ioTopLed)]
	spotE = [LED(ioRightLed), LED(ioTopLed)]
	spotF = [LED(ioCenterLed), LED(ioLeftLed)]
	spotG = [LED(ioCenterLed), LED(ioRightLed)]
	spotH = [LED(ioLeftLed), LED(ioBottonLed)]
	spotI = [LED(ioCenterLed), LED(ioBottonLed)]
	spotJ = [LED(ioRightLed), LED(ioBottonLed)]
	spotL = [LED(ioBottonLed), LED(ioLeftLed)]
	spotM = [LED(ioBottonLed), LED(ioRightLed)]
	"""

	ledMap = [spotA, spotB, spotC, spotD, spotE, spotF, spotG, spotH, spotI, spotJ, spotL, spotM]
	
	return ledMap

