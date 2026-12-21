# MicroPython Christmas LED matrix demo

A self-contained, zero-build-step browser simulator running MicroPython in WebAssembly to drive a virtual 8x8 Christmas NeoPixel LED matrix with 6 holiday patterns (Christmas Tree, Snowstorm, Candy Cane, Fireplace, Gift Box, and Northern Lights) cycled via a single hardware button.

## Run locally

1. Clone or open this directory.
2. Start a local HTTP server:

   ```bash
   python3 -m http.server 8000
   ```

3. Open `http://localhost:8000` in your browser.

If `vendor/` is missing or you want to refresh the pinned MicroPython WebAssembly build, run `./scripts/fetch-vendor.sh`.

## What is inside

- `app.py` runs standard `machine.Pin`, `machine.Timer`, and `neopixel.NeoPixel` code that you can edit and re-run live in the browser.
- `machine.py` and `neopixel.py` bridge those hardware APIs to the browser DOM via `import js`.
- `display.html` mirrors the 8x8 LED matrix live over `BroadcastChannel` when you click **Pop Out Display** for a second monitor or projector.
- `vendor/` holds the offline MicroPython WebAssembly runtime (`micropython.mjs` and `micropython.wasm`).

## Why a local HTTP server is required

Opening `index.html` directly over `file://` will not work. Browsers block ES module imports over `file://` due to CORS restrictions, and WebAssembly streaming instantiation requires the server to send the `application/wasm` MIME type for `.wasm` files.

## Reference

- [MicroPython WebAssembly port README](https://github.com/micropython/micropython/blob/master/ports/webassembly/README.md)
