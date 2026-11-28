#!/usr/bin/env bash
# Make a 60s master from a FlightGear capture: crop the menu bar, find the
# closest matching frame pair in the captured footage and loop it at normal
# speed. No reverse playback and no dissolve.
set -euo pipefail

CLIP="${1:?usage: make_flight_fg_master.sh CAPTURE.mp4 AUDIO OUT [BITRATE]}"
AUDIO="${2:?missing audio}"
OUT="${3:?missing output}"
BITRATE="${4:-1000k}"
FPS="${FPS:-30}"
export FPS

TMPD=$(mktemp -d)
trap 'rm -rf "$TMPD"' EXIT

SEAM=$(python3 scripts/find_loop_seam.py "$CLIP" --min-gap 300 --top 1 --band 0.55 | tail -1)
echo "[fg-master] $SEAM"
SF=$(python3 - "$SEAM" <<'PY'
import re, sys
m = re.search(r'start=\s*([\d.]+)s', sys.argv[1])
if not m:
    raise SystemExit('could not parse seam start')
import os; print(round(float(m.group(1)) * int(os.environ["FPS"])))
PY
)
EF=$(python3 - "$SEAM" <<'PY'
import re, sys
m = re.search(r'end=\s*([\d.]+)s', sys.argv[1])
if not m:
    raise SystemExit('could not parse seam end')
import os; print(round(float(m.group(1)) * int(os.environ["FPS"])))
PY
)
echo "[fg-master] frames ${SF}..${EF}"

ffmpeg -y -v error -i "$CLIP" -vf \
  "crop=iw:ih*0.9474:0:ih*0.0526,scale=1920:1080,fps=${FPS},trim=start_frame=${SF}:end_frame=${EF},setpts=PTS-STARTPTS,eq=brightness=0.03:contrast=1.05,format=yuv420p" \
  -an -c:v libx264 -preset medium -crf 18 "$TMPD/loop.mp4"

LOOP_FRAMES=$(ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=nb_read_frames -of csv=p=0 "$TMPD/loop.mp4")
echo "[fg-master] loop_frames=$LOOP_FRAMES"
[ "$LOOP_FRAMES" -gt 60 ] || { echo "loop segment too short" >&2; exit 1; }

ffmpeg -y -v error -stream_loop -1 -i "$TMPD/loop.mp4" -i "$AUDIO" \
  -t 60 -map 0:v:0 -map 1:a:0 \
  -c:v libx264 -preset medium -pix_fmt yuv420p \
  -b:v "$BITRATE" -maxrate "$BITRATE" -bufsize 6000k \
  -r "$FPS" -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT"

ffprobe -v error -show_entries format=duration,size \
  -show_entries stream=codec_name,width,height,r_frame_rate -of default=nw=1 "$OUT"
