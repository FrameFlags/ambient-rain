#!/usr/bin/env python3
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw
import numpy as np

root = Path('build/image_stills')
tile = np.asarray(Image.open('cloudloop_image/cloud_tile.png').convert('RGB')).astype(int)
vwrap = np.abs(tile[0] - tile[-1]).mean()
hwrap = np.abs(tile[:, 0] - tile[:, -1]).mean()
vint = np.abs(tile[1:] - tile[:-1]).mean()
hint = np.abs(tile[:, 1:] - tile[:, :-1]).mean()
print(f'[verify] tile wrap v={vwrap:.3f}/{vint:.3f} h={hwrap:.3f}/{hint:.3f}')
assert vwrap < 3 * vint and hwrap < 3 * hint, 'tile seam visible'
first = np.asarray(Image.open(root / 'A_0.png').convert('RGB')).astype(int)
last = np.asarray(Image.open(root / 'A_4.png').convert('RGB')).astype(int)
mid = np.asarray(Image.open(root / 'A_2.png').convert('RGB')).astype(int)
d = np.abs(first - last)
m = np.abs(first - mid)
print(f'[verify] endpoint max={d.max()} mean={d.mean():.4f} motion={m.max()}')
assert d.max() <= 20, 'loop endpoint mismatch'
assert m.max() > 5, 'frozen loop'

thumbs = []
for i, t in enumerate([0, 0.25, 0.5, 0.75, 1]):
    im = Image.open(root / f'A_{i}.png').convert('RGB')
    im.thumbnail((480, 270))
    tile = ImageOps.expand(im, border=2, fill='white')
    ImageDraw.Draw(tile).text((8, 8), f'first-frame t={t}', fill='yellow')
    thumbs.append(tile)
sheet = Image.new('RGB', (5 * thumbs[0].width, thumbs[0].height), 'black')
for i, tile in enumerate(thumbs):
    sheet.paste(tile, (i * tile.width, 0))
sheet.save(root / 'contact_sheet.jpg', quality=90)
print('[verify] sheet written')
