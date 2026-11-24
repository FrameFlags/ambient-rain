#!/usr/bin/env python3
"""Build the layered wind bed for the coastal-cottage video.

Three variants share one recipe so the difference is level and character, not
a different DSP graph:

  sheltered - steady coastal wind, muffled howling, rare quiet creaks (default)
  quiet     - maximum consistency, almost no foreground events
  dramatic  - stronger howling and gusts, still no rain/thunder/music

Output is a 48 kHz stereo PCM WAV; loudnorm and AAC happen later in the cloud.
"""
import argparse
import subprocess

import numpy as np

SR = 48000

PATHS = {
    "exterior": "sources/wind/coastal_wind_fisterra.ogg",
    "gusts": "sources/wind/coastal_wind_gusts.mp3",
    "building": "sources/wind/howling_in_building.ogg",
    "interior": "sources/wind/indoor_windy_home.mp3",
    "room": "sources/wind/house_room_tone.mp3",
    "creak_short": "sources/wind/creak_room6.mp3",
    "creak_long": "sources/wind/creak_shutter.mp3",
}

LEVELS = {
    "sheltered": dict(exterior=-25.0, gusts=-33.0, building=-30.0,
                      interior=-32.0, room=-42.0, creak=-43.0),
    "quiet": dict(exterior=-29.0, gusts=-38.0, building=-35.0,
                  interior=-30.0, room=-42.0, creak=-48.0),
    "dramatic": dict(exterior=-22.0, gusts=-27.0, building=-26.0,
                     interior=-34.0, room=-42.0, creak=-38.0),
}


def load(path, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)]
    if dur is not None:
        cmd += ["-t", str(dur)]
    cmd += ["-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def tile(x, total, xfade=1.0):
    xf = int(xfade * SR)
    out = x.copy()
    while len(out) < total:
        tail, head = out[-xf:], x[:xf]
        w = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
        out = np.vstack([out[:-xf], tail * np.sqrt(1 - w) + head * np.sqrt(w), x[xf:]])
    return out[:total]


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def set_rms(x, target):
    return x * (10 ** ((target - rms_db(x)) / 20))


def place(canvas, clip, at_sec, gain=1.0):
    i = int(at_sec * SR)
    n = min(len(clip), len(canvas) - i)
    if n > 0:
        canvas[i:i + n] += clip[:n] * gain
    return canvas


def lp_fft(x, fc, order=2):
    n = len(x)
    X = np.fft.rfft(x, axis=0)
    f = np.fft.rfftfreq(n, 1 / SR)[:, None]
    return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** (2 * order)), n, axis=0)


def hp_fft(x, fc, order=2):
    n = len(x)
    X = np.fft.rfft(x, axis=0)
    f = np.fft.rfftfreq(n, 1 / SR)[:, None]
    return np.fft.irfft(X / np.sqrt(1 + (fc / np.maximum(f, 1e-6)) ** (2 * order)), n, axis=0)


def make_ir(dur=0.9, decay=0.22):
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(11)
    ir = rng.standard_normal((n, 2)) * np.exp(-t / decay)[:, None]
    for d, g in ((0.011, 0.6), (0.019, 0.4), (0.031, 0.3)):
        ir[int(d * SR)] += g
    ir = lp_fft(ir, 3200)
    return ir / (np.sqrt(np.sum(ir ** 2)) + 1e-12)


def convolve_ir(x, ir):
    n = len(x) + len(ir) - 1
    N = 1 << int(np.ceil(np.log2(n)))
    X = np.fft.rfft(x, N, axis=0)
    H = np.fft.rfft(ir, N, axis=0)
    return np.fft.irfft(X * H, N, axis=0)[: len(x)]


def behind_wall(x):
    """Direct path muffled and mostly diffuse: wind heard through a building."""
    return lp_fft(x, 2200) * 0.65 + convolve_ir(lp_fft(x, 4000), make_ir()) * 0.5


def soft_event(clip, fade=0.35):
    n = int(fade * SR)
    if len(clip) <= 2 * n:
        return clip
    w = np.linspace(0, 1, n, dtype=np.float32)[:, None]
    clip[:n] *= w
    clip[-n:] *= w[::-1]
    return clip


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=10)
    ap.add_argument("--out", default="sources/wind/_mix_raw.wav")
    ap.add_argument("--variant", choices=sorted(LEVELS), default="sheltered")
    a = ap.parse_args()

    total = int(a.minutes * 60 * SR)
    secs = a.minutes * 60
    lv = LEVELS[a.variant]

    exterior = set_rms(tile(load(PATHS["exterior"]), total), lv["exterior"])
    gusts = set_rms(tile(load(PATHS["gusts"]), total), lv["gusts"])
    interior = set_rms(tile(load(PATHS["interior"]), total), lv["interior"])
    building = set_rms(behind_wall(tile(load(PATHS["building"]), total)), lv["building"])
    room = set_rms(tile(load(PATHS["room"]), total), lv["room"])

    # Controlled low end: remove sub-bass rumble that eats headroom on phones.
    exterior = hp_fft(exterior, 45)
    building = hp_fft(building, 55)

    events = np.zeros_like(exterior)
    short = soft_event(load(PATHS["creak_short"]))
    long_creak = soft_event(load(PATHS["creak_long"], 2.0, 5.0))
    # Normalise each EVENT, not the sparse canvas: normalising the canvas would
    # raise the few creaks far above the intended level because the rest is
    # silence. Only 4 events so a 10-minute recurrence is hard to notice.
    short = set_rms(short, lv["creak"])
    long_creak = set_rms(long_creak, lv["creak"])
    schedule = [97, 251, 418, 563]
    for i, at in enumerate(schedule):
        if at >= secs - 6:
            continue
        place(events, short if i % 2 == 0 else long_creak, at, 1.0)

    mix = exterior + gusts + building + interior + room + events
    # Tail-to-head equal-power crossfade: without this, the 10-minute master
    # has a discontinuity at the loop point that repeats every 10 minutes.
    tail_n = int(0.7 * SR)
    w = np.linspace(0, 1, tail_n, dtype=np.float32)[:, None]
    mix[-tail_n:] = mix[-tail_n:] * np.sqrt(1 - w) + mix[:tail_n] * np.sqrt(w)
    peak = float(np.max(np.abs(mix)))
    if peak > 0.90:
        mix *= 0.90 / peak
        peak = 0.90

    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR),
                    "-ac", "2", "-i", "-", a.out], input=pcm.tobytes(), check=True)
    print(f"{a.out}: variant={a.variant} {secs:.0f}s "
          f"ext={rms_db(exterior):.1f} bldg={rms_db(building):.1f} "
          f"int={rms_db(interior):.1f} events={len([t for t in schedule if t < secs-6])} "
          f"peak={20*np.log10(peak):.1f}dB")


if __name__ == "__main__":
    main()
