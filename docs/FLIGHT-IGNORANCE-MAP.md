# Phase 1a — Ignorance map: plane-simulation sleep video

Reference: https://www.youtube.com/watch?v=EfZNObtQqjc — "You're Going to Have the Best Sleep Ever", Dream Airlines, 1,168,459 views, 2026-10-01. Description states: Microsoft Flight Simulator cabin visuals, custom-built cabin designs, real aircraft/cabin sounds, custom white/brown noise, voices by owner or Voicemaker, HND→DFW, plus fair-use disclaimers for moving-map/movie excerpts. No transcript.

Goal: make an original long-form sleep video in that genre, with "real simulation sounds rendered in GitHub" and visuals if possible. Nothing from the reference video may be reused; MSFS content may not be usable commercially without permission.

## 1. Domain facts
- What the reference actually looks like: cabin layout, window view, seat colours, moving map, announcements, flight phase.
- Which sounds define it: engine drone, cabin air/white noise, occasional chime/announcement, turbulence, landing gear, seatbelt sign.
- Which open-source or royalty-free simulators can render a passenger window view in GitHub Actions (FlightGear, jsbsim, etc.), and at what cost/time.
- What licences apply to MSFS, FlightGear scenery, stock cabin/window footage, and Freesound aircraft recordings.

## 2. Domain fundamentals
- Why this genre works: stable drone + gentle variation + "being somewhere" feeling; the passenger perspective is a moving postcard.
- How a long in-flight ambience is built: loopable window scene, continuous engine/cabin bed, rare events, optional announcements.
- How to make a 12-hour file from short unique segments with stream-copy chunking (existing repo pipeline).
- Procedural audio synthesis fundamentals: filtered noise, harmonics, slow modulation, loop crossfades, true peak.

## 3. Deliverable craft
- Thumbnail/title conventions for this niche (front-loaded search phrase, duration, "no music" or flight route).
- Visual composition: window seat view, sky gradient, wing, clouds, cabin interior; TV-friendly thumbnail.
- Sound mix balance: engine low end, cabin hiss, not too many events; sleep-friendly.
- Metadata/description conventions including asset credits and no-copyright claim.

## 4. Reader/audience
- Sleep, study, "armchair travel", aviation fans, people who like being on a plane but not flying.
- Owner's demonstrated preferences: gentle, no sudden events, 60s sample approval first, private upload then explicit publish, 11:59:00 runtime.

## 5. Raw materials
- Reference video frames (metadata/screenshot only; no asset reuse).
- Existing repo pipeline (rain/wind/snow masters, upload scripts, workflows, thumbnail scripts).
- Candidate CC0 aircraft/cabin recordings, CC0/stock cabin-window footage, and/or open-source simulator output.

## Unknowns that must not be guessed
- Whether an actual flight simulator can be run headlessly in GitHub Actions in reasonable time.
- Whether "real simulation sounds" means procedurally synthesised engine noise or field recordings of aircraft interiors.
- Whether the owner wants announcements/voices (reference has them; prior videos have no voice at all).
