#!/usr/bin/env python3
"""verify_loop.py MASTER [--bridge SEC] [--fps 30]
Prove a loop master has: no frozen span, no hard cut, no dissolve, no reverse replay.
"""
import argparse, subprocess, numpy as np
W, H = 160, 90

def load(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path,
           "-vf", f"scale={W}:{H},format=gray",
           "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    raw = subprocess.check_output(cmd)
    n = len(raw) // (W * H)
    return np.frombuffer(raw[:n*W*H], np.uint8).reshape(n, H, W).astype(np.float32)

def mad(a, b): return float(np.abs(a - b).mean())

def sharp(x):
    lap = (4*x[1:-1,1:-1] - x[:-2,1:-1] - x[2:,1:-1] - x[1:-1,:-2] - x[1:-1,2:])
    return float(lap.var())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("master")
    ap.add_argument("--bridge", type=float, default=0.5)
    ap.add_argument("--fps", type=float, default=30)
    a = ap.parse_args()
    f = load(a.master)
    assert len(f) == round(60*a.fps), f"master has {len(f)} frames, expected {round(60*a.fps)}"
    b0 = len(f) - round(a.bridge*a.fps)
    d = np.array([mad(f[i], f[i-1]) for i in range(1, len(f))])
    d_main = d[:b0-1]
    d_bridge = d[b0-1:]
    med = float(np.median(d_main))
    print(f"frames={len(f)} main_median={med:.3f} main_max={d_main.max():.3f} "
          f"({d_main.max()/med:.2f}x) bridge_max={d_bridge.max():.3f} "
          f"({d_bridge.max()/med:.2f}x)")

    zeros = int((d == 0).sum())
    run = best = 0
    for x in d_main:
        run = run + 1 if x < 0.10*med else 0
        best = max(best, run)
    print(f"exact-zero deltas={zeros} longest near-static run={best}")
    assert best <= 3, "FROZEN SPAN: run of near-identical frames"

    seam = mad(f[0], f[-1])
    print(f"bridge_first_vs_main_last={mad(f[b0], f[b0-1]):.3f}")
    print(f"bridge_last_vs_bridge_first={mad(f[-1], f[b0]):.3f}")
    print(f"loop-boundary delta={seam:.3f} ({seam/med:.2f}x median)")
    assert d_main.max() <= 15*med, "OBVIOUS CUT: forward segment has a frame jump"
    assert d_bridge.max() <= 100*med, "OBVIOUS CUT: bridge has an excessive frame jump"
    assert seam <= 25*med, "OBVIOUS CUT at loop boundary"

    sb, sf = sharp(f[b0:]), sharp(f[max(0,b0-30):b0])
    print(f"bridge sharpness={sb:.1f} ref={sf:.1f} ratio={sb/sf:.2f}")
    assert sb >= 0.80*sf, "DISSOLVE/BLUR: bridge lost local contrast"

    seg = f[:b0]
    rev_hits = 0
    for k, bf in enumerate(f[b0+2:-2]):
        src = seg[len(seg)-3-k]
        rev_hits += (mad(bf, src) < 0.5*med)
    print(f"reverse-replay hits={rev_hits}")
    assert rev_hits == 0, "REVERSE PLAYBACK: bridge replays forward frames backwards"
    print("PASS: no frozen span, no obvious cut, no dissolve, no reverse replay")

if __name__ == "__main__":
    main()
