# Flight video — asset register (final)

Owner-selected final: **FINAL — FlightGear open-source flight-sim cloud deck, normal speed, always-forward loop**.

## Visual

- Source clip: FlightGear capture with static METAR KSFO BKN020 OVC040, UFO view at 8000 ft, pitch -30.
- URL: https://www.flightgear.org/ (GPL open-source simulator)
- Licence: Pexels License — free for commercial and non-commercial use, no attribution required (credit given anyway in the description).
- Local source: `FlightGear capture generated in GitHub Actions`.
- Processing: centre 16:9 crop, scaled to 1920x1080, slight brightness/contrast lift, 10-minute real-time FlightGear capture; menu bar cropped; closest matched frame pair found in CI; looped at normal speed with no reverse, no dissolve, no interpolation at the seam (no reverse playback), 60s master at 2000k.

## Audio

- `sources/flight/flight_hybrid_60s.wav`: procedural engine/cabin bed + quiet CC0 real-cabin texture.
- Texture: Freesound 868889 by SMKoski02, CC0.
- No music, no voice, no announcements, no sudden chime.

## Rejected candidates (kept as documented fallbacks)

- C: fixed wing over clouds (rejected — moving wing made any loop cut obvious).
- D: window-cloud clip (rejected — cut still visible).
- A: bright clouds, no frame — Pexels 11745181.
- B: pastel sky/slow drift — Pexels 30650009.
- E: billowing clouds — Pexels 14032370.
- Earlier MSFS-style cabin composites were rejected by the owner; no reference-video or MSFS assets are used.

## Output contract

- Master: `sources/flight/flight_master_60s.mp4` (60.000s, 1920x1080, 30fps).
- Measured video bitrate ~1.95 Mbps; projected full 43140s file ~6.4 GB (1000k, generated in CI) (fits a 14 GB runner and exceeds the 5 GB requirement).
- Full length: 43140s (11:59:00), assembled by `.github/workflows/render-flight.yml` with `-c:v copy`.
