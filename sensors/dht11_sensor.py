import Adafruit_DHT

class DHT11Sensor:
    def __init__(self, gpio_pin):
        self.gpio_pin = gpio_pin
        self.sensor = Adafruit_DHT.DHT11

    def read(self):
        humidity, temperature = Adafruit_DHT.read_retry(self.sensor, self.gpio_pin)
        return temperature, humidity
