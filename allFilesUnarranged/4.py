import RPi.GPIO as GPIO
import time

r1 = 17  # your relay pin
r2 = 27
GPIO.setmode(GPIO.BCM)  # or GPIO.BOARD, but be consistent
GPIO.setup(r1, GPIO.OUT)
GPIO.setup(r2, GPIO.OUT)


def on():
    GPIO.setup(r1, GPIO.OUT)
    GPIO.setup(r2, GPIO.OUT)
    GPIO.output(r1, GPIO.LOW)
    GPIO.output(r2, GPIO.LOW)
    print("Relay ON")


def off():
    GPIO.setup(r1, GPIO.IN)
    GPIO.setup(r2, GPIO.IN)
    print("Relay OFF")


def right():
    GPIO.setup(r1, GPIO.OUT)
    GPIO.setup(r2, GPIO.IN)
    GPIO.output(r1, GPIO.LOW)


def left():
    GPIO.setup(r2, GPIO.OUT)
    GPIO.setup(r1, GPIO.IN)
    GPIO.output(r2, GPIO.LOW)


while True:
    a = input()
    if a == "w":
        on()
    elif a == "s":
        off()
    elif a == "d":
        left()
    elif a == "a":
        right()
    else:
        break
GPIO.cleanup()
