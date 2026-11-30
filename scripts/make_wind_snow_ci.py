#!/usr/bin/env python3
"""Deterministic snow/wind bed generator for CI ambience builds."""
import argparse
import wave

import numpy as np


def wind_bed(duration: float, rate: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    n = int(duration * rate)
    white = rng.normal(0.0, 1.0, n).astype(np.float32)
    # One-pole low-pass gives a soft wind bed rather than hiss.
    b = 0.012
    out = np.empty(n, dtype=np.float32)
    acc = np.float32(0.0)
    for i, x in enumerate(white):
        acc += b * (x - acc)
        out[i] = acc
    slow = 0.55 + 0.45 * np.sin(np.linspace(0, 6 * np.pi, n)).astype(np.float32)
    out *= slow
    out /= np.max(np.abs(out)) + 1e-12
    fade = min(rate * 2, n // 4)
    window = np.linspace(0.0, 1.0, fade)
    head, tail = out[:fade].copy(), out[-fade:].copy()
    out[:fade] = tail * np.sqrt(1 - window) + head * np.sqrt(window)
    return out.astype(np.float32)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--seconds", type=float, default=60.0)
    p.add_argument("--rate", type=int, default=48000)
    p.add_argument("--seed", type=int, default=1313)
    p.add_argument("--out", required=True)
    args = p.parse_args()
    audio = wind_bed(args.seconds, args.rate, args.seed)
    with wave.open(args.out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(args.rate)
        w.writeframes((np.clip(audio * 0.5, -1, 1) * 32767).astype("<i2").tobytes())
    print(f"[wind] wrote {args.out} seed={args.seed}")


if __name__ == "__main__":
    main()
