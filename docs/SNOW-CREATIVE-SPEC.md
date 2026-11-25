# Creative spec — snowy night (2026-11-25)

## Core idea

> A quiet night street under a single street lamp: steady snowfall through the cone of light, nothing else happening.

## Decisions

| Item | Decision |
|---|---|
| Scene | Street lamp at night, falling snow, warm glow in cold darkness |
| Camera | Static, straight speed (owner rejected slower candidate) |
| Sound | **Snowfall only** — one CC0 recording, gentle, no wind/rain/music/voice |
| Runtime | 11:59:00 (43,140 s) |
| Reference | Style only: MOwwExzrVyQ. No assets reused. |

## Accepted candidate

**A** — straight-speed footage, single granular snow layer.
Fallback: **B** — 1.5× slower footage with two snow layers, warmer grade.

## Audio layers

1. Snowfall Ambience, City (Freesound 719961, CC0) at -27 dB

## Acceptance tests

**Eyes closed:** would a listener hear only steady, gentle snowfall?
**Sound off:** would a viewer see snow falling through warm streetlight at night?

## Technical constraints

- 60 s seamless video master at 30 fps; 600 s PCM audio master; AAC once at final mux.
- 719 × 60 s stream-copy chunks; final A/V streams both exactly 43,140 s.
- Upload privately; **do not publish** until the owner explicitly approves after watching the private upload.
