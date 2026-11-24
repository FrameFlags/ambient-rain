#!/usr/bin/env bash
# CI/local: download licence-clean source assets for the windy-cottage video.
# Nothing binary is committed. Licences: see sources/wind/README.md.
set -euo pipefail
mkdir -p sources/wind footage/coastal_house
cd "$(dirname "$0")/.."

fetch() {
  local out="$1"; local url="$2"
  if [ -f "$out" ]; then echo "cached: $out"; return; fi
  echo "downloading: $out"
  curl -L --fail --retry 3 --max-time 300 -o "$out" "$url"
}

# ---- audio: coastal wind beds -------------------------------------------
fetch "sources/wind/coastal_wind_fisterra.ogg" \
  "https://commons.wikimedia.org/wiki/Special:FilePath/Vento%20fisterra.ogg"
fetch "sources/wind/coastal_wind_gusts.mp3" \
  "https://cdn.freesound.org/previews/706/706471_11519060-lq.mp3"

# ---- audio: wind interacting with the building --------------------------
fetch "sources/wind/howling_in_building.ogg" \
  "https://commons.wikimedia.org/wiki/Special:FilePath/Howling%20wind.ogg"
fetch "sources/wind/wind_from_inside_house.mp3" \
  "https://cdn.freesound.org/previews/677/677583_1934171-lq.mp3"

# ---- audio: muffled interior wind ---------------------------------------
fetch "sources/wind/indoor_windy_home.mp3" \
  "https://cdn.freesound.org/previews/794/794575_5287430-lq.mp3"

# ---- audio: rare creaks --------------------------------------------------
fetch "sources/wind/creak_room6.mp3" \
  "https://cdn.freesound.org/previews/590/590169_8198141-lq.mp3"
fetch "sources/wind/creak_shutter.mp3" \
  "https://cdn.freesound.org/previews/450/450381_612689-lq.mp3"

# ---- audio: quiet room tone ---------------------------------------------
fetch "sources/wind/house_room_tone.mp3" \
  "https://cdn.freesound.org/previews/641/641306_6970169-lq.mp3"

# ---- video: rustic wooden window framing the sea at dusk ----------------
fetch "footage/coastal_house/window_sea_dusk.mp4" \
  "https://videos.pexels.com/video-files/38531723/16365472_2560_1440_120fps.mp4"

ls -lh sources/wind footage/coastal_house
