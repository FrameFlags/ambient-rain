# Flight simulation video — research and experience log

## Reference

[Dream Airlines — "You're Going to Have the Best Sleep Ever"](https://www.youtube.com/watch?v=EfZNObtQqjc), 1,168,459 views, published 2026-10-01, 10:00:00. Its description states: Microsoft Flight Simulator cabin visuals, custom-built cabin designs, real aircraft/cabin sounds, custom white/brown noise, and voiced announcements; HND→DFW; fair-use disclaimers for moving-map/movie excerpts.

Reference frame studied: dark passenger cabin, three oval windows, night city lights below, seat/tray at bottom right, a small original-looking route screen. We will recreate the *experience* — not copy any artwork, map, movie, voice or MSFS asset.

Owner decisions (2026-11-26): passenger window seat; open-source FlightGear capture; engine + cabin hum only (no voice); sample → 10-minute pilot → full 11:59:00.

## Sourced facts

### FlightGear (from research agent, official sources)
- FlightGear is GPL-2.0-or-later; official site says it may be used for any purpose. GNU GPL FAQ states the licence of a program does not cover its output (screenshot/video), so our rendered footage is ours. Set-file assets keep their own licences; credit in the description is cheap insurance. Sources: flightgear.org/about/license, GNU GPL FAQ #WhatCaseIsOutputGPL.
- Stock aircraft are cockpit-centric. A320-family (`legoboyvdlp/A320-family`, GPLv2) has `Left Mid View` (107) / `Right Mid View` (108) at fuselage side over the wing, with no cabin frame — ideal for compositing our own transparent window overlay.
- Native video capture exists (`video-start`/`video-stop`, `/sim/video/*`), and screenshot capture is exposed through `--httpd=PORT` + `GET /screenshot?type=png`. Headless macOS is unverified; Linux Xvfb + Mesa is the practical CI route.
- Ubuntu 24.04 package `flightgear-data-all` is a virtual package pulling the full ~1.8 GB data source; `flightgear-data-base`/`models` are smaller but incomplete for our purpose.
- No active popular dedicated headless FlightGear renderer was found; native encoder or HTTP screenshots are the practical paths.

### Audio (from research agent, URLs verified live)
- CC0 candidates verified: Freesound 868889 (`airplane_inside_868889.mp3`, seat atmosphere, 2:44.97), 851471 (fully procedural cabin drone, 4:15.9), 456092, 573143 (turboprop — wrong character), 245691, 853742 (chime/near ground), 627056 and 433003 (voices — rejected).
- Procedural recipe (FFmpeg filter docs, NumPy Generator docs, Wikipedia colours of noise): brown noise 30–180 Hz engine rumble, pink 80–320 Hz mechanical layer, weak 43/57/86 Hz harmonics, pink 250–2500 Hz airflow, very low 1500–6000 Hz hiss, slow AM at 0.015–0.08 Hz depth 0.2–1.5 dB, conservative stereo, optional rare chime.
- Rejected tags/voice/announcements by owner request.

## Experience log — (a) wrong answers

1. **Used `flightgear-data` package name.** apt replied "Unable to locate package"; correct Ubuntu source splits into `flightgear-data-base`, `-models`, `-ai`, `-all`.
2. **Used `flightgear-data-base`/`models` to save time.** Install succeeded but the aircraft set was incomplete; data-all is required despite the wait.
3. **Tried aircraft `777-200ER`, then `767`.** Both absent from the installed flyable set (777/767 are AI-only here). A320-family had to be added explicitly.
4. **Tried MD90 from AI/Aircraft.** Its JSBSim config referenced a missing `c172.xml`; FG aborted with "Unknown exception in the main loop".
5. **Assumed Xvfb would just work.** Qt needed `libxcb-cursor0` and a 3-second warm-up before fgfs launched.
6. **Did not pass a data root.** FG logged "Cannot find the specified aircraft … in paths:" with an empty list; fixed with explicit `FG_ROOT`/`--fg-root`.
7. **Passed an absolute `--aircraft=/path/MD90-set.xml`.** FG parsed the aircraft name as `xml`; correct approach is `--fg-aircraft=<root dir>` plus `--aircraft=<name>`.
8. **No timeout on screenshot curl.** The capture loop hung for 18 minutes; added `--max-time 3 --connect-timeout 2`.
9. **Assumed scipy/soundfile were available.** They are not in the repo's requirements; rewrote the synth with numpy-only FFT shaping and ffmpeg raw PCM.

## Experience log — (b) right answer, wrong reasoning

1. "Stock cabins would be usable" — the side views exist but show fuselage exterior, not a furnished cabin. Correct answer was still a side view, but the reasoning changed: we must composite our own window frame.
2. "CI can render everything" — GitHub can assemble/encode, but the simulator needs Xvfb/GL and a large data download. Correct architecture (also advised by the expert consult) is: capture the simulation footage in one CI job, then use the normal pipeline for the 11:59:00 render.
3. "A short real recording is the safest base" — it is CC0, but a 2:45 loop repeated 260 times risks audible repetition. Correct answer is procedural synthesis as the bed, with the real CC0 recording as a quiet texture layer.

## Prototypes already produced locally

- `assets/flight_window_frame.png` — original 1920×1080 RGBA overlay, three oval transparent windows, cabin wall, seat/tray, small original "NIGHT FLIGHT / CRUISE / 35,000 ft" screen.
- `sources/flight/flight_proc_60s.wav` — 60s procedural cabin bed, peak -1.0 dB.
- `sources/flight/flight_hybrid_60s.wav` — same bed mixed under CC0 Freesound 868889 at 0.35 relative RMS.
