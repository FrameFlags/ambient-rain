#!/usr/bin/env bash
# Capture a FlightGear window-seat outside view as frames + MP4.
# Meant for an ephemeral Linux runner (Xvfb) or a local Linux machine.
set -euo pipefail

OUT="${OUT:-/tmp/fgcapture}"
DURATION="${DURATION:-60}"
AIRCRAFT="${AIRCRAFT:-Bae146-200}"
AIRPORT="${AIRPORT:-RJTT}"
HEADING="${HEADING:-330}"
SPEED="${SPEED:-1}"
TIMEOFDAY="${TIMEOFDAY:-night}"
TIME_OFFSET="${TIME_OFFSET:-00:00:00}"
ALTITUDE="${ALTITUDE:-35000}"
VIEW="${VIEW:-109}"
FPS="${FPS:-15}"
GEOMETRY="${GEOMETRY:-960x540}"
HTTP_PORT="${HTTP_PORT:-8080}"
TELNET_PORT="${TELNET_PORT:-5500}"

mkdir -p "$OUT/frames"
export DISPLAY="${DISPLAY:-:99}"
if command -v Xvfb >/dev/null 2>&1; then
  Xvfb "$DISPLAY" -screen 0 "${GEOMETRY}x24" >/tmp/fg_xvfb.log 2>&1 &
  XVFB_PID=$!
  sleep 3
  if ! kill -0 "$XVFB_PID" 2>/dev/null; then
    echo "ERROR: Xvfb failed to start" >&2
    cat /tmp/fg_xvfb.log >&2 || true
    exit 1
  fi
  trap 'kill "$FG_PID" "$XVFB_PID" 2>/dev/null || true' EXIT
else
  trap 'kill "$FG_PID" 2>/dev/null || true' EXIT
fi

FG_ROOT="${FG_ROOT:-/usr/share/games/flightgear}"
export FG_ROOT
FG_ARGS=()
if [ -d "$FG_ROOT" ]; then
  FG_ARGS+=("--fg-root=$FG_ROOT")
fi
# FG_AIRCRAFT wins when an add-on aircraft (e.g. A320-family) is supplied.
SEARCH_ROOTS=("$FG_ROOT")
if [ -n "${FG_AIRCRAFT:-}" ] && [ -d "$FG_AIRCRAFT" ]; then
  SEARCH_ROOTS=("$FG_AIRCRAFT" "${SEARCH_ROOTS[@]}")
fi
SETFILE=""
for ROOT in "${SEARCH_ROOTS[@]}"; do
  SETFILE=$(find "$ROOT" -name "$AIRCRAFT-set.xml" 2>/dev/null | head -1 || true)
  [ -n "$SETFILE" ] && break
done
if [ -n "$SETFILE" ]; then
  ACROOT=$(dirname "$(dirname "$SETFILE")")
  echo "aircraft set file: $SETFILE ; aircraft root: $ACROOT"
  FG_ARGS+=("--fg-aircraft=$ACROOT")
elif [ -d "$FG_ROOT/Aircraft" ]; then
  FG_ARGS+=("--fg-aircraft=$FG_ROOT/Aircraft")
fi

echo "== launching FlightGear: $AIRCRAFT at $AIRPORT, view $VIEW, $GEOMETRY"
if [ "$TIME_OFFSET" != "00:00:00" ]; then
  FG_ARGS+=("--time-offset=$TIME_OFFSET")
fi

fgfs "${FG_ARGS[@]}" \
  "--aircraft=$AIRCRAFT" "--airport=$AIRPORT" --in-air \
  "--altitude=$ALTITUDE" "--heading=$HEADING" "--speed=$SPEED" "--timeofday=$TIMEOFDAY" \
  "--geometry=$GEOMETRY" \
  --disable-panel --disable-hud --disable-mouse-pointer --disable-fullscreen \
  --disable-sound --disable-ai-traffic --disable-random-buildings \
  --disable-random-objects --disable-random-vegetation \
  --disable-real-weather-fetch --enable-clouds --enable-clouds3d \
  "--metar=${METAR:-KSFO 270000Z 27010KT 10SM BKN020 OVC040 15/10 A2992}" \
  --prop:/sim/rendering/clouds3d-density=0.8 --prop:/sim/rendering/clouds3d-max-height=9000 \
  --disable-splash-screen \
  "--httpd=$HTTP_PORT" "--telnet=$TELNET_PORT" >"$OUT/fgfs.log" 2>&1 &
FG_PID=$!

echo "== httpd diagnostic: $(curl -sS -o /dev/null -w '%{http_code}' --max-time 10 --connect-timeout 5 http://localhost:${HTTP_PORT}/screenshot?type=png 2>&1 || true)"
echo "== waiting for rendered scenery (probe screenshot every 10s, up to 10 min)"
READY=0
for i in $(seq 1 60); do
  SZ=0
  if curl -fsS --max-time 15 --connect-timeout 5 \
      "http://localhost:${HTTP_PORT}/screenshot?type=jpg" -o "$OUT/probe.jpg" 2>/dev/null; then
    SZ=$(stat -c %s "$OUT/probe.jpg" 2>/dev/null || stat -f %z "$OUT/probe.jpg" 2>/dev/null || echo 0)
  fi
  echo "  probe $i: ${SZ} bytes"
  if [ "${SZ:-0}" -gt 10000 ]; then READY=1; break; fi
  sleep 10
done
if [ "$READY" -ne 1 ]; then echo "FlightGear never rendered scenery" >&2; exit 1; fi

if [ "${SCAN_VIEWS:-0}" = "1" ]; then
  echo "== scanning view numbers"
  OUT="$OUT/views" TELNET_PORT="$TELNET_PORT" HTTP_PORT="$HTTP_PORT" python3 scripts/scan_fg_views.py
fi

# Apply camera view once, for both native and screenshot capture.
python3 - "$TELNET_PORT" "$VIEW" <<'PY'
import socket, sys, time
port, view = int(sys.argv[1]), sys.argv[2]
try:
    s = socket.create_connection(("localhost", port), timeout=10)
    f = s.makefile("rw")
    for cmd in [
        f"set /sim/current-view/view-number-raw {view}",
        "set /sim/current-view/field-of-view 70",
        "set /sim/current-view/heading-offset-deg 90",
        "set /sim/current-view/pitch-offset-deg -30",
    ]:
        f.write(cmd + "\n")
        f.flush()
        print("telnet >", cmd)
        time.sleep(0.5)
    s.close()
except OSError as e:
    print("telnet unavailable:", e)
PY

# Native encoder is unreliable for long captures; HTTP screenshots are default.
if [ "${CAPTURE_MODE:-x11grab}" = "native" ]; then
python3 - "$TELNET_PORT" "$DURATION" <<'PY'
import socket, sys, time
port, duration = int(sys.argv[1]), int(sys.argv[2])
try:
    s = socket.create_connection(("localhost", port), timeout=10)
    f = s.makefile("rw")
    f.write("run video-start\n")
    f.flush()
    print("telnet > run video-start")
    time.sleep(duration)
    f.write("run video-stop\n")
    f.flush()
    print("telnet > run video-stop")
    time.sleep(3)
    s.close()
except OSError as e:
    print("telnet unavailable:", e)
PY
fi

if [ "${CAPTURE_MODE:-x11grab}" = "x11grab" ]; then
  echo "== capturing Xvfb display with ffmpeg x11grab"
  ffmpeg -y -v error -f x11grab -video_size "$GEOMETRY" -framerate "$FPS" \
    -i "$DISPLAY" -t "$DURATION" -an \
    -c:v libx264 -preset ultrafast -crf 24 -pix_fmt yuv420p "$OUT/outside.mp4"
else
  VIDEO=$(find "$OUT" -maxdepth 2 -name '*.mkv' 2>/dev/null | head -1 || true)
  if [ -z "$VIDEO" ]; then
    echo "native video not produced; falling back to HTTP screenshots" >&2
    mkdir -p "$OUT/frames"
    START=$(date +%s)
    i=0
    while [ $(( $(date +%s) - START )) -lt "$DURATION" ]; do
      if curl -fsS --max-time 3 --connect-timeout 2 "http://localhost:${HTTP_PORT}/screenshot?type=jpg" \
        -o "$OUT/frames/f$(printf '%06d' "$i").jpg" 2>/dev/null; then i=$((i + 1)); fi
      sleep 0.1
    done
    echo "== captured $i frames"
    [ "$i" -gt 0 ] || { echo "no frames captured" >&2; exit 1; }
    ffmpeg -y -v error -start_number 0 -framerate "$FPS" -i "$OUT/frames/f%06d.jpg" \
      -c:v libx264 -preset ultrafast -crf 24 -pix_fmt yuv420p "$OUT/outside.mp4"
  else
    echo "== native video: $VIDEO"
    ffmpeg -y -v error -i "$VIDEO" -an \
      -c:v libx264 -preset fast -crf 21 -pix_fmt yuv420p "$OUT/outside.mp4"
  fi
fi
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$OUT/outside.mp4"
