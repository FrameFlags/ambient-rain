#!/usr/bin/env bash
# Composite moving FlightGear night scenery through a photoreal cabin plate.
set -euo pipefail

OUTSIDE="${1:?usage: make_flight_sample_v2.sh OUTSIDE AUDIO OUT [DURATION] [BITRATE]}"
AUDIO="${2:?missing audio}"
OUT="${3:?missing output}"
DURATION="${4:-60}"
BITRATE="${5:-}"
PLATE="assets/flight_cabin_plate.jpg"
MASK="assets/flight_window_mask.png"

VIDEO_ARGS=(-c:v libx264 -preset medium -pix_fmt yuv420p)
if [ -n "$BITRATE" ]; then
  VIDEO_ARGS+=(-b:v "$BITRATE" -maxrate "$BITRATE" -bufsize 6000k)
else
  VIDEO_ARGS+=(-crf 21)
fi

ffmpeg -y -v error \
  -stream_loop -1 -i "$OUTSIDE" \
  -loop 1 -i "$PLATE" \
  -loop 1 -i "$MASK" \
  -i "$AUDIO" \
  -filter_complex "[0:v]crop=iw:ih-60:0:60,fps=30,eq=brightness=0.0:contrast=1.1:gamma=1.05,colorchannelmixer=rr=0.65:gg=0.72:bb=1.15,eq=brightness=-0.08,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,format=yuv420p[bg];[1:v]format=yuv420p[plate];[2:v]format=gray,format=yuv420p[mask];[bg][plate][mask]maskedmerge[v]" \
  -map "[v]" -map 3:a -t "$DURATION" \
  "${VIDEO_ARGS[@]}" -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart "$OUT"

ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of default=nw=1 "$OUT"
