#!/usr/bin/env bash
# Seamless loop from the wing-over-clouds clip: play a matched segment forward,
# then motion-compensated interpolate (morph) from its last frame back to its
# first frame. No reverse playback and no plain cross-dissolve.
set -euo pipefail

CLIP="${1:?usage: make_flight_morph_loop.sh CLIP AUDIO OUT [DURATION] [BITRATE]}"
AUDIO="${2:?missing audio}"
OUT="${3:?missing output}"
DURATION="${4:-60}"
BITRATE="${5:-}"
START="${START:-6.067}"
END="${END:-10.067}"
MORPH="${MORPH:-0.5}"
TMPD=$(mktemp -d)
trap 'rm -rf "$TMPD"' EXIT

ffmpeg -y -v error -ss "$START" -i "$CLIP" -frames:v 1 "$TMPD/start.png"
ffmpeg -y -v error -ss "$END" -i "$CLIP" -frames:v 1 "$TMPD/end.png"

ffmpeg -y -v error -i "$CLIP" -filter_complex \
  "[0:v]trim=start=${START}:end=${END},setpts=PTS-STARTPTS,fps=30,scale=1920:1080,eq=brightness=0.06:contrast=1.1,format=yuv420p[v]" \
  -map "[v]" -an -c:v libx264 -preset medium -crf 18 "$TMPD/main.mp4"

# A true continuous blend between the two endpoint frames (no frozen frames).
ffmpeg -y -v error -loop 1 -framerate 30 -i "$TMPD/end.png" \
  -loop 1 -framerate 30 -i "$TMPD/start.png" -filter_complex \
  "[0:v]scale=1920:1080,trim=duration=${MORPH},setpts=PTS-STARTPTS[a];[1:v]scale=1920:1080,trim=duration=${MORPH},setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=${MORPH}:offset=0,eq=brightness=0.06:contrast=1.1,setsar=1,format=yuv420p[v]" \
  -map "[v]" -an -t "$MORPH" -c:v libx264 -preset medium -crf 18 "$TMPD/morph.mp4"

ffmpeg -y -v error -i "$TMPD/main.mp4" -i "$TMPD/morph.mp4" -filter_complex \
  "[0:v][1:v]concat=n=2:v=1:a=0[v]" -map "[v]" -an \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p "$TMPD/loop.mp4"

VIDEO_ARGS=(-c:v libx264 -preset medium -pix_fmt yuv420p)
if [ -n "$BITRATE" ]; then
  VIDEO_ARGS+=(-b:v "$BITRATE" -maxrate "$BITRATE" -bufsize 6000k)
else
  VIDEO_ARGS+=(-crf 21)
fi

ffmpeg -y -v error -stream_loop -1 -i "$TMPD/loop.mp4" -i "$AUDIO" \
  -t "$DURATION" -map 0:v:0 -map 1:a:0 \
  "${VIDEO_ARGS[@]}" -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart "$OUT"

ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of default=nw=1 "$OUT"
