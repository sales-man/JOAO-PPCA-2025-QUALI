import RPi.GPIO as GPIO
from time import sleep

#lembrar de conectar o ground no raspberry
in1 = 17
in2 = 27
en = 4
temp1=1

GPIO.setmode(GPIO.BCM)
GPIO.setup(in1,GPIO.OUT)
GPIO.setup(in2,GPIO.OUT)
GPIO.setup(en,GPIO.OUT)
GPIO.output(in1,GPIO.LOW)
GPIO.output(in2,GPIO.LOW)
p=GPIO.PWM(en,100)

p.start(25)

GPIO.output(in1,GPIO.HIGH)
GPIO.output(in2,GPIO.LOW)