#!/usr/bin/env python3
"""Transparent white-text title overlay for the rain footage.

Unlike make_intro.py (a black title card), this writes an RGBA PNG sequence with
a transparent background, so the title can be composited over the moving rain
video. The title fades in at --start, holds, fades out, then vanishes — the rain
is visible from frame one and nothing else is ever drawn.

Usage:
  python3 scripts/make_title_overlay.py --outdir title_frames --fps 60 \
      --start 2 --fade-in 1.5 --hold 2 --fade-out 1.5 \
      --title "Rain in the Forest" --sub "by Ambient Rain"
"""
import argparse
import os

from PIL import Image, ImageDraw

from make_intro import SANS, SERIF, font, smoothstep, tracked, tracked_w

W, H = 3840, 2160
S = W / 1920.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", default="title_frames")
    ap.add_argument("--title", default="Rain in the Forest")
    ap.add_argument("--sub", default="by Ambient Rain")
    ap.add_argument("--fps", type=int, default=60)
    ap.add_argument("--start", type=float, default=2.0)
    ap.add_argument("--fade-in", type=float, default=1.5)
    ap.add_argument("--hold", type=float, default=2.0)
    ap.add_argument("--fade-out", type=float, default=1.5)
    ap.add_argument("--height", type=int, default=1080)
    a = ap.parse_args()

    title_f = font(SERIF, 76 * S)
    sub_f = font(SANS, 26 * S)
    t_track, s_track = 2 * S, 7 * S

    # One 4K transparent title plate, supersampled for clean edges.
    plate = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    m = ImageDraw.Draw(plate)
    tw = tracked_w(m, a.title, title_f, t_track)
    sw = tracked_w(m, a.sub, sub_f, s_track) if a.sub else 0
    tx, ty = (W - tw) / 2, 452 * S
    sx, sy = (W - sw) / 2, 566 * S
    d = ImageDraw.Draw(plate)
    if a.sub:
        tracked(d, (sx, sy), a.sub, sub_f, s_track, (255, 255, 255, 215))
    tracked(d, (tx, ty), a.title, title_f, t_track, (255, 255, 255, 255))

    if a.height == 1080:
        ow, oh = 1920, 1080
    elif a.height == 2160:
        ow, oh = 3840, 2160
    else:
        ow, oh = 1280, 720
    plate = plate.resize((ow, oh), Image.LANCZOS)

    total = a.start + a.fade_in + a.hold + a.fade_out
    visible_end = a.start + a.fade_in + a.hold + a.fade_out
    frames = int(total * a.fps)
    os.makedirs(a.outdir, exist_ok=True)

    blank = Image.new("RGBA", (ow, oh), (0, 0, 0, 0))
    for i in range(frames):
        t = i / a.fps
        if t < a.start or t >= visible_end:
            out = blank
        elif t < a.start + a.fade_in:
            out = _with_alpha(plate, smoothstep((t - a.start) / a.fade_in))
        elif t < a.start + a.fade_in + a.hold:
            out = plate
        else:
            out = _with_alpha(plate, smoothstep((visible_end - t) / a.fade_out))
        out.save(f"{a.outdir}/f{i:04d}.png")

    print(f"[title] {frames} transparent frames at {a.fps}fps — "
          f"appears {a.start}s, fades {a.fade_in}s in / {a.fade_out}s out")


def _with_alpha(img, alpha):
    out = img.copy()
    out.putalpha(out.getchannel("A").point(lambda v: int(v * alpha)))
    return out


if __name__ == "__main__":
    main()
