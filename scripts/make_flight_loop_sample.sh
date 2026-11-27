#!/usr/bin/env bash
# Loop a licensed real-world flight clip (ping-pong) with the flight audio bed.
set -euo pipefail

CLIP="${1:?usage: make_flight_loop_sample.sh CLIP AUDIO OUT [DURATION] [BITRATE]}"
AUDIO="${2:?missing audio}"
OUT="${3:?missing output}"
DURATION="${4:-60}"
BITRATE="${5:-}"
TMP="${TMPDIR:-/tmp}/flight_pingpong.mp4"
CROP_Y="${CROP_Y:-0}"

ffmpeg -y -v error -i "$CLIP" -filter_complex \
  "[0:v]crop=iw:iw*9/16:0:${CROP_Y},scale=1920:1080,eq=brightness=0.06:contrast=1.1,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0,format=yuv420p[v]" \
  -map "[v]" -an -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p "$TMP"

VIDEO_ARGS=(-c:v libx264 -preset medium -pix_fmt yuv420p)
if [ -n "$BITRATE" ]; then
  VIDEO_ARGS+=(-b:v "$BITRATE" -maxrate "$BITRATE" -bufsize 6000k)
else
  VIDEO_ARGS+=(-crf 21)
fi

ffmpeg -y -v error \
  -stream_loop -1 -i "$TMP" -i "$AUDIO" \
  -t "$DURATION" -map 0:v:0 -map 1:a:0 \
  "${VIDEO_ARGS[@]}" -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart "$OUT"

ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of default=nw=1 "$OUT"
