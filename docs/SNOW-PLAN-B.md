# Plan B — snowy-night implementation

Revert point: commit `a17b2bd` on main (grass video public, pipeline green).

| Riskiest assumption | Detection signal | Fallback move |
|---|---|---|
| render-snow.yml parses as valid GitHub Actions YAML | `yaml.safe_load` fails or dispatch says no `workflow_dispatch` | Compare indentation against the fixed render-wind.yml, especially heredocs inside `run: |`; re-validate locally before push |
| Freesound 719961 ("city") has no audible traffic in the snow layer | 60s sample low-frequency rumble or identifiable traffic on headphone check | Switch single layer to Freesound 551118 (CC0, Scotland); keep 719961 only as a documented alternate |
| Straight-speed lamp clip loops invisibly | Visible jump at ~8.1s in the 60s sample | Raise XF from 2.0 to 3.0s; if still visible, use documented candidate B (SPEED=1.5) |
| Full render hits GitHub storage/time limits | assemble job fails or timeout | Reduce CRF to 28, keep hours=1 smoke test first; never upload a failed artifact |
| Upload token scope cannot change visibility | publish-video.yml returns 403 insufficient scopes | Ask owner to change visibility manually in Studio (proven path) |

Checkpoints: (1) local API parse + 60s sample open; (2) commit/push; (3) 1h smoke; (4) 12h private; (5) visibility. Each checkpoint gets a runnable check before the next begins.
