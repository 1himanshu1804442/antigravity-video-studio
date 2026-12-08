#!/usr/bin/env bash
set -euo pipefail

echo "=== 1. Checking FFmpeg ==="
if ! command -v ffmpeg >/dev/null 2>&1; then
  if command -v brew >/dev/null 2>&1; then
    brew install ffmpeg
  else
    echo "Please install ffmpeg via your OS package manager (e.g. apt install ffmpeg)."
    exit 1
  fi
fi

echo "=== 2. Checking Node.js & HyperFrames CLI ==="
command -v node >/dev/null 2>&1 || { echo "Node.js >= 22.19 is required."; exit 1; }
node -v
if ! command -v hyperframes >/dev/null 2>&1; then
  npm install -g hyperframes
fi

echo "=== 3. Ensuring HyperFrames Headless Browser ==="
hyperframes browser ensure

echo "=== 4. Installing Python Dependencies ==="
PYTHON_BIN="$(command -v python3 || command -v python)"
"$PYTHON_BIN" -m pip install --upgrade faster-whisper numpy Pillow google-api-python-client yt-dlp edge-tts

echo "=== 5. Verifying Full Environment ==="
ffmpeg -version | head -n 2
hyperframes doctor --json
"$PYTHON_BIN" -c "import faster_whisper, numpy, PIL, googleapiclient, yt_dlp, edge_tts; print('Python dependencies OK')"
echo "Setup complete!"
