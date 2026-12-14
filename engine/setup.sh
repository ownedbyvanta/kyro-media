#!/usr/bin/env bash
# One-time setup for a fresh session: Python packages and the voice model (~120 MB, from GitHub).
set -euo pipefail
cd "$(dirname "$0")"
pip install --break-system-packages -q kokoro-onnx cairocffi soundfile numpy 2>&1 | grep -v "WARNING: Running pip" || true
mkdir -p models
[ -s models/kokoro.onnx ] || curl -sSLo models/kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx
[ -s models/voices.bin ] || curl -sSLo models/voices.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
if ! fc-list | grep -i "inter" >/dev/null; then echo "warning: Inter font missing; captions fall back to another sans-serif"; fi
python3 -c "import cairocffi, kokoro_onnx, soundfile; print('setup ok')"
# display fonts used by the studio styles (all OFL)
mkdir -p ~/.fonts && cp "$(dirname "$0")/assets/fonts/"*.ttf ~/.fonts/ && fc-cache -f >/dev/null && echo "fonts ok"
