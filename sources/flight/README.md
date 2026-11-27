# Flight video — asset register (final)

Owner-selected final: **FINAL — wing-over-clouds clip with motion-compensated morph loop**.

## Visual

- Source clip: Pexels video `30866208`, "Aerial view from airplane through clouds".
- URL: https://www.pexels.com/video/aerial-view-from-airplane-through-clouds-30866208/
- Licence: Pexels License — free for commercial and non-commercial use, no attribution required (credit given anyway in the description).
- Local source: `sources/flight/pexels_30866208.mp4`.
- Processing: centre 16:9 crop, scaled to 1920x1080, slight brightness/contrast lift, frames 184..289 time-stretched 17x with minterpolate to 59.5s plus a 0.5s two-frame optical-flow bridge back to frame 184; generated and verified entirely in GitHub Actions at the seam (no reverse playback), 60s master at 2000k.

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
