#!/usr/bin/env python3
"""Deterministic brown-noise WAV generator for CI ambience builds."""
import argparse
import wave

import numpy as np


def brown_noise(duration: float, rate: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    n = int(duration * rate)
    white = rng.normal(0.0, 1.0, n)
    brown = np.cumsum(white)
    brown -= np.mean(brown)
    brown /= np.max(np.abs(brown)) + 1e-12
    # Equal-power tail-to-head crossfade makes the 60s bed loop cleanly.
    fade = min(rate * 2, n // 4)
    head = brown[:fade].copy()
    tail = brown[-fade:].copy()
    window = np.linspace(0.0, 1.0, fade)
    brown[:fade] = tail * np.sqrt(1 - window) + head * np.sqrt(window)
    return brown.astype(np.float32)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--seconds", type=float, default=60.0)
    p.add_argument("--rate", type=int, default=48000)
    p.add_argument("--seed", type=int, default=4242)
    p.add_argument("--out", required=True)
    args = p.parse_args()

    audio = brown_noise(args.seconds, args.rate, args.seed)
    pcm = np.clip(audio * 0.5, -1.0, 1.0)
    with wave.open(args.out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(args.rate)
        w.writeframes((pcm * 32767).astype("<i2").tobytes())
    print(f"[brown] wrote {args.out} seconds={args.seconds} seed={args.seed}")


if __name__ == "__main__":
    main()
