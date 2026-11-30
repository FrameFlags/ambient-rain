#!/usr/bin/env python3
"""Verify the pomodoro countdown actually changes in the 1-minute sample."""
import hashlib
import subprocess
import sys

import numpy as np

path = sys.argv[1]
W, H = 854, 480
frames = []
for t in (0, 1, 2, 59):
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-ss", str(t), "-i", path,
        "-frames:v", "1", "-vf", "format=gray",
        "-f", "rawvideo", "-pix_fmt", "gray", "-",
    ])
    frames.append(np.frombuffer(raw, dtype=np.uint8).reshape(H, W).astype(np.int16))
roi = [a[190:270, 350:510] for a in frames]
hashes = {hashlib.sha256(a.tobytes()).hexdigest() for a in roi}
changes = [float(np.abs(roi[i + 1] - roi[i]).mean()) for i in range(len(roi) - 1)]
print(f"[timer] distinct_rois={len(hashes)} changes={[round(x,3) for x in changes]}")
assert len(hashes) >= 3, "timer label is frozen"
assert max(changes) > 0.3, "timer label does not visibly change"
