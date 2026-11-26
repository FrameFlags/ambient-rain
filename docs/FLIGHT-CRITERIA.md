# Criteria — passenger-window flight simulation sleep video

- [ ] FlightGear capture job completes and produces a real outside window-seat view over city lights/clouds, with no HUD or panel. Evidence: artifact `outside.mp4` and first-frame image from a successful CI run.
- [ ] Captured view is composited with our original transparent cabin overlay and the result reads as a passenger window seat. Evidence: 60s review sample, owner approval.
- [ ] Audio is engine + cabin hum only: no voice, no music, no sudden chime unless explicitly added later. Evidence: bed analysis; 60s sample.
- [ ] Final audio bed is continuous, loopable without clicks, true peak ≤ -2 dBTP after loudnorm, and lasts exactly 43,140 s. Evidence: pipeline assertions.
- [ ] Final video is 1920×1080/30fps, exactly 43,140 s, and >5 GB. Evidence: ffprobe + encode job log.
- [ ] Asset register proves every external asset is CC0/GPL-clean, with URLs and licences; no MSFS, reference-video, movie or map assets used. Evidence: `sources/flight/README.md`.
- [ ] 60s sample reviewed and approved before the 10-minute pilot; pilot reviewed before the full render.
- [ ] Full upload is private first; publication only after explicit owner approval.
- [ ] Failure case: if FlightGear capture cannot produce a believable view after the documented attempts, fall back to the procedural sky/wing render (candidate C) and report the compromise.
