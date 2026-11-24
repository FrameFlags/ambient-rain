#!/usr/bin/env python3
"""Open grassy field mix: wind through grass + natural gusts + soft distant thunder.

Reuses the DSP helpers in make_wind_mix.py; only the layer recipe is new.
No howling/building layer, no room tone, no rain.
"""
import argparse
import subprocess

import numpy as np

from make_wind_mix import SR, hp_fft, load, lp_fft, place, rms_db, set_rms, tile

PATHS = {
    "bed": "sources/wind/field_grass_wind.mp3",
    "detail": "sources/wind/grass_rustle.mp3",
    "gusts": "sources/wind/grass_gusts.mp3",
    "coast": "sources/wind/coastal_wind_fisterra.ogg",
    "thunder": "sources/wind/dry_distant_thunder.mp3",
}

LEVELS = {
    # Final direction: grass only, gentle. No coast, no separate gust layer,
    # no thunder — the owner found extra layers unnatural and busy.
    "grass_gentle": dict(bed=-26.0, detail=-36.0),
    "field": dict(bed=-25.0, detail=-30.0, gusts=-35.0, coast=-42.0, thunder=-37.0),
    "field_quiet": dict(bed=-28.0, detail=-34.0, gusts=-39.0, coast=-44.0, thunder=-40.0),
}


def thunder_events(total, secs, target_db):
    storm = load(PATHS["thunder"])
    mono = storm.mean(axis=1)
    win = int(0.5 * SR)
    n = len(mono) // win
    if n < 4:
        return np.zeros_like(mono)[:total]
    env = np.abs(np.fft.rfft((mono[:n * win].reshape(n, win) *
                              np.hanning(win)), axis=1))
    fr = np.fft.rfftfreq(win, 1 / SR)
    env = env[:, fr < 150].sum(axis=1)
    thr = np.percentile(env, 92)
    peaks = [i for i in range(1, n - 1)
             if env[i] > thr and env[i] >= env[i - 1] and env[i] >= env[i + 1]]
    picked = []
    for i in peaks:
        if not picked or i - picked[-1] >= 24:
            picked.append(i)
    picked = sorted(picked, key=lambda i: -env[i])[:8]
    picked.sort()

    # Short review samples get two rumbles; the 10-minute master uses sparse ones.
    schedule = [20, 40] if secs <= 120 else [70, 180, 290, 405, 515]
    track = np.zeros((total, 2), dtype=np.float32)
    for idx, at in enumerate(schedule):
        if idx >= len(picked) or at >= secs - 14:
            continue
        start = max(0, int(picked[idx] * 0.5 * SR) - 3 * SR)
        clip = storm[start:start + 13 * SR].copy()
        if len(clip) < 9 * SR:
            continue
        clip = lp_fft(clip, 260)
        fi, fo = int(5 * SR), int(6 * SR)
        up = np.linspace(0, 1, fi, dtype=np.float32)[:, None]
        down = np.linspace(1, 0, fo, dtype=np.float32)[:, None]
        clip[:fi] *= up
        clip[-fo:] *= down
        clip = np.tanh(clip / (np.max(np.abs(clip)) + 1e-12) * 2.0) / np.tanh(2.0)
        place(track, set_rms(clip, target_db), at)
    return track


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=10)
    ap.add_argument("--out", default="sources/wind/_field_raw.wav")
    ap.add_argument("--variant", choices=sorted(LEVELS), default="field")
    a = ap.parse_args()

    total = int(a.minutes * 60 * SR)
    secs = a.minutes * 60
    lv = LEVELS[a.variant]

    if a.variant == "grass_gentle":
        # One continuous tall-grass recording plus a whisper of close rustle.
        bed = set_rms(tile(load(PATHS["bed"]), total), lv["bed"])
        detail = set_rms(tile(load(PATHS["detail"]), total), lv["detail"])
        gusts = np.zeros_like(bed)
        coast = np.zeros_like(bed)
        thunder = np.zeros_like(bed)
        bed = hp_fft(bed, 50)
    else:
        bed = set_rms(tile(load(PATHS["bed"]), total), lv["bed"])
        detail = set_rms(tile(load(PATHS["detail"]), total), lv["detail"])
        gusts = set_rms(tile(load(PATHS["gusts"]), total), lv["gusts"])
        coast = set_rms(tile(load(PATHS["coast"]), total), lv["coast"])
        thunder = thunder_events(total, secs, lv["thunder"])
        bed = hp_fft(bed, 50)
        coast = hp_fft(coast, 45)

    mix = bed + detail + gusts + coast + thunder
    # Tail-to-head crossfade so the 10-minute master loops without a click.
    tail = int(1.5 * SR)
    w = np.linspace(0, 1, tail, dtype=np.float32)[:, None]
    mix[-tail:] = mix[-tail:] * np.sqrt(1 - w) + mix[:tail] * np.sqrt(w)
    peak = float(np.max(np.abs(mix)))
    if peak > 0.90:
        mix *= 0.90 / peak
        peak = 0.90

    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR),
                    "-ac", "2", "-i", "-", a.out], input=pcm.tobytes(), check=True)
    print(f"{a.out}: variant={a.variant} {secs:.0f}s bed={rms_db(bed):.1f} "
          f"detail={rms_db(detail):.1f} gusts={rms_db(gusts):.1f} "
          f"thunder={rms_db(thunder):.1f} peak={20*np.log10(peak):.1f}dB")


if __name__ == "__main__":
    main()
