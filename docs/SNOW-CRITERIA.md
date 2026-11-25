# Criteria — snowy-night ambience video

- [x] 60s review sample uses the approved candidate A: straight-speed street-lamp clip, single CC0 snowfall layer. Evidence: `snow_review_A_60s.mp4`, owner selected "A — straight + single layer".
- [x] Every asset has a verified licence record: Freesound 719961 CC0 (peer re-verified live on Freesound), Pexels 10402286 Pexels Free License. Evidence: `sources/snow/README.md`.
- [x] No reference-video footage or audio is used; only the style is recreated. Evidence: asset register and metadata.
- [x] 60s visual master is exactly 1800 frames at 1920x1080/30fps; loop crossfade has no visible jump at the loop point. Evidence: `make_snow_video_master.sh` dynamic assertion; cloud video-master job passed; owner approved the 60s sample.
- [x] 600s audio master is exactly 600s, snowfall only (no wind, rain, music, voice, traffic, footsteps). Evidence: audio-master job passed 600s assertion; `make_snow_mix.py --variant single` uses only Freesound 719961.
- [x] Local YAML parse of `.github/workflows/render-snow.yml` succeeds and `workflow_dispatch` inputs are present. Evidence: `yaml.safe_load` after every workflow edit.
- [x] 1-hour cloud smoke test passes all jobs including duration and decoded-AAC true-peak assertions. Evidence: run 45557969335, all 5 jobs green, `final duration=3540.000000`, `decoded AAC true peak: -2.04 dBTP`.
- [x] Full 12h render reports final duration exactly 43140.000000 and size > 5 GB. Evidence: run 45560472757, `duration=43140.000000`, `size=34120893726`, true peak -2.02 dBTP.
- [x] Private upload succeeds, custom thumbnail sets, and YouTube Studio shows Private + ~11:59:01 before publication. Evidence: upload log `[upload] done: https://www.youtube.com/watch?v=-Ep5B0ToQAI`, `[upload] thumbnail set`; Studio edit page shows Private and 11:59:01.
- [ ] User explicitly approves publication before the video is made public. Status: pending — video remains Private.
- [x] Failure case: if the new workflow dispatch returns "Workflow does not have workflow_dispatch trigger", YAML indentation is re-validated before retrying. Evidence: YAML validated locally before every push; dispatch worked first time.

Extra failure found and fixed during smoke test: loudnorm JSON was suppressed by `ffmpeg -v error`, so the true-peak regex had no input. Fixed in both render workflows to `ffmpeg -hide_banner -nostats` with a robust regex; rerun smoke test passed.
