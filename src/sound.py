"""Small tuned impacts, air and a separate three-note score."""

import numpy as np, wave, os
from series import names, hits as events

sr = 48000
rng = np.random.default_rng(285)


def save(name, a):
    with wave.open(name + ".wav", "wb") as f:
        f.setparams((2, 2, sr, 0, "NONE", ""))
        f.writeframes((a.clip(-0.985, 0.985) * 32767).astype("<i2").tobytes())


for j, name in enumerate(names, 1):
    hits = events[j - 1]
    a, fx, music = np.zeros((3, sr * 20, 2))

    def add(stem, start, l, f, amp, dec, pan=0, noise=0, glide=0):
        start = round(sr * start)
        t = np.arange(min(round(sr * l), sr * 20 - start)) / sr
        if noise:
            sig = rng.normal(0, 1, len(t))
            sig = np.convolve(sig, np.ones(noise) / np.sqrt(noise), "same")
        else:
            sig = np.sin(2 * np.pi * (f * t + glide * t * t / 2))
        env = (
            np.minimum(1, t / 0.002) * np.exp(-t * dec) * np.minimum(1, (l - t) / 0.025)
            if dec
            else np.sin(np.pi * t / l) ** 2
        )
        stem[start : start + len(t)] += np.outer(amp * env * sig, [1 - pan, 1 + pan])

    for side in [-1, 1]:
        add(a, 0, 20, 0, 0.006, 0, 0.33 * side, 138)
        add(a, 0, 20, 62 + side * 0.35, 0.014, 0, 0.12 * side)
    root = [164.81, 185, 220, 138.59, 123.47, 220, 146.83, 110, 185, 164.81][j - 1]
    for k, t in enumerate(
        [
            0.04,
            1.04,
            2.54,
            3.04,
            4.54,
            6.04,
            7.04,
            8.04,
            9.54,
            10.54,
            11.24,
            12.04,
            13.54,
            14.04,
            15.54,
            16.04,
            17.04,
            18.04,
            19.04,
        ]
    ):
        if min(abs(h - t) for h in hits) < 0.3:
            continue
        f = root * [1, 2, 3, 1.5, 2.5, 1, 1.5, 2, 3, 2][(k + j) % 10]
        for mult, g in [(1, 0.064), (2, 0.017), (3.005, 0.008)]:
            add(music, t, 1.42, f * mult, g, 3.1 * mult, 0.22 * (-1) ** k)
        add(music, t + 0.16, 0.95, f, 0.017, 4, -0.23 * (-1) ** k)
        if k % 3 == 0:
            add(music, t, 1.4, root * 0.5, 0.074, 2)
    for k, t in enumerate(hits):
        heavy = j in [4, 5, 6, 7, 9] and k == 0
        pan = 0.18 * (-1) ** (k + j)
        add(fx, t - 0.8, 0.81, 0, 0.021, 0, pan, 51)
        add(fx, t - 0.15, 0.19, 0, 0.034, 0, pan, 7)
        add(fx, t, 0.36, 157 if heavy else 352, 0.31, 22, pan, 0, -310)
        add(fx, t, 0.09, 0, 0.17, 78, pan, 3)
        add(fx, t + 0.017, 0.18, 950 + j * 57, 0.087, 46, -pan)
        add(fx, t + 0.033, 0.11, 0, 0.087, 65, -pan, 6)
        if j in [3, 5] and k >= 1:
            for m in range(6):
                add(fx, t - 0.32 + m * 0.049, 0.04, 0, 0.038, 67, 0.15, 5)
    if j == 10:
        for f in [293.66, 440, 587.33, 880]:
            add(fx, 2.05 + f / 1500, 2.4, f, 0.069, 1.8)
        for h in [-1, 1]:
            add(fx, 2.3, 17.7, 0, 0.023, 0, 0.3 * h, 34)
            add(fx, 2.3, 17.7, 80 + h * 0.55, 0.024, 0, 0.3 * h, 0, 6)
    fx *= 0.655
    mix = a + music + fx
    scale = 0.81 / max(abs(mix.flatten()))
    for n, data in [("air", a), ("parts", fx), ("score", music), ("mix", mix)]:
        save(f"frames/{j:02}-{n}", data * scale)
