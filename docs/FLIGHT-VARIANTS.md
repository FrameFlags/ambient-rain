# Candidate approaches for the flight-simulation video

| ID | Approach | One-line defence | Status |
|---|---|---|---|
| Morph loop (FINAL) | Licensed Pexels 30866208 wing-over-clouds clip; frames 184→289 time-stretched 17x with optical-flow interpolation plus a 0.5s two-frame bridge back to frame 184. | Keeps owner-selected wing footage; no xfade, no held frames, no reverse playback. | **CROWNED FINAL** — CI-generated/verified master at 1000k (~6.4 GB). |
| B | Same FlightGear capture but procedural-only audio (`flight_sample_proc_60s.mp4`). | Zero third-party audio dependency; slightly less "real aircraft" texture. | **Runner-up / audio fallback** — ready if the CC0 texture is ever rejected. |
| C/D real-clip loops (rejected) | Moving wing / cloud cuts remained visible to the owner. | Superseded. |
| FlightGear/NASA/Pexels cabin composites | Multiple rebuilt cabin/window experiments. | Rejected by owner as not matching the desired fixed-frame, bright-clouds look. | Superseded. |
| D | Licence-clean stock cabin/window footage (Pexels-style) + procedural audio. | Real photographic cabin, but limited angles and obvious repetition over 12h. | Not preferred; rejected because a short stock clip repeated is visibly fake. |

## Test protocol (same for A/B/C)

1. Generate a 60s sample at 1920×1080/30fps with the chosen audio bed.
2. Check first-frame and midpoint frames visually; check audio true peak and absence of clicks.
3. Show the owner the sample; only proceed to a 10-minute pilot after approval.
4. Only after the pilot passes, run the full 11:59:00 private render through the established pipeline.

## Decision rule

Winner = the candidate whose 60s sample looks/feels most like a passenger night flight while satisfying every licence and audio criterion. Runner-up is kept documented and ready if the winner fails a later test.
