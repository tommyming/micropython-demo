# Browser shim for MicroPython's `neopixel` module.
# Mirrors an RGB framebuffer to #led-{i} DOM nodes and broadcasts frames to display.html.
import js


def _clamp(value):
    value = int(value)
    if value < 0:
        return 0
    if value > 255:
        return 255
    return value


class NeoPixel:
    # --- 1. Buffer API matching standard MicroPython NeoPixel ---
    def __init__(self, pin, n):
        self.pin = pin
        self.n = int(n)
        self.buf = [(0, 0, 0)] * self.n

    def __len__(self):
        return self.n

    def __getitem__(self, index):
        return self.buf[index]

    def __setitem__(self, index, color):
        r, g, b = color
        self.buf[index] = (_clamp(r), _clamp(g), _clamp(b))

    def fill(self, color):
        r, g, b = color
        clamped = (_clamp(r), _clamp(g), _clamp(b))
        for i in range(self.n):
            self.buf[i] = clamped

    # --- 2. Push buffered RGB values to DOM LEDs and pop-out display ---
    def write(self):
        doc = js.document
        for i, (r, g, b) in enumerate(self.buf):
            el = doc.getElementById(f"led-{i}")
            if el is None:
                continue
            if r == 0 and g == 0 and b == 0:
                el.style.backgroundColor = "#1e293b"
                el.style.boxShadow = "inset 0 2px 4px rgba(0, 0, 0, 0.6)"
            else:
                el.style.backgroundColor = f"rgb({r}, {g}, {b})"
                el.style.boxShadow = f"0 0 14px rgba({r}, {g}, {b}, 0.85)"
        # Optional hook registered by index.html for BroadcastChannel mirroring.
        if hasattr(js.window, "__broadcastLeds"):
            js.window.__broadcastLeds(",".join(f"{r},{g},{b}" for r, g, b in self.buf))
