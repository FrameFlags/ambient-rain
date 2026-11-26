# Candidate approaches for the flight-simulation video

| ID | Approach | One-line defence | Status |
|---|---|---|---|
| A | FlightGear night capture + original transparent cabin overlay + hybrid audio (procedural bed + CC0 Freesound 868889 texture). | Most faithful to the reference while staying licence-clean; real simulation scenery and our own cabin art. | **CROWNED** by owner after 60s sample; pilot approved for full render. |
| B | Same FlightGear capture but procedural-only audio (`flight_sample_proc_60s.mp4`). | Zero third-party audio dependency; slightly less "real aircraft" texture. | **Runner-up / audio fallback** — ready if the CC0 texture is ever rejected. |
| C | Fully procedural outside view (night sky, clouds, city lights, wing) rendered in Python/FFmpeg + our overlay + procedural audio. | No simulator dependency, tiny CI cost, fully original; less realistic motion. | **Visual fallback** — not needed: FlightGear night capture produced stars + city lights (run 45824500937). |
| D | Licence-clean stock cabin/window footage (Pexels-style) + procedural audio. | Real photographic cabin, but limited angles and obvious repetition over 12h. | Not preferred; rejected because a short stock clip repeated is visibly fake. |

## Test protocol (same for A/B/C)

1. Generate a 60s sample at 1920×1080/30fps with the chosen audio bed.
2. Check first-frame and midpoint frames visually; check audio true peak and absence of clicks.
3. Show the owner the sample; only proceed to a 10-minute pilot after approval.
4. Only after the pilot passes, run the full 11:59:00 private render through the established pipeline.

## Decision rule

Winner = the candidate whose 60s sample looks/feels most like a passenger night flight while satisfying every licence and audio criterion. Runner-up is kept documented and ready if the winner fails a later test.
