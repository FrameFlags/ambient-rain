# Criteria: four 480p ambience options

All checks run on GitHub Actions; local role is dispatch, download, inspect.

- [x] Workflow `render-four-options.yml` dispatches a 4-way matrix and produces four artifacts.
- [x] Each artifact is exactly one MP4 named per variant, 854x480, 30fps, 60.0s video and >=60.0s audio.
- [x] Variant 1 is clouds + rain, dark/black-screen grade, no music.
- [x] Variant 2 is rain + CI-generated brown noise, no music.
- [x] Variant 3 shows a visibly changing 25/5 pomodoro timer in the 1-minute sample.
- [x] Variant 4 is moody rain/window visual with soft fireplace + snow/wind ambience, no music.
- [x] Brown noise is generated deterministically in CI from a fixed seed; no third-party audio source is added.
- [x] Every build logs the source/license line for each media file it uses.
- [x] Each output has `scene_cuts=0` and zero adjacent duplicate frames.
- [x] Loudness: sleep-style variants <= -24 LUFS; focus/pomodoro <= -20 LUFS; true peak <= -3 dBTP.
- [x] Locally, only four 480p MP4s are downloaded into `AmbientRain/build/options_480p/`.
- [x] No YouTube upload occurs in this phase.
- [x] Failure case: if the Nightscape artifact is expired, CI fails with a clear message naming the run ID to regenerate; it does not silently substitute footage.

## Riskiest assumptions / plan B

1. Nightscape artifact from run `46144193723` still exists.
   - Detection: `gh run download` fails in the cloud/rain variants.
   - Fallback: re-dispatch `render-nightscape-10m.yml` and pass its run ID as workflow input.
2. Pexels/Freesound source URLs still resolve.
   - Detection: curl/ffmpeg fetch failure in CI.
   - Fallback: use already registered CC0/Pixabay files from `sources/`; log the exact replacement.
3. Generated pomodoro overlay actually changes over 60s.
   - Detection: frame differ at t=0,30,59 fails.
   - Fallback: regenerate with a larger font and higher-contrast timer colors.

## Evidence (run 46337008131)

- All four jobs succeeded; four artifacts downloaded locally to `build/options_480p/`.
- Each preview: 854x480, 30fps, 60.000s, video+audio.
- `scene_cuts=0` and `identical_pairs=0` for all four.
- Content floors passed for cloud/rain/brown/dark variants; timer gate passed with 4 distinct ROI states.
- Loudness: -25.0 / -23.0 / -23.0 / -25.6 LUFS; peaks -10.9 / -8.3 / -4.0 / -6.1 dBFS.
- No YouTube upload occurred.
