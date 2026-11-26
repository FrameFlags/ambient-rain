#!/usr/bin/env python3
"""Original transparent cabin overlay for the FlightGear window-seat view.

Inspired by the composition of a night passenger flight (windows + dark cabin),
but drawn from scratch here — no reference artwork is copied.
"""
import argparse

from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
WINDOWS = [(70, 90, 620, 820), (790, 210, 1080, 790), (1190, 300, 1430, 750)]


def font(size):
    for p in ["/System/Library/Fonts/Supplemental/Arial.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="assets/flight_window_frame.png")
    a = ap.parse_args()

    wall = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(wall)
    d.rectangle((0, 0, W, H), fill=(31, 31, 34, 246))
    # Overhead bin and side panel shading.
    d.polygon([(0, 0), (W, 0), (W, 130), (0, 230)], fill=(44, 44, 48, 250))
    d.polygon([(0, 900), (W, 820), (W, H), (0, H)], fill=(20, 20, 23, 252))

    # Transparent window holes.
    mask = Image.new("L", (W, H), 255)
    md = ImageDraw.Draw(mask)
    for box in WINDOWS:
        md.ellipse(box, fill=0)
    wall.putalpha(Image.composite(wall.getchannel("A"), Image.new("L", (W, H), 0), mask))

    # Original swept-wing silhouette seen through the windows (no copied artwork).
    wing = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    wd = ImageDraw.Draw(wing)
    wd.polygon([(0, 770), (520, 690), (1010, 735), (1010, 825), (0, 865)],
               fill=(9, 11, 16, 205))
    wd.polygon([(0, 770), (520, 690), (700, 700), (180, 800)],
               fill=(24, 28, 36, 170))
    wd.ellipse((560, 700, 700, 760), fill=(16, 19, 25, 200))
    wall = Image.alpha_composite(wall, wing)

    # Window rims: outer bright, inner dark.
    d = ImageDraw.Draw(wall)
    for x0, y0, x1, y1 in WINDOWS:
        d.ellipse((x0 - 12, y0 - 12, x1 + 12, y1 + 12), outline=(150, 150, 152, 255), width=16)
        d.ellipse((x0, y0, x1, y1), outline=(18, 18, 20, 255), width=10)
        d.ellipse((x0 + 8, y0 + 8, x1 - 8, y1 - 8), outline=(205, 205, 200, 90), width=3)

    # Seat back and tray table, bottom right.
    d.rounded_rectangle((1320, 780, 1920, 1080), radius=70, fill=(26, 32, 40, 255))
    d.rounded_rectangle((1380, 830, 1900, 1080), radius=55, fill=(38, 46, 57, 255))
    d.rectangle((1240, 930, 1520, 970), fill=(70, 72, 76, 255))
    d.rectangle((1280, 900, 1330, 940), fill=(96, 98, 102, 255))

    # Small original seat-back screen — no airline branding copied.
    d.rounded_rectangle((1470, 350, 1880, 720), radius=18, fill=(8, 10, 14, 255),
                        outline=(80, 82, 86, 255), width=6)
    f = font(34)
    d.text((1520, 400), "NIGHT FLIGHT", font=f, fill=(232, 176, 96, 255))
    d.text((1520, 455), "CRUISE", font=f, fill=(200, 205, 215, 230))
    d.text((1520, 510), "35,000 ft", font=f, fill=(160, 165, 175, 220))

    wall.save(a.out)
    print(f"[overlay] {a.out} {W}x{H} RGBA")


if __name__ == "__main__":
    main()
