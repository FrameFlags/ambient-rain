#!/usr/bin/env python3
"""Generate a sharp optical-flow morph between two frames.

Usage: make_morph_bridge.py END.png START.png OUTDIR NFRAMES

The script calibrates itself: it tries forward/backward Farneback flow, both
remap signs and several scale factors, and keeps the warp whose t=1 result is
closest to START. Intermediate frames are warps only (no alpha blend). The
final frame is START exactly, guaranteeing loop continuity.
"""
import os
import sys
import cv2
import numpy as np

W, H = 960, 540


def optical_flow(a_gray: np.ndarray, b_gray: np.ndarray) -> np.ndarray:
    return cv2.calcOpticalFlowFarneback(
        a_gray, b_gray, None,
        pyr_scale=0.5, levels=4, winsize=25,
        iterations=5, poly_n=5, poly_sigma=1.2, flags=0,
    )


def warp(src: np.ndarray, flow: np.ndarray, sign: float, scale: float,
         xx: np.ndarray, yy: np.ndarray, t: float) -> np.ndarray:
    map_x = xx + sign * scale * t * flow[..., 0]
    map_y = yy + sign * scale * t * flow[..., 1]
    return cv2.remap(src, map_x, map_y, cv2.INTER_LINEAR,
                     borderMode=cv2.BORDER_REFLECT_101)


def main() -> None:
    if len(sys.argv) != 5:
        raise SystemExit(__doc__)
    end_path, start_path, outdir, nframes = sys.argv[1:]
    nframes = int(nframes)
    os.makedirs(outdir, exist_ok=True)

    a = cv2.imread(end_path, cv2.IMREAD_COLOR)
    b = cv2.imread(start_path, cv2.IMREAD_COLOR)
    if a is None or b is None:
        raise SystemExit("could not read endpoint images")
    a = cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA)
    b = cv2.resize(b, (W, H), interpolation=cv2.INTER_AREA)
    ga, gb = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)

    fwd = optical_flow(ga, gb)   # end -> start
    bwd = optical_flow(gb, ga)   # start -> end
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

    best = None
    for name, flow in (("fwd", fwd), ("bwd", bwd)):
        for sign in (+1.0, -1.0):
            for scale in (0.75, 1.0, 1.25, 1.5):
                cand = warp(a, flow, sign, scale, xx, yy, 1.0)
                err = float(np.abs(cand.astype(np.float32) - b.astype(np.float32)).mean())
                if best is None or err < best[0]:
                    best = (err, name, flow, sign, scale)
    err, name, flow, sign, scale = best
    print(f"[bridge] calibrated {name} sign={sign:+.0f} scale={scale} endpoint_err={err:.2f}")

    for i in range(nframes):
        if i == 0:
            frame = a
        elif i == nframes - 1:
            frame = b
        else:
            t = i / (nframes - 1)
            frame = warp(a, flow, sign, scale, xx, yy, t)
        cv2.imwrite(os.path.join(outdir, f"bridge_{i:03d}.png"), frame)
    print(f"[bridge] {nframes} calibrated optical-flow frames")


if __name__ == "__main__":
    main()
