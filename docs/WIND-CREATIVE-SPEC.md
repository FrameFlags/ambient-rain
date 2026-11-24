# Creative spec — windy grassy coast (revised 2026-11-24)

The first draft (coastal cottage interior, building howl) was reviewed by the
channel owner and rejected. This is the approved replacement.

## Core idea

> Standing in a vast grassland stretching to the horizon under a moving sky: wind through the grass only — quiet, natural and unbroken.

## Decisions

| Item | Decision |
|---|---|
| Camera | POV / ground level across endless grass to the horizon, cloudy moving sky |
| Wind | Gentle, continuous wind through grass — nothing sudden |
| Thunder | **Removed** — no thunder, no rain, no coastal wash, no separate gust layer |
| Excluded | Building howl, window/window-frame creaks, rain on glass, music, voice |
| Atmosphere | Open, airy, peaceful, overcast |
| Runtime | 11:59:00 (43,140 s) |

## Audio layers

1. Tall-grass prairie wind — continuous open-field bed
2. Very quiet close grass rustle — a whisper of foreground detail

Only these two grass layers are used.

## Acceptance tests

**Eyes closed:** would a listener imagine standing in a vast open grassland with wind moving through the grass?
**Sound off:** would a viewer see wind moving grass and a wide sky to the horizon?

## Technical constraints

- 60 s seamless video master; 600 s PCM audio master; AAC encoded once at final mux.
- 719 × 60 s stream-copy chunks; final A/V streams both exactly 43,140 s.
- Licences: CC0 / PD / Pexels only. No NC, SA, ND or unknown.
- No long files locally — short samples only; long render on GitHub Actions.
- Upload privately. **Do not publish** until the owner explicitly approves after watching the private upload.
