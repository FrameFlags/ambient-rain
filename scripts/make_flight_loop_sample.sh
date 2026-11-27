#!/usr/bin/env bash
# Loop a licensed flight clip by cutting at the closest matching frame pair
# and applying a very short dissolve at that seam (no reverse playback).
set -euo pipefail

CLIP="${1:?usage: make_flight_loop_sample.sh CLIP AUDIO OUT [DURATION] [BITRATE]}"
AUDIO="${2:?missing audio}"
OUT="${3:?missing output}"
DURATION="${4:-60}"
BITRATE="${5:-}"
TMP="${TMPDIR:-/tmp}/flight_seam_loop.mp4"
CROP_Y="${CROP_Y:-0}"
START="${START:-5.067}"
END="${END:-10.067}"
FADE="${FADE:-0.18}"

LOOP=$(python3 -c "print(float('$END')-float('$START'))")
OFFSET=$(python3 -c "print(float('$LOOP')-float('$FADE'))")
SF=$(python3 -c "print(round(float('$START')*30))")
EF=$(python3 -c "print(round(float('$END')*30))")
HF=$(python3 -c "print(round((float('$START')+float('$FADE'))*30))")
echo "[loop] cut ${START}s -> ${END}s | frames ${SF}..${EF} loop=${LOOP}s fade=${FADE}s offset=${OFFSET}s"

VIDEO_ARGS=(-c:v libx264 -preset medium -pix_fmt yuv420p)
if [ -n "$BITRATE" ]; then
  VIDEO_ARGS+=(-b:v "$BITRATE" -maxrate "$BITRATE" -bufsize 6000k)
else
  VIDEO_ARGS+=(-crf 21)
fi

ffmpeg -y -v error -i "$CLIP" -filter_complex \
  "[0:v]crop=iw:iw*9/16:0:${CROP_Y},scale=1920:1080,eq=brightness=0.06:contrast=1.1,fps=30,split[a][b];[a]trim=start_frame=${SF}:end_frame=${EF},setpts=PTS-STARTPTS[m];[b]trim=start_frame=${SF}:end_frame=${HF},setpts=PTS-STARTPTS[t];[m][t]xfade=transition=fade:duration=${FADE}:offset=${OFFSET},format=yuv420p[v]" \
  -map "[v]" -an -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p "$TMP"

ffmpeg -y -v error \
  -stream_loop -1 -i "$TMP" -i "$AUDIO" \
  -t "$DURATION" -map 0:v:0 -map 1:a:0 \
  "${VIDEO_ARGS[@]}" -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart "$OUT"

ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of default=nw=1 "$OUT"
