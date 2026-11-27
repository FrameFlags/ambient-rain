#!/usr/bin/env bash
# Loop a licensed real-world flight clip with a cross-dissolve at the seam
# (no reverse playback), then mux the flight audio bed.
set -euo pipefail

CLIP="${1:?usage: make_flight_loop_sample.sh CLIP AUDIO OUT [DURATION] [BITRATE]}"
AUDIO="${2:?missing audio}"
OUT="${3:?missing output}"
DURATION="${4:-60}"
BITRATE="${5:-}"
TMP="${TMPDIR:-/tmp}/flight_crossfade_loop.mp4"
CROP_Y="${CROP_Y:-0}"

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$CLIP")
FADE=$(python3 -c "d=float('$DUR'); print(min(2.0, d/3))")
MAIN=$(python3 -c "d=float('$DUR'); f=float('$FADE'); print(d-f)")
OFFSET=$(python3 -c "d=float('$DUR'); f=float('$FADE'); print(d-2*f)")
echo "[loop] source=${DUR}s fade=${FADE}s loop=${MAIN}s offset=${OFFSET}s"

ffmpeg -y -v error -i "$CLIP" -filter_complex \
  "[0:v]crop=iw:iw*9/16:0:${CROP_Y},scale=1920:1080,eq=brightness=0.06:contrast=1.1,fps=30,split[a][b];[a]trim=start=0:end=${MAIN},setpts=PTS-STARTPTS[m];[b]trim=start=0:end=${FADE},setpts=PTS-STARTPTS[t];[m][t]xfade=transition=fade:duration=${FADE}:offset=${OFFSET},format=yuv420p[v]" \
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
