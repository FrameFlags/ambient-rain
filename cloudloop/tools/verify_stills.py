#!/usr/bin/env python3
"""Compare loop endpoints and build a contact sheet from variant stills."""
import sys
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw
import numpy as np

root = Path(sys.argv[1] if len(sys.argv) > 1 else 'build/cloud_stills')
variants = ['A', 'B', 'C']
thumbs = []
for v in variants:
    first = np.asarray(Image.open(root / f'{v}_0.png').convert('RGB')).astype(int)
    last = np.asarray(Image.open(root / f'{v}_4.png').convert('RGB')).astype(int)
    diff = np.abs(first - last)
    middle = np.asarray(Image.open(root / f'{v}_2.png').convert('RGB')).astype(int)
    motion = np.abs(first - middle).max()
    print(f'[verify] {v} endpoint max={diff.max()} mean={diff.mean():.4f} motion={motion}')
    assert diff.max() <= 20, f'{v} loop endpoint mismatch'
    assert motion > 5, f'{v} loop is frozen'
    for i in range(5):
        im = Image.open(root / f'{v}_{i}.png').convert('RGB')
        im.thumbnail((480, 270))
        tile = ImageOps.expand(im, border=2, fill='white')
        d = ImageDraw.Draw(tile)
        d.text((8, 8), f'{v} t={[0,.25,.5,.75,1][i]}', fill='yellow')
        thumbs.append(tile)

cols = 5
rows = (len(thumbs) + cols - 1) // cols
w, h = thumbs[0].size
sheet = Image.new('RGB', (cols * w, rows * h), 'black')
for n, tile in enumerate(thumbs):
    sheet.paste(tile, ((n % cols) * w, (n // cols) * h))
sheet.save(root / 'contact_sheet.jpg', quality=90)
print(f'[verify] contact sheet: {root / "contact_sheet.jpg"}')
