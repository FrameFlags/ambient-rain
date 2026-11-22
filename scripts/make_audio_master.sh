#!/usr/bin/env bash
# CI-only: build the 10-minute PCM thunder audio master.
# Extracted from make_layered_demo.sh so the cloud can run this in parallel
# with the video master. Kept lossless (WAV) for gap-free looping: AAC frame
# padding drifts ~23s over 720 loops, so AAC is encoded once at final mux.
set -euo pipefail
cd "$(dirname "$0")/.."

python3 scripts/make_rain_mix.py --minutes 10 --out sources/_mix_raw.wav --thunder
ffmpeg -y -v error -i sources/_mix_raw.wav -af "lowpass=f=18000" -c:a pcm_f32le /tmp/_mix_eq.wav
PEAK=$(ffmpeg -hide_banner -i /tmp/_mix_eq.wav -af loudnorm=I=-26:TP=-3:print_format=json -f null - 2>&1 \
  | grep '"input_tp"' | grep -o '[-0-9.]*')
GAIN=$(python3 -c "print(round(-1.5 - ($PEAK), 2))")
ffmpeg -y -v error -i /tmp/_mix_eq.wav -af "volume=${GAIN}dB" -c:a pcm_s16le audio_master_rain_600s.wav
rm -f /tmp/_mix_eq.wav sources/_mix_raw.wav
ffprobe -v error -show_entries format=duration,size -of default=nw=1 audio_master_rain_600s.wav
