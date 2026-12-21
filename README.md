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
└── micropython-wasm-demo/
    ├── index.html          # Main UI, live app.py editor, and MicroPython loader
    ├── display.html        # Fullscreen pop-out LED matrix for a second monitor
    ├── app.py              # 6 Christmas LED patterns driven by Pin.irq and Timer
    ├── machine.py          # Browser shim for machine.Pin and machine.Timer
    ├── neopixel.py         # Browser shim for neopixel.NeoPixel + BroadcastChannel sync
    ├── scripts/
    │   └── fetch-vendor.sh # Re-downloads the pinned MicroPython Wasm build from jsDelivr
    ├── vendor/
    │   ├── micropython.mjs
    │   └── micropython.wasm
    └── README.md
```

## Run locally

1. Enter the demo directory:

   ```bash
   cd micropython-wasm-demo
   ```

2. Start a local HTTP server:

   ```bash
   python3 -m http.server 8000
   ```

3. Open `http://localhost:8000` in your browser.

Browsers block ES module imports over `file://` due to CORS rules and require the `application/wasm` MIME type for `.wasm` files, so a local HTTP server is required.

To re-download the pinned MicroPython WebAssembly runtime into `vendor/`, run:

```bash
./micropython-wasm-demo/scripts/fetch-vendor.sh
```

## Reference

- [MicroPython WebAssembly port README](https://github.com/micropython/micropython/blob/master/ports/webassembly/README.md)
