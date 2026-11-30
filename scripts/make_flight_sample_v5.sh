#!/usr/bin/env bash
# Reference-shaped three-window cabin + panning FlightGear city-lights background.
set -euo pipefail

BG="${1:?usage: make_flight_sample_v5.sh BG AUDIO OUT [DURATION] [BITRATE]}"
AUDIO="${2:?missing audio}"
OUT="${3:?missing output}"
DURATION="${4:-60}"
BITRATE="${5:-}"
PLATE="assets/flight_cabin_plate_v2.jpg"
MASK="assets/flight_window_mask_v2.png"

VIDEO_ARGS=(-c:v libx264 -preset medium -pix_fmt yuv420p)
if [ -n "$BITRATE" ]; then
  VIDEO_ARGS+=(-b:v "$BITRATE" -maxrate "$BITRATE" -bufsize 6000k)
else
  VIDEO_ARGS+=(-crf 21)
fi

ffmpeg -y -v error \
  -stream_loop -1 -i "$BG" \
  -loop 1 -i "$PLATE" \
  -loop 1 -i "$MASK" \
  -i "$AUDIO" \
  -filter_complex "[0:v]crop=iw:ih-60:0:60,fps=30,scale=2400:1350:force_original_aspect_ratio=increase,crop=1500:900:x='(iw-ow)*min(t/60\\,1)':y=450,eq=brightness=0.10:contrast=1.2:gamma=1.4,colorchannelmixer=rr=1.4:gg=1.05:bb=0.65,scale=1920:1080,format=yuv420p[bg];[1:v]format=yuv420p[plate];[2:v]format=gray,format=yuv420p[mask];[bg][plate][mask]maskedmerge[v]" \
  -map "[v]" -map 3:a -t "$DURATION" \
  "${VIDEO_ARGS[@]}" -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart "$OUT"

ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of default=nw=1 "$OUT"
