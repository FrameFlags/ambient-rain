#!/usr/bin/env python3
"""Build a night cabin plate and a window/wing mask from a CC0 Pexels frame.

Mask convention for FFmpeg maskedmerge: WHITE = keep cabin plate, BLACK = show
the FlightGear scenery behind the window. The wing itself stays WHITE.
"""
import argparse
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

W, H = 1920, 1080
CROP_Y = 800


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frame", default="/tmp/pexels_frame2.jpg")
    ap.add_argument("--plate", default="assets/flight_cabin_plate.jpg")
    ap.add_argument("--mask", default="assets/flight_window_mask.png")
    a = ap.parse_args()

    src = Image.open(a.frame).convert("RGB")
    plate = src.crop((0, CROP_Y, 2160, CROP_Y + 1215)).resize((W, H), Image.LANCZOS)
    # Turn the daylight cabin/wing into a dim night interior.
    plate = ImageEnhance.Brightness(plate).enhance(0.30)
    plate = ImageEnhance.Color(plate).enhance(0.68)
    plate = Image.blend(plate, Image.new("RGB", (W, H), (10, 14, 26)), 0.34)
    plate.save(a.plate, quality=94)

    # Start white (keep plate everywhere), then open the window in black.
    mask = Image.new("L", (W, H), 255)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle((160, -80, 1690, 1160), radius=180, fill=0)

    # Restore the wing silhouette (source frame -> cropped/scaled output).
    wing = [(267, 89), (400, 44), (1067, 444), (1689, 622),
            (1689, 889), (444, 311)]
    d.polygon(wing, fill=255)
    # A faint second wing surface / engine fairing.
    d.polygon([(444, 311), (1067, 444), (900, 520), (500, 390)], fill=245)

    mask = mask.filter(ImageFilter.GaussianBlur(5))
    mask.save(a.mask)
    print(f"[plate] {a.plate} {W}x{H}; [mask] {a.mask}")


if __name__ == "__main__":
    main()
