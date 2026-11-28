#!/usr/bin/env python3
"""Compare first/last frames and a sparse motion sample; avoid decoding all RAM."""
import subprocess
import sys
import numpy as np

path = sys.argv[1]
W, H = 320, 180


def frames(expr):
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", path,
        "-vf", f"select='{expr}',scale={W}:{H},format=rgb24",
        "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
    ])
    return np.frombuffer(raw, dtype=np.uint8).reshape(-1, H, W, 3).astype(np.int16)


nframes = int(subprocess.check_output([
    "ffprobe", "-v", "error", "-select_streams", "v:0",
    "-show_entries", "stream=nb_frames", "-of", "csv=p=0", path,
]).decode().strip())
first = frames("eq(n,0)")
last = frames(f"eq(n,{nframes - 1})")
if len(first) == 0 or len(last) == 0:
    raise SystemExit("could not extract boundary frames")
mad = float(np.abs(first[0] - last[0]).mean())
sample = frames("not(mod(n,600))")
steps = np.abs(sample[1:] - sample[:-1]).mean(axis=(1, 2, 3))
median_step = float(np.median(steps))
print(f"[loop] first_last_mad={mad:.3f} median_step={median_step:.3f}")
assert mad <= max(25.0, median_step * 25), "loop boundary jump too large"
