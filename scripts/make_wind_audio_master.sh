#!/usr/bin/env bash
# Cloud/local: build the 600s PCM wind audio master.
# Keep lossless until the final mux: AAC frame padding drifts over 720 loops.
set -euo pipefail
cd "$(dirname "$0")/.."

VARIANT="${VARIANT:-grass_gentle}"
MINUTES="${MINUTES:-10}"
MIX_SCRIPT="${MIX_SCRIPT:-scripts/make_field_mix.py}"
python3 "$MIX_SCRIPT" --minutes "$MINUTES" --variant "$VARIANT" \
  --out sources/wind/_mix_raw.wav
ffmpeg -y -v error -i sources/wind/_mix_raw.wav -af "lowpass=f=18000" -c:a pcm_f32le /tmp/_wind_eq.wav
# loudnorm is used here only to MEASURE true peak; the dynamics are left alone
# and a single gain adjustment follows.
TP=$(ffmpeg -hide_banner -i /tmp/_wind_eq.wav \
  -af loudnorm=I=-18:TP=-2:LRA=11:print_format=json -f null - 2>&1 \
  | grep '"input_tp"' | grep -oE -- '-?[0-9]+(\.[0-9]+)?')
[[ "$TP" =~ ^-?[0-9]+(\.[0-9]+)?$ ]] || {
  echo "ERROR: Invalid input true peak: $TP" >&2
  exit 1
}
GAIN=$(python3 -c "print(round(-2.0 - ($TP), 2))")
ffmpeg -y -v error -i /tmp/_wind_eq.wav -af "volume=${GAIN}dB" -c:a pcm_s16le audio_master_wind_600s.wav
rm -f /tmp/_wind_eq.wav sources/wind/_mix_raw.wav
ffprobe -v error -show_entries format=duration,size -of default=nw=1 audio_master_wind_600s.wav
