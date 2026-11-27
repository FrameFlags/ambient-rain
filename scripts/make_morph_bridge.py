#!/usr/bin/env python3
"""Generate a sharp optical-flow morph between two frames.

Usage: make_morph_bridge.py END.png START.png OUTDIR NFRAMES

Farneback flow from END to START is estimated once at half resolution. Each
output frame is END warped by t*flow, with t running 0..1 inclusive, so the
first frame is END and the last frame is START. No alpha blend or crossfade.
"""
import os
import sys
import cv2
import numpy as np

W, H = 960, 540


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

    ga = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)
    gb = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
    flow = cv2.calcOpticalFlowFarneback(
        ga, gb, None,
        pyr_scale=0.5, levels=3, winsize=15,
        iterations=3, poly_n=5, poly_sigma=1.2, flags=0,
    )

    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    for i in range(nframes):
        t = i / (nframes - 1) if nframes > 1 else 1.0
        map_x = xx - t * flow[..., 0]
        map_y = yy - t * flow[..., 1]
        warped = cv2.remap(a, map_x, map_y, cv2.INTER_LINEAR,
                           borderMode=cv2.BORDER_REFLECT_101)
        cv2.imwrite(os.path.join(outdir, f"bridge_{i:03d}.png"), warped)
    print(f"[bridge] {nframes} optical-flow frames {end_path} -> {start_path}")


if __name__ == "__main__":
    main()
