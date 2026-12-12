"""Preview and adjust camera solving from already baked assembly transforms."""

import json, numpy as np, sys, math
from series import *

groups = json.load(open("logs/batches.json"))
T = np.fromfile("frames/transforms", "f").reshape(4800, -1, 4, 4)
assert T.shape[1] == len(groups) + 1
anchors = np.fromfile("frames/leaders", "f").reshape(-1, 2)


def guided():
    for k, sh in enumerate(shots):
        sl = slice(k * 96, (k + 1) * 96)
        p = T[sl, -1, 3, :3].astype(float)
        m = T[sl, -1, :3, :3].astype(float)
        l = T[sl, -1, 3, 3].astype(float)
        if sh["target"] in groups:
            v = np.array([*sh["xyz"], 1]) @ T[sl, groups.index(sh["target"])]
            dest = v[:, :3]
        else:
            d = {
                "Q-Release": (29, -9.7, 14),
                "Socket": (12, 68.5, 0),
                "F_AUDIO": (-75.85, -147.84, 0),
                "F_PANEL": (113.4, -146.61, 0),
                "CPU_12V_2": (-48.1, 146.87, 0),
                "U5G_E34": (36.78, -146.93, 0),
                "GPU_16": (22, -41.9, 119.77),
            }
            dest = np.tile(np.array(d[sh["target"]]) + np.array(sh["xyz"]), (96, 1))
        q = np.linspace(0, 1, 96)[:, None]
        q = 0.28 * q + 0.72 * q * q * (3 - 2 * q)
        w, az, el = (np.array(sh["a"]) * (1 - q) + np.array(sh["b"]) * q).T
        az, el = np.radians(az), np.radians(el)
        V = np.stack([np.sin(az) * np.cos(el), -np.cos(az) * np.cos(el), np.sin(el)], 1)
        R = np.stack([np.cos(az), np.sin(az), az * 0], 1)
        U = np.cross(V, R)
        p = (
            dest
            + np.array(sh["offset"])
            + V * (w * l * 0.5)[:, None]
            - R * (w * 0.155 * sh["side"])[:, None]
        )
        T[sl, -1, :3, :3] = np.stack([R, U, V], 1)
        T[sl, -1, 3, :3] = p
        L = 960 * l / np.sum((p - dest) * V, axis=1)
        anchors[sl] = np.stack(
            [960 + np.sum((dest - p) * R, 1) * L, 540 - np.sum((dest - p) * U, 1) * L], 1
        )
    T.tofile("frames/transforms")
    anchors.tofile("frames/leaders")


vis = np.ones((4800, len(groups)), "B")
for j, names1 in cutaways.items():
    for name in names1:
        extra = {
            "Chassis": ["Button"],
            "Cooler": ["Tower motor 0", "Tower motor 1"],
            "Supply": [],
        }.get(name, [])
        for a in [h for h in [name] + extra if h in groups]:
            vis[(j - 1) * 96 : j * 96, groups.index(a)] = 0
vis.tofile("frames/visible")
if "preview" in sys.argv:
    guided()
