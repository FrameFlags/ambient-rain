#!/usr/bin/env python3
"""Make the flight-video thumbnail from a reviewed sample frame."""
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

W, H = 1280, 720


def font(size, bold=False):
    path = ("/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else
            "/System/Library/Fonts/Supplemental/Arial.ttf")
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frame", default="/tmp/flight_sample_frame2.jpg")
    ap.add_argument("--out", default="assets/thumbnail_flight.jpg")
    a = ap.parse_args()

    im = Image.open(a.frame).convert("RGB").resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Brightness(im).enhance(1.25)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 190), fill=(0, 0, 0))
    d.text((52, 36), "NIGHT FLIGHT", font=font(82, True), fill=(245, 190, 110))
    d.text((54, 132), "12 HOURS  ·  PLANE SOUNDS FOR SLEEP  ·  NO MUSIC",
           font=font(29), fill=(230, 232, 238))
    im.save(a.out, quality=92)
    print(f"[thumbnail] {a.out} {W}x{H}")


if __name__ == "__main__":
    main()
