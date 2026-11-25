#!/usr/bin/env bash
# Licence-clean assets for the snowy-night video. Re-runnable: skips existing files.
set -euo pipefail
cd "$(dirname "$0")/.."

fetch() {
  local dst="$1" url="$2"
  if [[ -s "$dst" ]]; then
    echo "cached: $dst"
  else
    echo "downloading: $dst"
    mkdir -p "$(dirname "$dst")"
    curl -fL --retry 3 --connect-timeout 20 --max-time 600 -o "$dst" "$url"
  fi
}

mkdir -p sources/snow footage/snow_street

# ---- audio: CC0 snowfall field recordings (Freesound -hq previews) -------
fetch "sources/snow/snow_crackle_city.mp3" \
  "https://cdn.freesound.org/previews/719/719961_2247456-hq.mp3"
fetch "sources/snow/snow_scotland.mp3" \
  "https://cdn.freesound.org/previews/551/551118_7241289-hq.mp3"
# Optional alternates for A/B testing.
fetch "sources/snow/snow_switzerland.mp3" \
  "https://cdn.freesound.org/previews/413/413197_2639035-hq.mp3"
fetch "sources/snow/snow_silence_bed.mp3" \
  "https://cdn.freesound.org/previews/842/842985_16906169-hq.mp3"

# ---- video: snowfall seen in street-lamp light (Pexels Free License) ------
fetch "footage/snow_street/snowfall_lamp_light.mp4" \
  "https://videos.pexels.com/video-files/10402286/10402286-hd_1920_1080_25fps.mp4"

ls -lh sources/snow footage/snow_street
