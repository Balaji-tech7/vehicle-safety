import RPi.GPIO as GPIO

class MQ135Digital:
    def __init__(self, gpio_pin):
        self.gpio_pin = gpio_pin
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.gpio_pin, GPIO.IN)

    def read(self):
        return bool(GPIO.input(self.gpio_pin))
