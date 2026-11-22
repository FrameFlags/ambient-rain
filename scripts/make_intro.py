#!/usr/bin/env python3
"""Elegant title intro — white type, slow fade in and out.

Replaces the old branded card (icon + red SUBSCRIBE pill). It reuses the
project's original title typography from scripts/make_title.py: 4K Didot serif
with letter tracking, an Avenir sans subtitle, a soft shadow and pure white
type. The title fades up from black and fades back to black — nothing else on
screen.

Usage:
  python3 scripts/make_intro.py --out intro.mp4 \
      --title "Rain in the Forest" --sub "by Ambient Rain" --duration 7
"""
import argparse
import os
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 3840, 2160
S = W / 1920.0  # render at 4K, downsample for clean edges

# Shared by make_overlay.py (kept here so there is one typography source).
INK = (10, 14, 30)
CREAM = (235, 230, 215)
RAIN = (125, 180, 220)
RED = (200, 30, 30)

SERIF = [
    "/System/Library/Fonts/Didot.ttc",
    "/System/Library/Fonts/Supplemental/Didot.ttc",
    "/Library/Fonts/Didot.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
]
SANS = [
    "/System/Library/Fonts/Avenir Next.ttc",
    "/System/Library/Fonts/Supplemental/Avenir Next.ttc",
    "/Library/Fonts/Avenir Next.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def font(paths, size):
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, int(size))
    return ImageFont.load_default()


def pick_font(size):
    """Sans font used by the subscribe lower-third overlay."""
    return font([
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ], size)


def fade(t, t0, t1):
    if t <= t0:
        return 0.0
    if t >= t1:
        return 1.0
    return (t - t0) / (t1 - t0)


def tracked(draw, xy, text, fnt, tracking, fill):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x


def tracked_w(draw, text, fnt, tracking):
    return sum(draw.textlength(c, font=fnt) for c in text) + tracking * (len(text) - 1)


def smoothstep(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="intro.mp4")
    ap.add_argument("--title", default="Rain in the Forest")
    ap.add_argument("--sub", default="by Ambient Rain")
    ap.add_argument("--duration", type=float, default=7.0)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--height", type=int, default=1080)
    a = ap.parse_args()

    title_f = font(SERIF, 76 * S)
    sub_f = font(SANS, 26 * S)
    t_track, s_track = 2 * S, 7 * S

    # 4K transparent title layer with soft shadow.
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    m = ImageDraw.Draw(layer)
    tw = tracked_w(m, a.title, title_f, t_track)
    sw = tracked_w(m, a.sub, sub_f, s_track) if a.sub else 0
    tx, ty = (W - tw) / 2, 452 * S
    sx, sy = (W - sw) / 2, 566 * S

    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(shadow)
    if a.sub:
        tracked(ds, (sx, sy), a.sub, sub_f, s_track, (0, 0, 0, 95))
    tracked(ds, (tx, ty), a.title, title_f, t_track, (0, 0, 0, 110))
    shadow = shadow.filter(ImageFilter.GaussianBlur(6 * S))
    layer = Image.alpha_composite(shadow, layer)

    d = ImageDraw.Draw(layer)
    if a.sub:
        tracked(d, (sx, sy), a.sub, sub_f, s_track, (255, 255, 255, 215))
    tracked(d, (tx, ty), a.title, title_f, t_track, (255, 255, 255, 255))

    ow, oh = (1920, 1080) if a.height == 1080 else (1280, 720)
    layer = layer.resize((ow, oh), Image.LANCZOS)
    black = Image.new("RGBA", (ow, oh), (0, 0, 0, 255))

    tmp = tempfile.mkdtemp()
    frames = int(a.duration * a.fps)
    fade = a.duration * 0.36
    for i in range(frames):
        t = i / a.fps
        if t < fade:
            alpha = smoothstep(t / fade)
        elif t > a.duration - fade:
            alpha = smoothstep((a.duration - t) / fade)
        else:
            alpha = 1.0
        if alpha <= 0:
            out = black
        else:
            l = layer.copy()
            l.putalpha(l.getchannel("A").point(lambda v: int(v * alpha)))
            out = Image.alpha_composite(black, l)
        out.convert("RGB").save(f"{tmp}/f{i:04d}.png")

    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-framerate", str(a.fps),
        "-i", f"{tmp}/f%04d.png",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16",
        "-pix_fmt", "yuv420p", "-an", a.out,
    ], check=True)
    print(f"[intro] {a.out}: {a.duration}s {ow}x{oh} — white type, "
          f"{fade:.1f}s eased fade in/out")


if __name__ == "__main__":
    main()
