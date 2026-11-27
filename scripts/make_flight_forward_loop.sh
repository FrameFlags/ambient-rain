#!/usr/bin/env bash
# Build a normal-speed, always-forward 60s flight master from a licensed
# cloud-only clip. The loop cuts at the closest matching frame pair found in
# the source; no reverse playback and no dissolve/blur.
set -euo pipefail

CLIP="${1:?usage: make_flight_forward_loop.sh CLIP AUDIO OUT [BITRATE]}"
AUDIO="${2:?missing audio}"
OUT="${3:?missing output}"
BITRATE="${4:-1000k}"

TMPD=$(mktemp -d)
trap 'rm -rf "$TMPD"' EXIT

# Closest matched 4s pair from find_loop_seam.py on Pexels 30650009.
START_FRAME=1667
END_FRAME=1787
CROP_Y="${CROP_Y:-400}"

ffmpeg -y -v error -i "$CLIP" -vf \
  "fps=30,crop=iw:iw*9/16:0:${CROP_Y},scale=1920:1080,eq=brightness=0.04:contrast=1.06,trim=start_frame=${START_FRAME}:end_frame=${END_FRAME},setpts=PTS-STARTPTS,format=yuv420p" \
  -an -c:v libx264 -preset medium -crf 18 "$TMPD/loop.mp4"

LOOP_FRAMES=$(ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=nb_read_frames -of csv=p=0 "$TMPD/loop.mp4")
echo "[forward] loop_frames=$LOOP_FRAMES start=${START_FRAME} end=${END_FRAME}"
[ "$LOOP_FRAMES" -eq 120 ] || { echo "unexpected loop frame count" >&2; exit 1; }

ffmpeg -y -v error -stream_loop -1 -i "$TMPD/loop.mp4" -i "$AUDIO" \
  -t 60 -map 0:v:0 -map 1:a:0 \
  -c:v libx264 -preset medium -pix_fmt yuv420p \
  -b:v "$BITRATE" -maxrate "$BITRATE" -bufsize 6000k \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT"

ffprobe -v error -show_entries format=duration,size \
  -show_entries stream=codec_name,width,height,r_frame_rate -of default=nw=1 "$OUT"
