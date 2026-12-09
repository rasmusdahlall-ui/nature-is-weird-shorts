#!/bin/sh
# Offline voiceover: Kokoro (Apache-2.0) via kokoro-onnx. Voice used: am_michael, speed 0.82 (~135–150 wpm overall incl. pauses).
set -e
mkdir -p /home/claude/tts && cd /home/claude/tts
pip install --break-system-packages -q kokoro-onnx soundfile
[ -f voices-v1.0.bin ] || curl -sSL -o voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
[ -f kokoro-v1.0.onnx ] || curl -sSL -o kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
