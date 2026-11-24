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

# ---- audio: open grassy field (final creative direction) -----------------
fetch "sources/wind/field_grass_wind.mp3" \
  "https://cdn.freesound.org/previews/215/215414_1661766-hq.mp3"
fetch "sources/wind/grass_rustle.mp3" \
  "https://cdn.freesound.org/previews/146/146436_1661766-hq.mp3"
fetch "sources/wind/grass_gusts.mp3" \
  "https://cdn.freesound.org/previews/853/853991_3557494-hq.mp3"
fetch "sources/wind/dry_distant_thunder.mp3" \
  "https://cdn.freesound.org/previews/717/717845_97550-hq.mp3"

# ---- video: beach grass swaying, coastal dunes ---------------------------
fetch "footage/coastal_house/beach_grass_coast.mp4" \
  "https://videos.pexels.com/video-files/34476963/14609072_2560_1440_25fps.mp4"
# Wide, vast grassland to the horizon under a cloudy sky (chosen after review).
fetch "footage/coastal_house/vast_grass_field.mp4" \
  "https://videos.pexels.com/video-files/27379608/12129816_2560_1440_30fps.mp4"
# Chosen after review: wide ground-level grassland view under a big sky.
fetch "footage/coastal_house/grassland_below_sky.mp4" \
  "https://videos.pexels.com/video-files/3881022/3881022-uhd_2560_1440_30fps.mp4"

ls -lh sources/wind footage/coastal_house
