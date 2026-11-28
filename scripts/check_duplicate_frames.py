#!/usr/bin/env python3
"""Reject a render if adjacent frames are identical when motion is expected."""
import subprocess
import sys
import numpy as np

path = sys.argv[1]
threshold = float(sys.argv[2]) if len(sys.argv) > 2 else 0.15
W, H = 160, 90
raw = subprocess.check_output([
    "ffmpeg", "-v", "error", "-i", path,
    "-vf", f"scale={W}:{H},format=gray",
    "-f", "rawvideo", "-pix_fmt", "gray", "-",
])
f = np.frombuffer(raw, dtype=np.uint8).reshape(-1, H, W).astype(np.int16)
d = np.abs(f[1:] - f[:-1]).mean(axis=(1, 2))
dupes = int((d < threshold).sum())
print(f"[dupes] {path} frames={len(f)} identical_pairs={dupes} "
      f"mean={float(d.mean()):.3f} min={float(d.min()):.3f}")
assert dupes == 0, f"{dupes} adjacent frame pairs are identical"
