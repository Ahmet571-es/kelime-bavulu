#!/bin/bash
# Kelime Bavulu — ses araçlarının kurulumu (her yeni sohbette bir kez). Modeller depoya girmez: /home/claude/modeller
set -e
pip install --break-system-packages -q kokoro-onnx sherpa-onnx cmudict lemminflect 2>&1 | grep -v -i warning || true
M=${KB_MODEL:-/home/claude/modeller}
mkdir -p "$M" && cd "$M"
[ -f kokoro-v1.0.onnx ] || curl -sSL -o kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f voices-v1.0.bin ]  || curl -sSL -o voices-v1.0.bin  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
if [ ! -f sherpa-onnx-whisper-small.en/small.en-encoder.onnx ]; then
  curl -sSL -o whisper.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.en.tar.bz2
  tar xjf whisper.tar.bz2 && rm whisper.tar.bz2
fi
which ffmpeg >/dev/null || { echo "ffmpeg yok"; exit 1; }
ls -la "$M" "$M/sherpa-onnx-whisper-small.en" | head -20
echo "KURULUM TAMAM"
