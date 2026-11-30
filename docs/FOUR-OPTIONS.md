# Four 480p ambience options

This phase builds four one-minute 480p samples entirely on GitHub Actions.
Nothing is rendered locally and nothing is uploaded to YouTube.

| Option | Artifact | Visual | Audio |
|---|---|---|---|
| 1. Clouds + rain black-screen | `option-1-clouds-rain` | Darkened Nightscape cloud loop | Rain/wind bed at sleep loudness |
| 2. Rain + brown noise | `option-2-rain-brown` | Near-black cloud silhouette | Rain + deterministic CI brown noise |
| 3. ADHD pomodoro | `option-3-adhd-pomodoro` | Dark animated grain with visible 25/5 countdown | Brown noise with light rain |
| 4. Dark academia | `option-4-dark-academia` | Moody graded Pexels clip with vignette | Soft generated fireplace crackle + snow/wind |

## Why these four

Research found that black-screen noise/rain owns the largest cumulative view
totals, brown noise is a durable focus/sleep trend, pomodoro + brown noise is
the strongest recent hybrid signal, and dark academia aesthetically themed
ambience is one of the few formats with strong recent uploads.

Caveat: YouTube view counts are cumulative and confounded by upload age. These
samples test format fit, not guaranteed reach.

## Dispatch

```bash
gh workflow run render-four-options.yml --repo FrameFlags/ambient-rain \
  --ref main -f cloud_run_id=46144193723
```

After the run completes, download only the four artifacts locally:

```bash
mkdir -p build/options_480p
for a in option-1-clouds-rain option-2-rain-brown option-3-adhd-pomodoro option-4-dark-academia; do
  gh run download RUN_ID --repo FrameFlags/ambient-rain --name "$a" --dir build/options_480p
done
```

Each output is 854x480, 30fps, 60s, H.264/AAC. Acceptance criteria live in
`docs/CRITERIA-FOUR-OPTIONS.md`.
