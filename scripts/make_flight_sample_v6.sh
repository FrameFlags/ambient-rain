#!/usr/bin/env bash
# Flight-sleep video from an original cabin plate + public-domain NASA night imagery.
set -euo pipefail

BG="${1:?usage: make_flight_sample_v6.sh BG_IMAGE AUDIO OUT [DURATION] [BITRATE]}"
AUDIO="${2:?missing audio}"
OUT="${3:?missing output}"
DURATION="${4:-60}"
BITRATE="${5:-}"
PLATE="${PLATE:-assets/flight_cabin_overlay_v2.png}"

VIDEO_ARGS=(-c:v libx264 -preset medium -pix_fmt yuv420p)
if [ -n "$BITRATE" ]; then
  VIDEO_ARGS+=(-b:v "$BITRATE" -maxrate "$BITRATE" -bufsize 6000k)
else
  VIDEO_ARGS+=(-crf 21)
fi

ffmpeg -y -v error \
  -loop 1 -i "$BG" \
  -loop 1 -i "$PLATE" \
  -i "$AUDIO" \
  -filter_complex "[0:v]scale=3840:2556,fps=30,crop=2800:1575:x='(iw-ow)*(0.5+0.42*sin(2*PI*t/150))':y='(ih-oh)*(0.5+0.30*cos(2*PI*t/190))',gblur=sigma=1.2,eq=brightness=0.02:contrast=1.12:gamma=1.1,colorchannelmixer=rr=1.18:gg=1.02:bb=0.78,scale=1920:1080,format=yuv420p[bg];[1:v]format=rgba[ov];[bg][ov]overlay=0:0[v]" \
  -map "[v]" -map 2:a -t "$DURATION" \
  "${VIDEO_ARGS[@]}" -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart "$OUT"

ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of default=nw=1 "$OUT"
