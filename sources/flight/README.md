# Flight video — asset register (final)

Owner-selected final: **Option D — fixed window edge above bright clouds**.

## Visual

- Source clip: Pexels video `37328192`, "Scenic aerial view of fluffy clouds from airplane window".
- URL: https://www.pexels.com/video/scenic-aerial-view-of-fluffy-clouds-from-airplane-window-37328192/
- Licence: Pexels License — free for commercial and non-commercial use, no attribution required (credit given anyway in the description).
- Local source: `sources/flight/pexels_37328192.mp4`.
- Processing: centre 16:9 crop, scaled to 1920x1080, slight brightness/contrast lift, frame-matched cut at 7.017s -> 9.017s with a 0.1s dissolve at the seam (no reverse playback), 60s master at 2000k.

## Audio

- `sources/flight/flight_hybrid_60s.wav`: procedural engine/cabin bed + quiet CC0 real-cabin texture.
- Texture: Freesound 868889 by SMKoski02, CC0.
- No music, no voice, no announcements, no sudden chime.

## Rejected candidates (kept as documented fallbacks)

- C: fixed wing over clouds (rejected — moving wing made the loop cut obvious).
- A: bright clouds, no frame — Pexels 11745181.
- B: pastel sky/slow drift — Pexels 30650009.
- E: billowing clouds — Pexels 14032370.
- Earlier MSFS-style cabin composites were rejected by the owner; no reference-video or MSFS assets are used.

## Output contract

- Master: `sources/flight/flight_master_60s.mp4` (60.000s, 1920x1080, 30fps).
- Measured video bitrate ~1.95 Mbps; projected full 43140s file ~11.39 GB (fits a 14 GB runner and exceeds the 5 GB requirement).
- Full length: 43140s (11:59:00), assembled by `.github/workflows/render-flight.yml` with `-c:v copy`.
