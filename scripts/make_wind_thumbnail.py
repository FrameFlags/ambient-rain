#!/usr/bin/env python3
"""Full-title thumbnail for the windy coastal cottage video.

Pulls one frame from the 60s master, darkens it with a soft gradient, and sets
the complete video title in the project's usual serif/sans typography.
"""
import argparse
import os
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFilter

from make_intro import SANS, SERIF, font

W, H = 2560, 1440
S = W / 1280.0


def shaded(base):
    """Top and bottom gradient so white type stays readable over the footage."""
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    top = int(H * 0.62)
    for y in range(top):
        a = int(185 * (1 - y / top) ** 1.5)
        d.line([(0, y), (W, y)], fill=(6, 10, 18, a))
    bot = int(H * 0.42)
    for y in range(H - bot, H):
        a = int(205 * ((y - (H - bot)) / bot) ** 1.4)
        d.line([(0, y), (W, y)], fill=(6, 10, 18, a))
    return Image.alpha_composite(base.convert("RGBA"), overlay)


def shadow_text(draw, xy, text, fnt, fill, shadow=(0, 0, 0, 220), offset=6 * S):
    x, y = xy
    draw.text((x + offset, y + offset), text, font=fnt, fill=shadow)
    draw.text((x, y), text, font=fnt, fill=fill)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", default="ambient_master_wind_60s.mp4")
    ap.add_argument("--at", type=float, default=2.0)
    ap.add_argument("--out", default="assets/thumbnail_wind.jpg")
    a = ap.parse_args()

    with tempfile.TemporaryDirectory() as td:
        frame = os.path.join(td, "frame.png")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(a.at),
                        "-i", a.video, "-frames:v", "1", frame], check=True)
        img = Image.open(frame).convert("RGB").resize((W, H), Image.LANCZOS)
    img = shaded(img)
    d = ImageDraw.Draw(img)

    title = font(SERIF, 92 * S)
    sub = font(SANS, 40 * S)
    small = font(SANS, 29 * S)

    lines = [("Howling Wind for Sleep", title, 300 * S),
             ("12 Hours Coastal Cottage", title, 430 * S),
             ("(No Music)", sub, 575 * S)]
    for text, fnt, y in lines:
        bb = d.textbbox((0, 0), text, font=fnt)
        x = (W - (bb[2] - bb[0])) / 2
        shadow_text(d, (x, y), text, fnt, (247, 244, 235, 255))

    credit = "Ambientful Ambient Sounds"
    bb = d.textbbox((0, 0), credit, font=small)
    shadow_text(d, ((W - (bb[2] - bb[0])) / 2, 700 * S), credit,
                small, (225, 228, 235, 230))

    out = img.convert("RGB").resize((1280, 720), Image.LANCZOS)
    out.save(a.out, quality=92, subsampling=0)
    print(f"[thumbnail] {a.out} 1280x720")


if __name__ == "__main__":
    main()
