#!/usr/bin/env bash
# CI/local: make the 60s seamless visual master for the windy cottage.
# Same architecture as the rain master, but no rain overlay and a warm grade.
set -euo pipefail
cd "$(dirname "$0")/.."

FOOTAGE="${FOOTAGE:-footage/coastal_house/grassland_below_sky.mp4}"
M="${M:-60}"          # master length in seconds
XF="${XF:-2.5}"       # xfade bridge length (longer = gentler loop)
SPEED="${SPEED:-2.0}" # >1 slows the footage down
PRESET="${PRESET:-veryfast}"
CRF="${CRF:-20}"
RAW=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FOOTAGE")
SEG=$(python3 -c "print(round(float('$RAW')*$SPEED,3))")
BRIDGE_END=$(python3 -c "print(round($SEG-$XF,3))")
LOOP_LEN=$(python3 -c "print(round($SEG-$XF,3))")
OUT="ambient_master_wind_${M}s.mp4"

echo "== source ${SEG}s -> ${LOOP_LEN}s seamless loop (xfade ${XF}s)"
ffmpeg -y -nostdin -v error -threads 2 -filter_threads 1 \
  -i "$FOOTAGE" \
  -filter_complex "
    [0:v]setpts=${SPEED}*PTS,fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1,split=2[v2][v3];
    [v2]trim=start=${BRIDGE_END}:end=${SEG},setpts=PTS-STARTPTS,fps=30[tail];
    [v3]trim=start=0:end=${XF},setpts=PTS-STARTPTS,fps=30[head];
    [tail][head]xfade=transition=fade:duration=${XF}:offset=0,fps=30[bridge]
  " -map "[bridge]" -an -t "$XF" -threads 2 -c:v libx264 -preset $PRESET -crf 18 \
  -pix_fmt yuv420p /tmp/_wind_bridge.mp4

ffmpeg -y -nostdin -v error -threads 2 -filter_threads 1 \
  -i "$FOOTAGE" \
  -vf "setpts=${SPEED}*PTS,fps=30,trim=start=${XF}:end=${BRIDGE_END},setpts=PTS-STARTPTS,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1" \
  -an -threads 2 -c:v libx264 -preset $PRESET -crf 18 -pix_fmt yuv420p /tmp/_wind_mid.mp4

printf "file '/tmp/_wind_bridge.mp4'\nfile '/tmp/_wind_mid.mp4'\n" > /tmp/_wind_concat.txt
ffmpeg -y -nostdin -v error -f concat -safe 0 -i /tmp/_wind_concat.txt -c copy -t "$LOOP_LEN" /tmp/_wind_loop.mp4

LOOP_FRAMES=$(ffprobe -v error -select_streams v:0 -count_frames \
  -show_entries stream=nb_read_frames -of csv=p=0 /tmp/_wind_loop.mp4 | tr -d ',')
EXPECTED_FRAMES=$(python3 -c "print(round($LOOP_LEN*30))")
echo "seamless loop: ${LOOP_LEN}s / ${LOOP_FRAMES} frames (expected ${EXPECTED_FRAMES})"
[[ "$LOOP_FRAMES" == "$EXPECTED_FRAMES" ]] || {
  echo "ERROR: expected $EXPECTED_FRAMES loop frames, got $LOOP_FRAMES" >&2
  exit 1
}

echo "== grade and loop to ${M}s"
ffmpeg -y -nostdin -v error -filter_threads 1 -stream_loop -1 -i /tmp/_wind_loop.mp4 \
  -vf "eq=brightness=0.015:saturation=0.92:contrast=1.03:gamma=1.04,format=yuv420p" \
  -an -t "$M" -r 30 -threads 2 -c:v libx264 -preset $PRESET -crf $CRF -pix_fmt yuv420p \
  -movflags +faststart "$OUT"

rm -f /tmp/_wind_bridge.mp4 /tmp/_wind_mid.mp4 /tmp/_wind_concat.txt /tmp/_wind_loop.mp4
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$OUT"
