#!/usr/bin/env python3
"""Check loudness summary produced by ffmpeg ebur128 in CI."""
import re
import sys

path = sys.argv[1]
max_lufs = float(sys.argv[2])
text = open(path, encoding="utf-8", errors="replace").read()
summary = text[text.rfind("Summary:"):] if "Summary:" in text else text
i = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", summary)
peak = re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS", summary)
if not i or not peak:
    raise SystemExit(f"[loudness] could not parse ebur128 summary in {path}")
lufs, tp = float(i[-1]), float(peak[-1])
print(f"[loudness] I={lufs:.1f} LUFS Peak={tp:.1f} dBFS limit={max_lufs:.1f}")
assert lufs >= -40.0, f"near-silent audio: {lufs}"
assert lufs <= max_lufs, f"too loud: {lufs} > {max_lufs}"
assert tp <= -3.0, f"true peak too high: {tp}"
