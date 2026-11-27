# Flight video — asset register (final)

Owner-selected final: **FINAL — periodic drift from a licensed Pexels window-cloud still (no visible loop cut)**.

## Visual

- Source clip: Pexels video `34467289`, "Aerial view of clouds through airplane window" — frame used as a still.
- URL: https://www.pexels.com/video/aerial-view-of-clouds-through-airplane-window-34467289/
- Licence: Pexels License — free for commercial and non-commercial use, no attribution required (credit given anyway in the description).
- Local source: `sources/flight/pexels_34467289_frame_16x9.jpg`.
- Processing: centre 16:9 crop, scaled to 1920x1080, slight brightness/contrast lift, sinusoidal pan/zoom with period exactly equal to the 60s master; start/end mean pixel difference measured 0.8/255 at the seam (no reverse playback), 60s master at 2000k.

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
- Measured video bitrate ~1.95 Mbps; projected full 43140s file ~7.37 GB (fits a 14 GB runner and exceeds the 5 GB requirement).
- Full length: 43140s (11:59:00), assembled by `.github/workflows/render-flight.yml` with `-c:v copy`.
