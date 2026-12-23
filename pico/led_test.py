from machine import Pin
import neopixel
import time


LED_PIN = 0
LED_COUNT = 64
BRIGHTNESS = 16
STEP_MS = 100

pixels = neopixel.NeoPixel(Pin(LED_PIN), LED_COUNT)
colors = (
    ("red", (BRIGHTNESS, 0, 0)),
    ("green", (0, BRIGHTNESS, 0)),
    ("blue", (0, 0, BRIGHTNESS)),
)

try:
    while True:
        for name, color in colors:
            for index in range(LED_COUNT):
                pixels.fill((0, 0, 0))
                pixels[index] = color
                pixels.write()
                print(name, index)
                time.sleep_ms(STEP_MS)
finally:
    pixels.fill((0, 0, 0))
    pixels.write()
