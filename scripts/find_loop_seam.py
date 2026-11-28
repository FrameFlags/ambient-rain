#!/usr/bin/env python3
"""Find the best start/end frame pair for a seamless loop of a video clip.

Compares small, normalised, blurred frames; reports the pair with the lowest
difference subject to a minimum loop length. The cut is made at these frames.
"""
import argparse
import subprocess
import numpy as np

W, H = 160, 90


def frames(path, band=0.55):
    # Score only the moving cloud band; sky and menu bar are static and would
    # otherwise dominate the match.
    vf = f"crop=iw:ih*{1-band:.6f}:0:ih*{band:.6f},scale={W}:{H},format=gray"
    cmd = [
        "ffmpeg", "-v", "error", "-i", path,
        "-vf", vf, "-f", "rawvideo", "-pix_fmt", "gray", "-",
    ]
    raw = subprocess.check_output(cmd)
    n = len(raw) // (W * H)
    return np.frombuffer(raw[: n * W * H], dtype=np.uint8).reshape(n, H, W).astype(np.float32)


def norm(f):
    f = f - f.mean(axis=(1, 2), keepdims=True)
    f = f / (f.std(axis=(1, 2), keepdims=True) + 1e-6)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--fps", type=float, default=None)
    ap.add_argument("--min-gap", type=int, default=90, help="min frames between seam pair")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--band", type=float, default=0.55, help="start of moving band, fraction of height")
    a = ap.parse_args()

    f = norm(frames(a.video, a.band))
    n = len(f)
    if a.fps is None:
        rate = subprocess.check_output([
            "ffprobe", "-v", "error", "-select_streams", "v:0",
            "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", a.video,
        ]).decode().strip()
        num, den = rate.split("/")
        a.fps = float(num) / float(den)
    best = []
    for i in range(0, n - a.min_gap):
        j = np.arange(i + a.min_gap, n)
        # Mean absolute difference of normalised frames.
        d = np.abs(f[i] - f[j]).mean(axis=(1, 2))
        best.extend((float(d[k]), i, int(j[k])) for k in range(len(j)))
    best.sort(key=lambda x: x[0])
    print(f"[seam] frames={n} duration={n / a.fps:.3f}s")
    for d, i, j in best[: a.top]:
        print(f"  start={i / a.fps:7.3f}s end={j / a.fps:7.3f}s "
              f"loop={(j - i) / a.fps:6.3f}s score={d:.4f}")


if __name__ == "__main__":
    main()
