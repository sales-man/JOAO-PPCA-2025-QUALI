from gpiozero import LED
from time import sleep

#############################
##____global attributes____##

led1 = LED(17)
led0 = LED(27)
led4 = LED(22)
led2 = LED(26)
led3 = LED(16)

##____global attributes____##
#############################


##########################################
##########________METHODS________#########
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

def infiniteFullEdge():
	while True:
		fullEdge()

##########________METHODS________#########
##########################################


#############################
##__execution code__begin__##

fullEdge()

##___execution code___end__##
#############################