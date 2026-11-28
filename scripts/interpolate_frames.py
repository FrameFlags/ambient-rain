#!/usr/bin/env python3
"""Generate smooth intermediate frames between unique FlightGear stills."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

src = Path(sys.argv[1])
out = Path(sys.argv[2])
steps = int(sys.argv[3]) if len(sys.argv) > 3 else 60
out.mkdir(parents=True, exist_ok=True)
files = sorted(src.glob('u*.png'))
assert len(files) >= 2, 'need at least two unique frames'
frames = [np.asarray(Image.open(p).convert('RGB'), dtype=np.float32) for p in files]
n = 0
for a, b in zip(frames[:-1], frames[1:]):
    for k in range(steps):
        w = k / steps
        blended = (a * (1 - w) + b * w).astype(np.uint8)
        Image.fromarray(blended).save(out / f'frame_{n:06d}.png')
        n += 1
print(f'[interp] {len(frames)} unique -> {n} frames at {steps} steps/pair')
