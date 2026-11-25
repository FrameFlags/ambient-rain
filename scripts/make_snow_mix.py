#!/usr/bin/env python3
"""Snowfall-only ambience: one or two CC0 snow recordings, gently looped."""
import argparse
import subprocess

import numpy as np

from make_wind_mix import SR, hp_fft, load, lp_fft, rms_db, set_rms, tile

PATHS = {
    "crackle": "sources/snow/snow_crackle_city.mp3",
    "soft": "sources/snow/snow_scotland.mp3",
}

LEVELS = {
    # A: one continuous granular snow recording, no filtering.
    "single": dict(crackle=-27.0),
    # B: granular foreground + softer continuous snow beneath, top end tamed.
    "duo": dict(crackle=-27.0, soft=-33.0),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=1)
    ap.add_argument("--out", default="sources/snow/_snow_raw.wav")
    ap.add_argument("--variant", choices=sorted(LEVELS), default="single")
    a = ap.parse_args()

    total = int(a.minutes * 60 * SR)
    lv = LEVELS[a.variant]
    crackle = set_rms(tile(load(PATHS["crackle"]), total), lv["crackle"])
    crackle = hp_fft(crackle, 60)

    if a.variant == "duo":
        soft = set_rms(tile(load(PATHS["soft"]), total), lv["soft"])
        soft = hp_fft(soft, 60)
        soft = lp_fft(soft, 13000)
        mix = crackle + soft
    else:
        soft = np.zeros_like(crackle)
        mix = crackle

    # Long tail-to-head blend so the loop point has no change of texture.
    tail = int(1.5 * SR)
    w = np.linspace(0, 1, tail, dtype=np.float32)[:, None]
    mix[-tail:] = mix[-tail:] * np.sqrt(1 - w) + mix[:tail] * np.sqrt(w)

    peak = float(np.max(np.abs(mix)))
    if peak > 0.89:
        mix *= 0.89 / peak
        peak = 0.89

    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR),
                    "-ac", "2", "-i", "-", a.out], input=pcm.tobytes(), check=True)
    print(f"{a.out}: variant={a.variant} crackle={rms_db(crackle):.1f}dB "
          f"soft={rms_db(soft):.1f}dB peak={20*np.log10(peak):.1f}dB")


if __name__ == "__main__":
    main()
