#!/usr/bin/env bash
# Assemble an arbitrarily long flight-sleep video by copy-looping the 60s master.
# The master already contains the composited cabin + hybrid audio; only AAC is encoded here.
set -euo pipefail

DURATION="${1:-600}"
OUT="${2:-flight_long.mp4}"
MASTER="${MASTER:-sources/flight/flight_master_60s.mp4}"
AUDIO="${AUDIO:-sources/flight/flight_hybrid_60s.wav}"

[ -f "$MASTER" ] || { echo "missing $MASTER" >&2; exit 1; }
[ -f "$AUDIO" ] || { echo "missing $AUDIO" >&2; exit 1; }

ffmpeg -y -v error \
  -stream_loop -1 -i "$MASTER" \
  -stream_loop -1 -i "$AUDIO" \
  -t "$DURATION" \
  -map 0:v:0 -map 1:a:0 \
  -c:v copy -c:a aac -b:a 192k -ar 48000 \
  "$OUT"

D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")
A=$(ffprobe -v error -select_streams a:0 -show_entries stream=duration -of csv=p=0 "$OUT")
python3 - "$D" "$A" "$DURATION" <<'PY'
import sys
d, a, target = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
print(f"container={d:.3f}s audio={a:.3f}s target={target}s")
assert abs(d - target) < 1.0, f"container duration off by {d-target:.3f}s"
assert abs(a - target) < 1.0, f"audio duration off by {a-target:.3f}s"
PY
ls -lh "$OUT"
