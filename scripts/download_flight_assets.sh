#!/usr/bin/env bash
# CC0 cabin audio candidates for the flight-simulation ambience video.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p sources/flight

fetch() {
  local dst="$1" url="$2"
  if [[ -s "$dst" ]]; then echo "cached: $dst"; return; fi
  echo "downloading: $dst"
  curl -fL --retry 3 --connect-timeout 20 --max-time 600 -o "$dst" "$url"
}

# Both verified CC0 on Freesound on 2026-11-26.
fetch "sources/flight/airplane_inside_868889.mp3" \
  "https://cdn.freesound.org/previews/868/868889_9892794-hq.mp3"
fetch "sources/flight/cabin_synth_851471.mp3" \
  "https://cdn.freesound.org/previews/851/851471_17997500-hq.mp3"

ls -lh sources/flight
