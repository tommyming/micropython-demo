# Demo app: standard MicroPython code driving a virtual 8x8 NeoPixel matrix.
# Nothing here knows about the browser — machine.py and neopixel.py bridge the APIs.
import math
from machine import Pin, Timer
import neopixel

# --- 1. Hardware setup (GP0 = LED matrix, GP1 = Next Pattern button) ---
WIDTH = 8
np = neopixel.NeoPixel(Pin(0), WIDTH * WIDTH)
btn = Pin(1, Pin.IN)

# --- 2. Sprite bitmaps & palette ---
# Legend: * star, G foliage, T trunk, . sky/snow
TREE = [
    "...**...",
    "..GGGG..",
    ".GGGGGG.",
    "..GGGG..",
    ".GGGGGG.",
    "GGGGGGGG",
    "GGGGGGGG",
    "...TT...",
]

# Legend: R wrapping paper, Y ribbon, B bow, . background
GIFT = [
    ".BB..BB.",
    "..BBBB..",
    "RRRYYRRR",
    "RRRYYRRR",
    "YYYYYYYY",
    "RRRYYRRR",
    "RRRYYRRR",
    "RRRYYRRR",
]

ORNAMENTS = [(3, 1), (2, 2), (5, 2), (4, 3), (1, 4), (6, 4), (2, 5), (5, 5), (3, 6), (6, 6)]
PALETTE = [(239, 68, 68), (250, 204, 21), (56, 189, 248), (244, 63, 94)]

# Shared animation state
tick = 0
mode_idx = 0


# --- 3. Pattern renderers (each writes RGB tuples into np for a given step) ---
def draw_tree(step, snowstorm=False):
    for y in range(WIDTH):
        for x in range(WIDTH):
            ch = TREE[y][x]
            if ch == "*":
                glow = 255 if (step % 4) < 2 else 200
                color = (255, glow, 40)
            elif ch == "G":
                color = (22, 163, 74)
            elif ch == "T":
                color = (146, 64, 14)
            else:
                flake = (x * 2 + y - step * 2) % 3 == 0 if snowstorm else (x * 3 + y - step) % 7 == 0
                color = (224, 242, 254) if flake else (6, 18, 30)
            np[y * WIDTH + x] = color

    # Twinkling ornaments overlaid on top of the tree foliage
    for i, (x, y) in enumerate(ORNAMENTS):
        if (step + i) % 3 == 0:
            np[y * WIDTH + x] = PALETTE[(step + i) % len(PALETTE)]


def draw_candy_cane(step):
    for y in range(WIDTH):
        for x in range(WIDTH):
            stripe = (x + y + step) % 4
            np[y * WIDTH + x] = (239, 68, 68) if stripe < 2 else (248, 250, 252)


def draw_fireplace(step):
    for y in range(WIDTH):
        height = 7 - y
        for x in range(WIDTH):
            # Sine wave creates flickering flames centered around columns 3-4
            flame = 4.6 - abs(x - 3.5) * 0.65 + math.sin(step * 0.7 + x * 1.4) * 1.1
            if height < 1.5:
                color = (185, 28, 28) if (x + step) % 2 == 0 else (220, 48, 16)
            elif height < flame - 1.2:
                color = (249, 115, 22)
            elif height < flame:
                color = (251, 191, 36)
            elif 1 <= x <= 6 and (x * 7 + y * 3 + step) % 19 == 0:
                color = (254, 240, 138)
            else:
                color = (12, 8, 10)
            np[y * WIDTH + x] = color


def draw_gift_box(step):
    for y in range(WIDTH):
        for x in range(WIDTH):
            ch = GIFT[y][x]
            if ch == "R":
                color = (220, 38, 38)
            elif ch in ("Y", "B"):
                shimmer = (x + y + step) % 6 == 0
                color = (254, 240, 138) if shimmer else (234, 179, 8)
            else:
                color = (10, 18, 30)
            np[y * WIDTH + x] = color


def draw_aurora(step):
    for y in range(WIDTH):
        for x in range(WIDTH):
            # Two overlapping sine waves form the drifting ribbon band
            wave = 2.8 + math.sin(x * 0.65 + step * 0.25) * 1.4 + math.sin(x * 0.35 - step * 0.15) * 0.7
            d = y - wave
            if -1.1 <= d <= 0.4:
                color = (52, 211, 153) if (x + step) % 3 == 0 else (16, 185, 129)
            elif 0.4 < d <= 1.6:
                color = (20, 184, 166)
            elif -2.3 <= d < -1.1:
                color = (139, 92, 246)
            else:
                color = (6, 12, 26)
            np[y * WIDTH + x] = color


# --- 4. Mode registry (order cycled by the GP1 button) ---
MODES = [
    ("Christmas Tree", lambda s: draw_tree(s, False)),
    ("Snowstorm", lambda s: draw_tree(s, True)),
    ("Candy Cane", draw_candy_cane),
    ("Fireplace", draw_fireplace),
    ("Gift Box", draw_gift_box),
    ("Northern Lights", draw_aurora),
]


# --- 5. Render loop & button interrupt ---
def render():
    MODES[mode_idx][1](tick)
    np.write()


def frame(t):
    global tick
    tick += 1
    render()


def next_mode(pin):
    global mode_idx
    mode_idx = (mode_idx + 1) % len(MODES)
    print(f"Mode {mode_idx + 1}/{len(MODES)}: {MODES[mode_idx][0]}")
    render()


# --- 6. Startup: attach IRQ handler and start 180 ms periodic timer ---
btn.irq(trigger=Pin.IRQ_RISING, handler=next_mode)
timer = Timer()
timer.init(period=180, mode=Timer.PERIODIC, callback=frame)
frame(timer)
print(f"Mode 1/{len(MODES)}: {MODES[0][0]}")
