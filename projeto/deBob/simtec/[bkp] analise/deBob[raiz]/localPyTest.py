from localLibTest import LED

#############################
##____global attributes____##

a, b, c, d, e, f, g, h, i, j, l, m = 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11

vector = [a, b, c, d, e, f, g, h, i, j, l, m]

topL, leftL, centerL, rightL, bottonL = LED(17), LED(26), LED(27), LED(16), LED(22)#comment test

spotA, spotB = [topL, leftL], [topL, rightL]
spotC, spotD, spotE = [leftL, topL], [centerL, topL], [rightL, topL]
spotF, spotG = [centerL, leftL], [centerL, rightL]
spotH, spotI, spotJ = [leftL, bottonL], [centerL, bottonL], [rightL, bottonL]
spotL, spotM = [bottonL, leftL], [bottonL, rightL]

##____global attributes____##
#############################


##########################################
##########________METHODS________#########

#🤘
def forStruct1(tam, vectorFor):#🤘

	for i in vectorFor:
		print(i)

	print(tam)

def whileStruct1():
	i = 1

	while True:
		print("Infinite Edge round: ", i)
		i += 1

##########________METHODS________#########
##########################################


#############################
##__execution code__begin__##

#whileStruct1()
forStruct1('3x3', [17, 26, 27, 16, 22])
print("#🤘")

#print(centerL.gpio)
#to implement
#sleep(1)

#print(spotG[1].gpio)
#to implement
#sleep(1)

##___execution code___end__##
#############################