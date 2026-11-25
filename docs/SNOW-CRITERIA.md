# Criteria — snowy-night ambience video

- [ ] 60s review sample uses the approved candidate A: straight-speed street-lamp clip, single CC0 snowfall layer.
- [ ] Every asset has a verified licence record: Freesound 719961 CC0, Pexels 10402286 Pexels Free License.
- [ ] No reference-video footage or audio is used; only the style is recreated.
- [ ] 60s visual master is exactly 1800 frames at 1920x1080/30fps; loop crossfade has no visible jump at the loop point.
- [ ] 600s audio master is exactly 600s, snowfall only (no wind, rain, music, voice, traffic, footsteps).
- [ ] Local YAML parse of `.github/workflows/render-snow.yml` succeeds and `workflow_dispatch` inputs are present.
- [ ] 1-hour cloud smoke test passes all jobs including duration and decoded-AAC true-peak assertions.
- [ ] Full 12h render reports final duration exactly 43140.000000 and size > 5 GB.
- [ ] Private upload succeeds, custom thumbnail sets, and YouTube Studio shows Private + ~11:59:01 before publication.
- [ ] User explicitly approves publication before the video is made public.
- [ ] Failure case: if the new workflow dispatch returns "Workflow does not have workflow_dispatch trigger", YAML indentation is re-validated before retrying.
