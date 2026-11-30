#!/usr/bin/env python3
"""Reject a preview that is flat, frozen, or carries no visible detail."""
import subprocess
import sys

import numpy as np

path = sys.argv[1]
W, H = 160, 90
raw = subprocess.check_output([
    "ffmpeg", "-v", "error", "-i", path,
    "-vf", f"scale={W}:{H},format=gray",
    "-f", "rawvideo", "-pix_fmt", "gray", "-",
])
f = np.frombuffer(raw, dtype=np.uint8).reshape(-1, H, W).astype(np.int16)
luma_std = float(f.std())
edges = np.abs(np.diff(f, axis=2)).mean()
motion = float(np.abs(f[1:] - f[:-1]).mean())
print(f"[content] luma_std={luma_std:.3f} edges={edges:.3f} motion={motion:.3f}")
assert luma_std >= 5.0, f"flat image: luma_std={luma_std}"
assert edges >= 0.3, f"no visible detail: edges={edges}"
assert motion >= 0.02, f"frozen video: motion={motion}"
