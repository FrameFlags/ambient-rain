#!/usr/bin/env python3
"""Original three-window night cabin plate, inspired by the reference composition.

No reference artwork or MSFS asset is copied: the wall texture, rims, screen and
seat are generated here from gradients/noise. Mask convention for maskedmerge:
WHITE = keep cabin plate, BLACK = show FlightGear scenery through the window.
"""
import argparse
import math
import random
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
WINDOWS = [
    (-70, -20, 520, 880),
    (810, 170, 1135, 800),
    (1225, 285, 1435, 745),
]


def gradient(size, top, bottom):
    w, h = size
    im = Image.new("RGB", size)
    px = im.load()
    for y in range(h):
        t = y / max(1, h - 1)
        c = tuple(int(top[i] * (1 - t) + bottom[i] * t) for i in range(3))
        for x in range(w):
            px[x, y] = c
    return im


def noise(im, amount=6):
    px = im.load()
    w, h = im.size
    for _ in range(90000):
        x = random.randrange(w); y = random.randrange(h)
        r, g, b = px[x, y]
        d = random.randint(-amount, amount)
        px[x, y] = (max(0, min(255, r + d)), max(0, min(255, g + d)),
                    max(0, min(255, b + d)))
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plate", default="assets/flight_cabin_plate_v2.jpg")
    ap.add_argument("--mask", default="assets/flight_window_mask_v2.png")
    args = ap.parse_args()
    random.seed(7)

    plate = gradient((W, H), (48, 36, 28), (16, 13, 12))
    noise(plate, 7)
    d = ImageDraw.Draw(plate)

    # Overhead bin and ceiling shadow.
    d.polygon([(0, 0), (W, 0), (W, 130), (850, 235), (0, 300)], fill=(26, 22, 20))
    d.polygon([(0, 0), (W, 0), (W, 55), (0, 120)], fill=(9, 8, 8))
    d.line((0, 300, 850, 235, W, 130), fill=(70, 58, 48), width=5)

    # Wall panel seams.
    for x0, x1 in [(560, 800), (1160, 1210)]:
        d.rectangle((x0, 120, x1, H), fill=(30, 24, 20))
        d.line((x0, 120, x0, H), fill=(64, 52, 43), width=3)
        d.line((x1, 120, x1, H), fill=(10, 8, 7), width=3)

    # Window rims: dark outer well, silver bevel, inner shadow.
    for x0, y0, x1, y1 in WINDOWS:
        d.ellipse((x0 - 26, y0 - 26, x1 + 26, y1 + 26), fill=(20, 17, 15))
        d.ellipse((x0 - 14, y0 - 14, x1 + 14, y1 + 14),
                  outline=(128, 120, 110), width=14)
        d.ellipse((x0, y0, x1, y1), outline=(8, 7, 7), width=18)
        d.ellipse((x0 + 12, y0 + 12, x1 - 12, y1 - 12),
                  outline=(160, 150, 138), width=4)
        # Small air vent below each window.
        cx, cy = (x0 + x1) // 2, min(H - 60, y1 + 62)
        d.ellipse((cx - 18, cy - 18, cx + 18, cy + 18), fill=(18, 15, 13),
                  outline=(88, 78, 68), width=4)

    # Seat-back screen with an ORIGINAL simple route graphic.
    sx0, sy0, sx1, sy1 = 1385, 430, 1900, 830
    d.rounded_rectangle((sx0 - 12, sy0 - 12, sx1 + 12, sy1 + 12), radius=18,
                        fill=(14, 12, 11))
    d.rounded_rectangle((sx0, sy0, sx1, sy1), radius=12, fill=(7, 12, 20),
                        outline=(70, 62, 55), width=5)
    d.text((sx0 + 24, sy0 + 18), "Dream Flight   HND - DFW",
           fill=(235, 190, 120))
    d.text((sx0 + 24, sy0 + 58), "Departing Tokyo   6,688 miles to go",
           fill=(190, 205, 220))
    # Route line and two endpoints (no real map artwork).
    d.line((sx0 + 60, sy1 - 110, sx1 - 90, sy1 - 160), fill=(230, 200, 140), width=4)
    d.ellipse((sx0 + 45, sy1 - 125, sx0 + 75, sy1 - 95), fill=(245, 220, 160))
    d.ellipse((sx1 - 105, sy1 - 175, sx1 - 75, sy1 - 145), fill=(245, 220, 160))
    d.text((sx0 + 30, sy1 - 85), "TOKYO", fill=(210, 215, 225))
    d.text((sx1 - 110, sy1 - 135), "Dallas / DFW", fill=(210, 215, 225))

    # Tray table, glass and seat edge at bottom right.
    d.polygon([(1180, 880), (1540, 790), (1920, 840), (1920, 1080), (1180, 1080)],
              fill=(28, 24, 23))
    d.rounded_rectangle((1450, 940, 1660, 1080), radius=60, fill=(36, 30, 28))
    d.ellipse((1560, 830, 1625, 905), outline=(180, 170, 155), width=6)

    plate.save(args.plate, quality=94)

    # Mask: black through the three window openings only.
    mask = Image.new("L", (W, H), 255)
    md = ImageDraw.Draw(mask)
    for x0, y0, x1, y1 in WINDOWS:
        md.ellipse((x0 + 18, y0 + 18, x1 - 18, y1 - 18), fill=0)
    mask = mask.filter(ImageFilter.GaussianBlur(6))
    mask.save(args.mask)
    print(f"[v2 plate] {args.plate}; [v2 mask] {args.mask}")


if __name__ == "__main__":
    main()
