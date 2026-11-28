#!/usr/bin/env python3
"""Make the approved FlightGear cloud band tile seamlessly in X and Y."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image

src = Path(sys.argv[1] if len(sys.argv) > 1 else 'cloudloop_image/first_frame.png')
out = Path(sys.argv[2] if len(sys.argv) > 2 else 'cloudloop_image/cloud_tile.png')
N = 512
BAND = 230  # crop menu bar and sky; keep the approved cumulus deck

im = Image.open(src).convert('RGB')
im = im.crop((0, BAND, im.width, im.height)).resize((N, N), Image.LANCZOS)
a = np.asarray(im).astype(np.float32)


def alpha(n, blend=72):
    ramp = np.linspace(0.0, 1.0, blend, dtype=np.float32)
    mid = np.ones(n - 2 * blend, dtype=np.float32)
    return np.concatenate([ramp[::-1], np.zeros(n - 2 * blend, dtype=np.float32), ramp])

# Vertical wrap, then horizontal wrap. Only the seam bands are blended; the
# body of the approved frame is untouched.
av = alpha(N)[:, None, None]
a = a * (1 - av) + np.roll(a, N // 2, axis=0) * av
ah = alpha(N)[None, :, None]
a = a * (1 - ah) + np.roll(a, N // 2, axis=1) * ah

Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(out)
print(f'[tile] {src} -> {out} crop_y={BAND} size={N}x{N}')
