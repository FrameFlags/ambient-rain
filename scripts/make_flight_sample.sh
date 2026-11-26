#!/usr/bin/env bash
# Composite a FlightGear outside-view capture with our cabin overlay + audio bed.
set -euo pipefail

OUTSIDE="${1:?usage: make_flight_sample.sh OUTSIDE AUDIO OUT [OVERLAY] [DURATION]}"
AUDIO="${2:?missing audio}"
OUT="${3:?missing output}"
OVERLAY="${4:-assets/flight_window_frame.png}"
DURATION="${5:-60}"

ffmpeg -y -v error \
  -stream_loop -1 -i "$OUTSIDE" \
  -i "$OVERLAY" \
  -i "$AUDIO" \
  -filter_complex "[0:v]crop=iw:ih-60:0:60,fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080[v0];[1:v]format=rgba[ov];[v0][ov]overlay=0:0:shortest=1[v]" \
  -map "[v]" -map 2:a -t "$DURATION" \
  -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart "$OUT"

ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of default=nw=1 "$OUT"
