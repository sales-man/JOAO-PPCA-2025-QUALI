#from gpiozero import LED
import localLibTest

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

#ioTopLed = 17
#ioLeftLed = 26
#ioCenterLed = 27
#ioRightLed = 16
#ioBottonLed = 22

##____global attributes____##
#############################


##########################################
##########________METHODS________#########

#U+1F918
def mapMaiden(mapType, tam, gpios):

	##########################
	##		mapType			##
	##	Op.: 0 = LEDmap		##
	##	Op.: x = yyy		##
	##	Op.: k = zzz		##
	##	Op.: i = jjj		##
	##########################

	##############################
	##	MAPTYPE Op.: 0 = LEDmap ##

	if mapType == 0:
		map = createLedMap(tam, gpios)

	##	MAPTYPE Op.: 0 = LEDmap ##
	##############################

	return map#if implemented with OO, each return returns a object of diferent 'map' class

def createLedMap(tam, gpios):#to review

	ledMap = ledMap3x3(gpios[0], gpios[1], gpios[2], gpios[3], gpios[4])#to rewrite, to automatic size creation

	return ledMap

def ledMap3x3 (ioTopLed, ioLeftLed, ioCenterLed, ioRightLed, ioBottonLed):#to remove

	topL, leftL = localLibTest.LED(ioTopLed), localLibTest.LED(ioLeftLed)
	centerL = localLibTest.LED(ioCenterLed)
	rightL, bottonL = localLibTest.LED(ioRightLed), localLibTest.LED(ioBottonLed)

	spotA, spotB = [topL, leftL], [topL, rightL]
	spotC, spotD, spotE = [leftL, topL], [centerL, topL], [rightL, topL]
	spotF, spotG = [centerL, leftL], [centerL, rightL]
	spotH, spotI, spotJ = [leftL, bottonL], [centerL, bottonL], [rightL, bottonL]
	spotL, spotM = [bottonL, leftL], [bottonL, rightL]

	ledMap3x3 = [spotA, spotB, spotC, spotD, spotE, spotF, spotG, spotH, spotI, spotJ, spotL, spotM]
	
	return ledMap3x3

##########________METHODS________#########
##########################################
