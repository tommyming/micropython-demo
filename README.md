# MicroPython in WebAssembly demo

A self-contained, zero-build-step browser demo built for a 15-minute conference talk on MicroPython in WebAssembly.

## What it demonstrates

- **Offline WebAssembly runtime.** Bundles `@micropython/micropython-webassembly-browser` (`micropython.mjs` and the 419 KB `micropython.wasm`) locally in `vendor/`, with live boot-time and `.wasm` size badges.
- **Hardware-style MicroPython in the browser.** Runs `from machine import Pin, Timer` and `import neopixel` unchanged against lightweight DOM shims (`machine.py` and `neopixel.py`).
- **6 Christmas LED patterns.** Cycles through **Christmas Tree**, **Snowstorm**, **Candy Cane**, **Fireplace**, **Gift Box**, and **Northern Lights** using a single click-to-cycle `Pin.irq` button (**Next Pattern (GP1)**).
- **Live code editing.** Edit `app.py` directly in the page and click **Run** (or press `Cmd/Ctrl+Enter`) to rewrite the Emscripten virtual filesystem and reload the script with captured `stdout` and tracebacks.
- **Second-monitor projector view.** Click **Pop Out Display** to open `display.html` in a second window and mirror the 8x8 LED matrix live over `BroadcastChannel` in fullscreen (`F`).

## Project layout

```text
.
├── README.md
├── index.html          # Main UI, live app.py editor, and MicroPython loader
├── display.html        # Fullscreen pop-out LED matrix for a second monitor
├── app.py              # 6 Christmas LED patterns driven by Pin.irq and Timer
├── machine.py          # Browser shim for machine.Pin and machine.Timer
├── neopixel.py         # Browser shim for neopixel.NeoPixel + BroadcastChannel sync
├── pico/
│   ├── led_test.py     # Standalone Raspberry Pi Pico matrix hardware test
│   └── main.py         # Six-pattern Raspberry Pi Pico hardware demo
├── scripts/
│   └── fetch-vendor.sh # Re-downloads the pinned MicroPython Wasm build from jsDelivr
└── vendor/
    ├── micropython.mjs
    └── micropython.wasm
```

## Run locally

1. Start a local HTTP server from the repository root:

   ```bash
   python3 -m http.server 8000
   ```

2. Open `http://localhost:8000` in your browser.

Browsers block ES module imports over `file://` due to CORS rules and require the `application/wasm` MIME type for `.wasm` files, so a local HTTP server is required.

To re-download the pinned MicroPython WebAssembly runtime into `vendor/`, run:

```bash
./scripts/fetch-vendor.sh
```

## Raspberry Pi Pico hardware test

`pico/led_test.py` is a standalone test, not the six-pattern demo. It lights one
LED at a time in red, green, then blue, and prints its index to reveal the
matrix's wiring order. No button or particular matrix layout is required.
`pico/main.py` runs the six animated patterns on the Pico and cycles them with
a physical button.

Suggested wiring for an 8x8 WS2812B matrix:

- Connect Pico GP0 (physical pin 1) to the matrix's **DIN**, preferably through
  a 3.3 V-to-5 V logic level shifter and a series data resistor.
- Connect a momentary button between Pico GP1 (physical pin 2) and 3.3 V.
  `pico/main.py` enables GP1's internal pull-down resistor.
- Power the matrix from a suitable regulated 5 V supply rated for the matrix;
  connect the supply ground, matrix ground, and Pico GND (e.g. physical pin 3)
  together. Do not power the matrix from a GPIO pin.
- Disconnect power while wiring and check the matrix's labels and ratings first.

Install MicroPython on the Pico. First run `pico/led_test.py` (for example with
Thonny) to verify the matrix wiring order. Then copy `pico/main.py` to the Pico
as `main.py` to run the six-pattern demo. Do not copy the repository's
`machine.py` or `neopixel.py`: those are browser-only shims. The Pico firmware
must provide the `neopixel` module. The demo assumes an 8x8 matrix wired in
row-major order; adjust its drawing/index mapping if your test shows a
different order. Press the button to change patterns. Stop with Ctrl+C; the
script attempts to turn off the LEDs on exit.

## Reference

- [MicroPython WebAssembly port README](https://github.com/micropython/micropython/blob/master/ports/webassembly/README.md)
