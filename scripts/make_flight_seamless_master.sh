#!/usr/bin/env bash
# Build a seamless 60s flight master from non-matching frames of the licensed
# wing-over-clouds clip. Forward segment is motion-compensated time-stretched
# to 59.5s; a two-frame optical-flow morph bridges back to the first frame.
# No xfade, no frame holds, no reverse playback.
set -euo pipefail

CLIP="${1:?usage: make_flight_seamless_master.sh CLIP AUDIO OUT [BITRATE]}"
AUDIO="${2:?missing audio}"
OUT="${3:?missing output}"
BITRATE="${4:-1000k}"

TMPD=$(mktemp -d)
trap 'rm -rf "$TMPD"' EXIT

SF=184
EF=289
NSEG=$((EF-SF+1))
# Padding factor because minterpolate emits slightly fewer frames than the
# stretched timestamp range implies; the result is truncated to NMAIN below.
K=$(python3 -c "print(58.5*30/($NSEG-1)*1.02)")
M=1.5
NBRIDGE=$(python3 -c "print(round($M*30))")
NMAIN=1755
GRADE_SMALL="scale=960:540,eq=brightness=0.06:contrast=1.1,format=yuv420p"

echo "[seamless] frames ${SF}..${EF} | stretch ${K}x | bridge ${M}s"

# 1) 59.5s forward segment with motion-compensated synthesis.
ffmpeg -y -v error -filter_threads 2 -i "$CLIP" -vf \
 "fps=30,$GRADE_SMALL,trim=start_frame=$SF:end_frame=$((EF+1)),setpts=(PTS-STARTPTS)*$K,minterpolate=fps=30:mi_mode=mci:mc_mode=obmc:me_mode=bidir:vsbmc=1,scale=1920:1080,format=yuv420p" \
 -an -frames:v "$NMAIN" -c:v libx264 -preset medium -crf 18 "$TMPD/main.mp4"

MAIN_FRAMES=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$TMPD/main.mp4")
echo "[seamless] rendered main frames=$MAIN_FRAMES"
[ "$MAIN_FRAMES" -ge "$NMAIN" ] || { echo "main segment too short" >&2; exit 1; }

# 2) Bridge endpoints come from the rendered main, so they match exactly.
ffmpeg -y -v error -i "$TMPD/main.mp4" -vf "select='eq(n,0)'" \
  -fps_mode passthrough -frames:v 1 "$TMPD/start.png"
ffmpeg -y -v error -i "$TMPD/main.mp4" -vf "select='eq(n,$((NMAIN-1)))'" \
  -fps_mode passthrough -frames:v 1 "$TMPD/end.png"

# 3) Sharp optical-flow morph from rendered main end frame back to first frame.
python3 scripts/make_morph_bridge.py "$TMPD/end.png" "$TMPD/start.png" "$TMPD" "$NBRIDGE"
ffmpeg -y -v error -framerate 30 -i "$TMPD/bridge_%03d.png" \
  -vf "scale=1920:1080,format=yuv420p" -frames:v "$NBRIDGE" \
  -an -c:v libx264 -preset medium -crf 18 "$TMPD/bridge.mp4"

BRIDGE_FRAMES=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$TMPD/bridge.mp4")
echo "[seamless] main_frames=$MAIN_FRAMES bridge_frames=$BRIDGE_FRAMES"
[ "$BRIDGE_FRAMES" -ge "$NBRIDGE" ] || { echo "bridge segment too short" >&2; exit 1; }

# 4) 1755 + 45 = 1800 frames = exactly 60.000s.
ffmpeg -y -v error -i "$TMPD/main.mp4" -i "$TMPD/bridge.mp4" \
  -filter_complex "[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p[v]" \
  -map "[v]" -an -c:v libx264 -preset medium -crf 18 "$TMPD/master_silent.mp4"

ffmpeg -y -v error -i "$TMPD/master_silent.mp4" -stream_loop -1 -i "$AUDIO" \
  -t 60 -map 0:v:0 -map 1:a:0 \
  -c:v libx264 -preset medium -pix_fmt yuv420p \
  -b:v "$BITRATE" -maxrate "$BITRATE" -bufsize 6000k \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT"

ffprobe -v error -show_entries format=duration,size \
  -show_entries stream=codec_name,width,height,r_frame_rate -of default=nw=1 "$OUT"
