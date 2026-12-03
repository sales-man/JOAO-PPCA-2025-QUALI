import RPi.GPIO as GPIO
from time import sleep

#lembrar de conectar o ground no raspberry
GPIO.setmode(GPIO.BCM)

left_sensor = 17

GPIO.setup(left_sensor,GPIO.IN)

try:
    while True:
        if not GPIO.input(left_sensor):
            print("white")
        else:
            print("black")
        sleep(0.2)
except:
    GPIO.cleanup()
