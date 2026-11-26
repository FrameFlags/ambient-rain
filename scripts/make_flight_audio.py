#!/usr/bin/env python3
"""Procedural jet-cabin ambience: filtered noise + low harmonics + slow AM.

Numpy-only so it runs in the existing CI image. Sourced parameter ranges are
recorded in docs/FLIGHT-RESEARCH.md. No voice, music or sudden events.
"""
import argparse
import subprocess

import numpy as np

SR = 48000


def shaped_noise(rng, slope, lo, hi, seconds):
    """Band-limited coloured noise via FFT shaping (no scipy dependency)."""
    n = int(seconds * SR)
    white = rng.standard_normal(n).astype(np.float32)
    spec = np.fft.rfft(white)
    freqs = np.fft.rfftfreq(n, 1 / SR)
    shape = np.zeros_like(freqs)
    mid = (freqs >= lo) & (freqs <= hi)
    shape[mid] = 1.0
    # Cosine taper at both band edges to avoid resonant clicks.
    lo_edge = (freqs > lo / 2) & (freqs < lo)
    hi_edge = (freqs > hi) & (freqs < min(hi * 2, SR / 2))
    shape[lo_edge] = 0.5 * (1 - np.cos(np.pi * (freqs[lo_edge] - lo / 2) / (lo / 2)))
    shape[hi_edge] = 0.5 * (1 + np.cos(np.pi * (freqs[hi_edge] - hi) / (min(hi, SR / 2 - hi))))
    if slope:
        safe = np.maximum(freqs, 20.0)
        shape *= 1.0 / np.power(safe / 100.0, slope / 2)
    spec *= shape.astype(np.float32)
    x = np.fft.irfft(spec, n).astype(np.float32)
    return x / max(np.std(x), 1e-9)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=float, default=60)
    ap.add_argument("--seed", type=int, default=20261126)
    ap.add_argument("--out", default="sources/flight/_flight_raw.wav")
    ap.add_argument("--real-layer", default="", help="optional CC0 recording to mix under")
    a = ap.parse_args()

    n = int(a.seconds * SR)
    t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(a.seed)

    rumble = shaped_noise(rng, 2.0, 30, 180, a.seconds)   # brown
    mech = shaped_noise(rng, 1.0, 80, 320, a.seconds) * 0.2   # pink
    airflow = shaped_noise(rng, 1.0, 250, 2500, a.seconds) * 0.12
    hiss = shaped_noise(rng, 1.0, 1500, 6000, a.seconds) * 0.025

    tones = np.zeros(n, dtype=np.float32)
    for f0 in (43.0, 57.0, 86.0):
        for h in range(1, 4):
            tones += (0.05 / h) * np.sin(2 * np.pi * f0 * h * t + rng.uniform(0, 6.28))

    mix_l = rumble + mech + tones + airflow + hiss
    mix_r = np.roll(mix_l, 12) * 0.995

    am = 1 + 0.012 * np.sin(2 * np.pi * 0.025 * t) + 0.007 * np.sin(2 * np.pi * 0.047 * t + 1.1)
    mix = np.stack([mix_l * am, mix_r * am], axis=1).astype(np.float32)

    if a.real_layer:
        raw = "/tmp/_flight_real_s16le.raw"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", a.real_layer,
                        "-ar", str(SR), "-ac", "2", "-f", "s16le", raw], check=True)
        real = np.fromfile(raw, dtype="<i2").reshape(-1, 2).astype(np.float32) / 32768.0
        if len(real) < n:
            reps = int(np.ceil(n / len(real)))
            real = np.tile(real, (reps, 1))[:n]
        mix += (real / max(np.std(real), 1e-9) * 0.35)[:n]

    tail = int(min(3.0, a.seconds / 4) * SR)
    if tail > 1:
        w = np.linspace(0, 1, tail, dtype=np.float32)[:, None]
        mix[-tail:] = mix[-tail:] * np.sqrt(1 - w) + mix[:tail] * np.sqrt(w)

    peak = float(np.max(np.abs(mix)))
    if peak > 0.89:
        mix *= 0.89 / peak
        peak = 0.89

    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR),
                    "-ac", "2", "-i", "-", a.out], input=pcm.tobytes(), check=True)
    print(f"{a.out}: {a.seconds}s seed={a.seed} peak={20*np.log10(peak):.1f}dB "
          f"real_layer={'yes' if a.real_layer else 'no'}")


if __name__ == "__main__":
    main()
