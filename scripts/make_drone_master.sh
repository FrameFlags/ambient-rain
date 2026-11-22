#!/usr/bin/env bash
# CI-only: build just the seamless 60s drone+rain video master.
# Extracted from make_layered_demo.sh so the cloud can run this in parallel
# with the audio master. Never run locally for long durations.
set -euo pipefail
cd "$(dirname "$0")/.."

FOOTAGE="${FOOTAGE:-footage/pexels/pexels_30770305_1080.mp4}"
OVERLAY="${OVERLAY:-footage/pexels/pexels_36344044_rain_overlay.mp4}"
IN="${IN:-48}"
OUT="${OUT:-110}"
XF="${XF:-2}"
SEG=$(python3 -c "print($OUT-$IN)")
M=$(python3 -c "print($SEG-$XF)")
OVERLAY_OPACITY="${OVERLAY_OPACITY:-0.10}"
OVERLAY_SLOW="${OVERLAY_SLOW:-0.8333}"

if [ ! -f footage/pexels/rain_seamless_6s.mp4 ]; then
  echo "== seamless rain plate"
  ffmpeg -y -v error -threads 2 -ss 4.45 -t 7.5 -i "$OVERLAY" -an \
    -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p /tmp/_plate_clean.mp4
  ffmpeg -y -v error -i /tmp/_plate_clean.mp4 -filter_complex "
    [0:v]split[a][b];
    [a]trim=0:6,setpts=PTS-STARTPTS[head];
    [b]trim=6:7.5,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=4.5[tail];
    [tail][head]blend=all_expr='A*(1-min(T/1.5,1))+B*min(T/1.5,1)',format=yuv420p[out]
  " -map "[out]" -t 6 -an -threads 2 -c:v libx264 -preset veryfast -crf 14 \
    footage/pexels/rain_seamless_6s.mp4
  rm -f /tmp/_plate_clean.mp4
fi

echo "== rain overlay (4-quadrant xstack)"
ffmpeg -y -nostdin -v error -threads 2 -filter_threads 1 \
  -i footage/pexels/rain_seamless_6s.mp4 \
  -filter_complex "
    [0:v]setpts=${OVERLAY_SLOW}*PTS,fps=60,scale=960:540,
      curves=all='0/0 0.02/0 0.15/0.45 1/1',split=4[q1][q2][q3][q4];
    [q2]hflip[q2f];[q4]hflip[q4f];
    [q1][q2f][q3][q4f]xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0,format=yuv420p[v]
  " -map "[v]" -an -t 6 -r 60 -threads 2 -c:v libx264 -preset veryfast -crf 18 \
  -pix_fmt yuv420p /tmp/_rain_overlay_1920.mp4

echo "== drone bridge"
ffmpeg -y -nostdin -v error -threads 2 -filter_threads 1 \
  -ss "$IN" -t "$SEG" -i "$FOOTAGE" \
  -filter_complex "
    [0:v]split=2[v2][v3];
    [v2]trim=start=${M}:end=${SEG},setpts=PTS-STARTPTS,fps=30[tail];
    [v3]trim=start=0:end=${XF},setpts=PTS-STARTPTS,fps=30[head];
    [tail][head]xfade=transition=fade:duration=${XF}:offset=0,fps=60[v]
  " -map "[v]" -an -t ${XF} -r 60 -threads 2 -c:v libx264 -preset veryfast -crf 18 \
  -pix_fmt yuv420p /tmp/_drone_bridge.mp4

echo "== drone mid"
ffmpeg -y -nostdin -v error -threads 2 -filter_threads 1 \
  -ss "$IN" -t "$SEG" -i "$FOOTAGE" \
  -vf "trim=start=${XF}:end=${M},setpts=PTS-STARTPTS,fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1,fps=60" \
  -an -t $((M-XF)) -r 60 -threads 2 -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p \
  /tmp/_drone_mid.mp4

printf "file '/tmp/_drone_bridge.mp4'\nfile '/tmp/_drone_mid.mp4'\n" > /tmp/_drone_concat.txt
ffmpeg -y -nostdin -v error -f concat -safe 0 -i /tmp/_drone_concat.txt -c copy -t "$M" /tmp/_drone_master.mp4

echo "== video master 60s (drone + rain overlay)"
ffmpeg -y -nostdin -v error -filter_threads 1 \
  -stream_loop -1 -i /tmp/_drone_master.mp4 \
  -stream_loop -1 -i /tmp/_rain_overlay_1920.mp4 \
  -filter_complex "
    [0:v]eq=brightness=-0.06:saturation=0.88:contrast=1.02,format=gbrp[drone_rgb];
    [1:v]fps=60[rain];
    [drone_rgb][rain]blend=all_mode=screen:all_opacity=${OVERLAY_OPACITY},format=yuv420p[vout]
  " -map "[vout]" -an -t "$M" -r 60 -max_muxing_queue_size 4096 \
  -threads 2 -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -movflags +faststart \
  "ambient_master_rain_${M}s.mp4"

rm -f /tmp/_rain_overlay_1920.mp4 /tmp/_drone_bridge.mp4 /tmp/_drone_mid.mp4 /tmp/_drone_concat.txt /tmp/_drone_master.mp4
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "ambient_master_rain_${M}s.mp4"
