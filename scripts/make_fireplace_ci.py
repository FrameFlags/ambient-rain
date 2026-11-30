#!/usr/bin/env python3
"""Deterministic soft fireplace crackle generator for CI ambience builds."""
import argparse
import wave

import numpy as np


def crackle(duration: float, rate: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    n = int(duration * rate)
    bed = rng.normal(0.0, 0.18, n).astype(np.float32)
    # Sparse short pops create a soft fire without becoming distracting.
    for _ in range(int(duration * 22)):
        at = int(rng.integers(0, n - rate // 10))
        length = int(rate * rng.uniform(0.004, 0.018))
        env = np.exp(-np.linspace(0, 8, length))
        pop = rng.normal(0.0, rng.uniform(0.35, 0.9), length) * env
        bed[at:at + length] += pop.astype(np.float32)
    bed /= np.max(np.abs(bed)) + 1e-12
    fade = min(rate * 2, n // 4)
    head = bed[:fade].copy()
    tail = bed[-fade:].copy()
    window = np.linspace(0.0, 1.0, fade)
    bed[:fade] = tail * np.sqrt(1 - window) + head * np.sqrt(window)
    return bed.astype(np.float32)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--seconds", type=float, default=60.0)
    p.add_argument("--rate", type=int, default=48000)
    p.add_argument("--seed", type=int, default=909)
    p.add_argument("--out", required=True)
    args = p.parse_args()
    audio = crackle(args.seconds, args.rate, args.seed)
    with wave.open(args.out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(args.rate)
        w.writeframes((np.clip(audio * 0.45, -1, 1) * 32767).astype("<i2").tobytes())
    print(f"[fire] wrote {args.out} seed={args.seed}")


if __name__ == "__main__":
    main()
