#import RPi.GPIO as GPIO
from time import sleep

#lembrar de conectar o ground no raspberry
GPIO.setmode(GPIO.BCM)

sensor_left = 5
sensor_centerLeft = 6
sensor_centerRight = 26
sensor_right = 16

motor_enA = 13
motor_in1 = 23
motor_in2 = 24
motor_enB = 12
motor_in3 = 27
motor_in4 = 17

GPIO.setup(sensor_left,GPIO.IN)
GPIO.setup(sensor_centerLeft,GPIO.IN)
GPIO.setup(sensor_centerRight,GPIO.IN)
GPIO.setup(sensor_right,GPIO.IN)

GPIO.setup(motor_in1,GPIO.OUT)
GPIO.setup(motor_in2,GPIO.OUT)
GPIO.setup(motor_enA,GPIO.OUT)
GPIO.setup(motor_in3,GPIO.OUT)
GPIO.setup(motor_in4,GPIO.OUT)
GPIO.setup(motor_enB,GPIO.OUT)

GPIO.output(motor_in1,GPIO.LOW)
GPIO.output(motor_in2,GPIO.LOW)
GPIO.output(motor_in3,GPIO.LOW)
GPIO.output(motor_in4,GPIO.LOW)

p1=GPIO.PWM(motor_enA,100)
p2=GPIO.PWM(motor_enB,100)

#p1.start(25)
#p2.start(25)

#GPIO.output(motor_in1,GPIO.HIGH)
#GPIO.output(motor_in2,GPIO.LOW)
#GPIO.output(motor_in3,GPIO.HIGH)
#GPIO.output(motor_in4,GPIO.LOW)

def lineFollow():
    try:
        while True:
            if not GPIO.input(sensor_centerLeft) and not GPIO.input(sensor_centerRight):
                print("all white")
                p1.start(50)
                p2.start(50)

                GPIO.output(motor_in1,GPIO.HIGH)
                GPIO.output(motor_in2,GPIO.LOW)
                GPIO.output(motor_in3,GPIO.HIGH)
                GPIO.output(motor_in4,GPIO.LOW)
                
            elif not GPIO.input(sensor_centerRight) and GPIO.input(sensor_centerLeft):
                print("left black")
                p1.start(40)
                p2.start(40)
                GPIO.output(motor_in1,GPIO.HIGH)
                GPIO.output(motor_in2,GPIO.LOW)
                GPIO.output(motor_in3,GPIO.LOW)
                GPIO.output(motor_in4,GPIO.LOW)
            
            elif not GPIO.input(sensor_centerLeft) and GPIO.input(sensor_centerRight):
                print("right black")
                p1.start(40)
                p2.start(40)
                GPIO.output(motor_in1,GPIO.LOW)
                GPIO.output(motor_in2,GPIO.LOW)
                GPIO.output(motor_in3,GPIO.HIGH)
                GPIO.output(motor_in4,GPIO.LOW)
            
            else:
                print("all black")
                GPIO.output(motor_in1,GPIO.LOW)
                GPIO.output(motor_in2,GPIO.LOW)
                GPIO.output(motor_in3,GPIO.LOW)
                GPIO.output(motor_in4,GPIO.LOW)
            sleep(0.1)
    except:
        GPIO.cleanup()