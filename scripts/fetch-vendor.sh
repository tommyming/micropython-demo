#!/usr/bin/env bash
# Downloads the pinned MicroPython WebAssembly runtime into vendor/ for offline demos.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
VENDOR_DIR="${ROOT_DIR}/vendor"

# Override MICROPYTHON_WASM_VERSION to test a different release.
VERSION="${MICROPYTHON_WASM_VERSION:-1.30.0-preview.323}"
BASE_URL="https://cdn.jsdelivr.net/npm/@micropython/micropython-webassembly-browser@${VERSION}"

mkdir -p "${VENDOR_DIR}"

curl -fsSL "${BASE_URL}/micropython.mjs" -o "${VENDOR_DIR}/micropython.mjs"
curl -fsSL "${BASE_URL}/micropython.wasm" -o "${VENDOR_DIR}/micropython.wasm"

echo "Fetched MicroPython WebAssembly ${VERSION} into ${VENDOR_DIR}"
