#!/usr/bin/env python3
"""Generate a deterministic 60s transparent pomodoro overlay for CI."""
import argparse
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 854, 480
FONT_CANDIDATES = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
)


def font(size: int):
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--seconds", type=int, default=60)
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--out", required=True)
    args = p.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    big = font(62)
    small = font(24)
    for frame in range(args.seconds * args.fps):
        t = frame / args.fps
        remaining = 25 * 60 - int(t)
        label = f"{remaining // 60:02d}:{remaining % 60:02d}"
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((W // 2 - 150, H // 2 - 95, W // 2 + 150, H // 2 + 95),
                            radius=18, fill=(8, 10, 16, 205))
        d.text((W // 2, H // 2 - 48), "FOCUS  25 / 05", font=small,
               fill=(150, 190, 255, 230), anchor="mm")
        d.text((W // 2, H // 2 + 18), label, font=big,
               fill=(245, 248, 255, 255), anchor="mm")
        img.save(out / f"f{frame:05d}.png")
    print(f"[timer] wrote {args.seconds * args.fps} frames to {out}")


if __name__ == "__main__":
    main()
