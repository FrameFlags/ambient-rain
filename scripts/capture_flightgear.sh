#!/usr/bin/env bash
# Capture a FlightGear window-seat outside view as frames + MP4.
# Meant for an ephemeral Linux runner (Xvfb) or a local Linux machine.
set -euo pipefail

OUT="${OUT:-/tmp/fgcapture}"
DURATION="${DURATION:-60}"
AIRCRAFT="${AIRCRAFT:-Bae146-200}"
AIRPORT="${AIRPORT:-RJTT}"
HEADING="${HEADING:-330}"
ALTITUDE="${ALTITUDE:-35000}"
VIEW="${VIEW:-109}"
FPS="${FPS:-15}"
GEOMETRY="${GEOMETRY:-1280x720}"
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
fgfs "${FG_ARGS[@]}" \
  "--aircraft=$AIRCRAFT" "--airport=$AIRPORT" --in-air \
  "--altitude=$ALTITUDE" "--heading=$HEADING" --timeofday=dusk \
  "--geometry=$GEOMETRY" \
  --disable-panel --disable-hud --disable-mouse-pointer --disable-fullscreen \
  --disable-sound --disable-ai-traffic --disable-random-buildings \
  --disable-random-objects --disable-random-vegetation \
  --disable-real-weather-fetch --disable-terrasync --disable-splash-screen \
  "--httpd=$HTTP_PORT" "--telnet=$TELNET_PORT" >"$OUT/fgfs.log" 2>&1 &
FG_PID=$!

echo "== waiting for scenery/FDM (120s)"
sleep 120

python3 - "$TELNET_PORT" "$VIEW" <<'PY'
import socket, sys
port, view = int(sys.argv[1]), sys.argv[2]
try:
    s = socket.create_connection(("localhost", port), timeout=5)
    f = s.makefile("rw")
    f.write(f"set /sim/current-view/view-number-raw {view}\n")
    f.write("set /sim/current-view/field-of-view 70\n")
    f.flush()
    print("view set to", view)
    s.close()
except OSError as e:
    print("telnet unavailable, using default view:", e)
PY

echo "== capturing $DURATION s at ${FPS} fps"
START=$(date +%s)
i=0
while [ $(( $(date +%s) - START )) -lt "$DURATION" ]; do
  curl -fsS --max-time 3 --connect-timeout 2 "http://localhost:${HTTP_PORT}/screenshot?type=png" \
    -o "$OUT/frames/f$(printf '%06d' "$i").png" 2>/dev/null || true
  i=$((i + 1))
  sleep "$(python3 -c "print(1.0/${FPS})")"
done

echo "== captured $i frames"
ffmpeg -y -v error -framerate "$FPS" -i "$OUT/frames/f%06d.png" \
  -c:v libx264 -preset ultrafast -crf 24 -pix_fmt yuv420p "$OUT/outside.mp4"
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$OUT/outside.mp4"
