#!/usr/bin/env python3
"""Make a night cabin overlay from a licensed Pexels row-of-windows photo.

Bright orange window panes are detected and made transparent so animated night
imagery can be composited behind them. Pexels licence: free use, no attribution
required (credit still given in the video description).
"""
import argparse
from PIL import Image, ImageEnhance, ImageFilter
import numpy as np

W, H = 1920, 1080


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="sources/flight/cabin_row_pexels_4423512.jpg")
    ap.add_argument("--out", default="assets/flight_cabin_overlay_v3.png")
    a = ap.parse_args()

    src = Image.open(a.src).convert("RGB")
    w, h = src.size
    crop_h = int(w * 9 / 16)
    bright = src.crop((0, 0, w, crop_h)).resize((W, H), Image.LANCZOS)
    plate = ImageEnhance.Brightness(bright).enhance(0.26)
    plate = ImageEnhance.Color(plate).enhance(0.65)
    plate = Image.blend(plate, Image.new("RGB", (W, H), (12, 16, 26)), 0.32)

    hsv = np.asarray(bright.convert("HSV"))
    v = hsv[..., 2].astype(int)
    s = hsv[..., 1].astype(int)
    hue = hsv[..., 0].astype(int)
    # Warm bright panes; exclude white ceiling lights by requiring saturation.
    warm = (v > 140) & (s > 35) & (hue < 100)
    # Windows live on the left/middle wall band.
    yy, xx = np.mgrid[0:H, 0:W]
    band = (xx < 0.72 * W)
    mask = Image.fromarray((warm & band).astype(np.uint8) * 255, "L")
    mask = mask.filter(ImageFilter.MaxFilter(9))
    mask = mask.filter(ImageFilter.GaussianBlur(4))

    alpha = Image.eval(mask, lambda p: 255 - p)
    rgba = plate.convert("RGBA")
    rgba.putalpha(alpha)
    rgba.save(a.out)
    print(f"[overlay v3] {a.out} {W}x{H} RGBA")


if __name__ == "__main__":
    main()
