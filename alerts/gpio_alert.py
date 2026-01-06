import RPi.GPIO as GPIO

class GPIOAlert:
    def __init__(self, buzzer_pin, red_led_pin, green_led_pin):
        self.buzzer_pin = buzzer_pin
        self.red_led_pin = red_led_pin
        self.green_led_pin = green_led_pin

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.buzzer_pin, GPIO.OUT)
        GPIO.setup(self.red_led_pin, GPIO.OUT)
        GPIO.setup(self.green_led_pin, GPIO.OUT)

        self.buzzer = GPIO.PWM(self.buzzer_pin, 800)

    def normal(self):
        GPIO.output(self.green_led_pin, GPIO.HIGH)
        GPIO.output(self.red_led_pin, GPIO.LOW)
        self.buzzer.stop()

    def alert(self):
        GPIO.output(self.green_led_pin, GPIO.LOW)
        GPIO.output(self.red_led_pin, GPIO.HIGH)
        self.buzzer.start(50)
