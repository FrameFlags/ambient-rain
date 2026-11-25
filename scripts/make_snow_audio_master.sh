#!/usr/bin/env bash
# Cloud/local: build the 600s PCM snowfall audio master (single CC0 layer).
# Lossless until the final mux; loudnorm only measures, gain is applied once.
set -euo pipefail
cd "$(dirname "$0")/.."

VARIANT="${VARIANT:-single}"
MINUTES="${MINUTES:-10}"
MIX_SCRIPT="${MIX_SCRIPT:-scripts/make_snow_mix.py}"
python3 "$MIX_SCRIPT" --minutes "$MINUTES" --variant "$VARIANT" \
  --out sources/snow/_snow_raw.wav
ffmpeg -y -v error -i sources/snow/_snow_raw.wav -c:a pcm_f32le /tmp/_snow_eq.wav
TP=$(ffmpeg -hide_banner -i /tmp/_snow_eq.wav \
  -af loudnorm=I=-18:TP=-2:LRA=11:print_format=json -f null - 2>&1 \
  | grep '"input_tp"' | grep -oE -- '-?[0-9]+(\.[0-9]+)?')
[[ "$TP" =~ ^-?[0-9]+(\.[0-9]+)?$ ]] || {
  echo "ERROR: Invalid input true peak: $TP" >&2
  exit 1
}
GAIN=$(python3 -c "print(round(-2.0 - ($TP), 2))")
ffmpeg -y -v error -i /tmp/_snow_eq.wav -af "volume=${GAIN}dB" \
  -c:a pcm_s16le audio_master_snow_600s.wav
rm -f /tmp/_snow_eq.wav sources/snow/_snow_raw.wav
ffprobe -v error -show_entries format=duration,size -of default=nw=1 audio_master_snow_600s.wav
