#!/usr/bin/env bash
# Build a mathematically seamless flight loop from a licensed still frame.
# The sinusoidal pan/zoom returns to its starting position at the loop boundary.
set -euo pipefail

STILL="${1:?usage: make_flight_periodic_sample.sh STILL AUDIO OUT [DURATION] [BITRATE]}"
AUDIO="${2:?missing audio}"
OUT="${3:?missing output}"
DURATION="${4:-60}"
BITRATE="${5:-}"
N=$(python3 -c "print(int(float('$DURATION')*30))")

VIDEO_ARGS=(-c:v libx264 -preset medium -pix_fmt yuv420p)
if [ -n "$BITRATE" ]; then
  VIDEO_ARGS+=(-b:v "$BITRATE" -maxrate "$BITRATE" -bufsize 6000k)
else
  VIDEO_ARGS+=(-crf 21)
fi

ffmpeg -y -v error \
  -loop 1 -i "$STILL" -i "$AUDIO" \
  -filter_complex "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,zoompan=z='1.06+0.02*sin(2*PI*on/${N})':x='(iw-iw/zoom)/2+18*sin(2*PI*on/${N})':y='(ih-ih/zoom)/2+10*cos(2*PI*on/${N})':d=1:s=1920x1080:fps=30,eq=brightness=0.04:contrast=1.08,format=yuv420p[v]" \
  -map "[v]" -map 1:a -t "$DURATION" \
  "${VIDEO_ARGS[@]}" -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart "$OUT"

ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of default=nw=1 "$OUT"
