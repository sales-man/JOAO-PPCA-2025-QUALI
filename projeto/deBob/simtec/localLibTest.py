

##########################################
##########________METHODS________#########

class LED:
	component = "LED"
	light = "is Off"

	def __init__(self, gpio):
		self.gpio = gpio

	def on(self):
		self.light = "is On"
		print(self.gpio , ", " , self.light)

	def off(self):
		self.light = "is Off"
		print(self.gpio , ", " , self.light)
		

##########________METHODS________#########
##########################################
