# Creative spec — windy cliff cottage (approved 2026-11-24)

Approved by channel owner. This is the gate before asset acquisition and code.

## Core idea

> The outside world is powerful; the inside world is sheltered. The viewer feels safe indoors while constantly aware of wind pressing against the house.

## Decisions

| Item | Decision |
|---|---|
| Camera | Fixed interior shot looking out through a window |
| House | Old stone/wooden coastal cottage |
| Wind | Steady moderate bed, occasional natural gusts, never storm-like |
| Extra sounds | Wind + rare window/frame creaks; no rain, no thunder, no waves, no music, no voice |
| Atmosphere | Warm and cosy, muted overcast/dusk light |
| Runtime | 11:59:00 (43,140 s) — under YouTube's hard 12 h limit |

## Audio layers (target, not fader values)

1. Distant exterior wind — continuous coastal bed (35–45%)
2. Wind interacting with the building — creates the indoor perspective (25–35%)
3. Low, muffled interior wind — shelter (15–20%)
4. Rare window/frame creaks — realism (5–10%)
5. Very quiet room tone — avoids an empty, artificial soundscape (0–5%)

## Acceptance tests

**Eyes closed:** would a listener imagine sitting safely inside a house while strong wind moves around the building outside?
**Sound off:** would a viewer understand they are inside a house on an exposed coast?

## Explicitly reject

Drone-over-cliff as the main shot; loud crashing waves; storm imagery; thunder; rain on glass; constant whistling; violent window banging; frequent creaking; fast visual movement; synthetic/generated wind.

## Technical constraints (inherited from the rain video)

- 60 s seamless video master; 600 s PCM audio master; AAC encoded only at final mux.
- 719 × 60 s stream-copy chunks; final A/V streams both exactly 43,140 s.
- Source licences: CC0 / PD / Pexels / CC BY 4.0 with attribution. Exclude NC, SA, ND and unknown.
- No long files locally — only short samples (≤10 min). Long render/upload happens only on GitHub Actions.
- Upload privately, verify playback, then publish only after owner approval.
