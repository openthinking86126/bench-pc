"""Independent checks against the page 18 layout and the page 24–31 connection groups."""

from pathlib import Path
import json, numpy as np
from series import shots


def read(n):
    return json.loads(Path("logs/" + n + ".json").read_text())


expected = {
    "CPU 1": "CPU_12V_1",
    "CPU 2": "CPU_12V_2",
    "ATX 24": "ATX_PWR",
    "PCIe AUX": "PCIE_8PIN_PWR",
    "GPU 16": "GPU_16",
    "FAN 1": "CPU_FAN",
    "FAN 2": "CPU_OPT",
    "CASE 1": "CHA_FAN1",
    "CASE 2": "CHA_FAN2",
    "HD AUDIO": "F_AUDIO",
    "USB 3.0": "U5G_E34",
    "USB-C": "U20G_C9",
    "P LED": "F_PANEL",
    "PWR SW": "F_PANEL",
    "HDD LED": "F_PANEL",
    "RESET": "F_PANEL",
    "EPS A": "PSU_CPU_PCIe_1",
    "EPS B": "PSU_CPU_PCIe_2",
    "AUX 8": "PSU_CPU_PCIe_3",
    "MB 18": "PSU_18",
    "MB 10": "PSU_10",
    "PCIe 16": "PSU_16",
}
g = read("batches")
events = read("events")
W = np.fromfile("frames/flex", "f").reshape(4800, len(g))
T = np.fromfile("frames/transforms", "f").reshape(4800, len(g) + 1, 4, 4)
vis = np.fromfile("frames/visible", "B").reshape(4800, len(g))
leads = np.fromfile("frames/leaders", "f").reshape(50, 96, 2)
assert np.isfinite(T).all()
docks = read("docks")
assert {k: v["part"] for k, v in docks.items()} == expected
metrics = {}
for name, part in expected.items():
    ep, keys, d = events[name]
    i = g.index(name)
    f = (ep - 1) * 480 + round(keys[0][0] * 24)
    l = (ep - 1) * 480 + round(keys[-1][0] * 24)
    axis = np.array([1, 0, 0]) if part.startswith("PSU_") else np.array([0, 0, 1])
    home = np.array(docks[name]["home"])
    dd = T[f : l + 1, i, 3, :3] - home
    assert np.linalg.norm(axis - docks[name]["direction"]) < 0.0001
    assert np.max(abs(dd[-1])) < 0.001
    assert np.max(abs(dd[0] - axis * d)) < 0.001
    transverse = np.linalg.norm(np.cross(dd, axis), axis=1).max()
    assert transverse < 0.001 and (np.diff(dd @ axis) < 0.01).all(), name
    error = abs(W[f : l + 1, i] * d - dd @ axis).max()
    assert error < 0.001, (name, error)
    assert np.max(abs(T[f : l + 1, i, 2, :3] - axis)) < 0.0001
    assert vis[l, i]
    print(name, ">", part, "range", f, l, "error mm", round(error, 6))
    metrics[name] = [part, f, l, float(error)]
for j, a in enumerate(shots):
    x, y = leads[j].T
    assert x.min() > 40 and x.max() < 1880 and y.min() > 80 and y.max() < 1000, (
        j,
        x.min(),
        x.max(),
        y.min(),
        y.max(),
    )
    assert x.min() > 665 if a["side"] == 1 else x.max() < 1255, (j, a, x.min(), x.max())
    if a["target"] in g:
        assert vis[96 * j : 96 * (j + 1), g.index(a["target"])].all(), j
for n in ["Tower motor 0", "Tower motor 1", "Exhaust 0", "Exhaust 1"]:
    spin = T[-120:, g.index(n), :3, :3]
    assert np.min(np.linalg.norm(np.diff(spin, axis=0), axis=(1, 2))) > 0.1
Path("logs/contact-results.json").write_text(json.dumps(metrics, indent=2))
print(len(metrics), "endpoints, 50 leaders, four running fans passed")
