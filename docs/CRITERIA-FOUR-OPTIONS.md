# Criteria: four 480p ambience options

All checks run on GitHub Actions; local role is dispatch, download, inspect.

- [ ] Workflow `render-four-options.yml` dispatches a 4-way matrix and produces four artifacts.
- [ ] Each artifact is exactly one MP4 named per variant, 854x480, 30fps, 60.0s video and >=60.0s audio.
- [ ] Variant 1 is clouds + rain, dark/black-screen grade, no music.
- [ ] Variant 2 is rain + CI-generated brown noise, no music.
- [ ] Variant 3 shows a visibly changing 25/5 pomodoro timer in the 1-minute sample.
- [ ] Variant 4 is moody rain/window visual with soft fireplace + snow/wind ambience, no music.
- [ ] Brown noise is generated deterministically in CI from a fixed seed; no third-party audio source is added.
- [ ] Every build logs the source/license line for each media file it uses.
- [ ] Each output has `scene_cuts=0` and zero adjacent duplicate frames.
- [ ] Loudness: sleep-style variants <= -24 LUFS; focus/pomodoro <= -20 LUFS; true peak <= -3 dBTP.
- [ ] Locally, only four 480p MP4s are downloaded into `AmbientRain/build/options_480p/`.
- [ ] No YouTube upload occurs in this phase.
- [ ] Failure case: if the Nightscape artifact is expired, CI fails with a clear message naming the run ID to regenerate; it does not silently substitute footage.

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
