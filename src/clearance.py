import bpy, numpy as np
from collections import defaultdict

tot = defaultdict(list)
for o in bpy.context.scene.objects:
    if not o.get("ring_count"):
        continue
    xyz = np.array([v.co[:] for v in o.data.vertices])
    x, y, z = xyz.T
    for c, t in [
        ("bottom", y < -187.9),
        (
            "shelf",
            (y > 162.86)
            & (y < 164.74)
            & (
                ((x < 67.5) & (x > -133) & (z < 139.5) & (z > -31.5))
                | ((x > 220) & (x < 338) & (z < 132.5) & (z > -28.5))
                | ((z > 123.65) & (z < 139.35) & (x > 68) & (x < 220))
            ),
        ),
        ("roof", y > 281.9),
        ("rear", z < -28.9),
        ("front", x > 339),
        ("PSU", (x < 28.8) & (x > -131) & (y > 179.1) & (y < 264.9) & (z > -24) & (z < 125.98)),
        ("card", (x < 113) & (x > -128) & (y < -27.9) & (y > -55.2) & (z > 15) & (z < 119)),
        ("glass", z > 180.1),
        (
            "tower",
            (x > -43)
            & (x < 67)
            & (y > 8.2)
            & (y < 128.5)
            & (z > 42)
            & (z < 158)
            & (o.parent.name != "Harness Tower"),
        ),
        (
            "top blades",
            (((x - 83) ** 2 + (y - 222) ** 2 < 56**2) | ((x - 205) ** 2 + (y - 222) ** 2 < 56**2))
            & (z > 143)
            & (z < 165),
        ),
    ]:
        if t.any():
            tot[c].append((o.name.split(".")[0], len(x[t]), xyz[t].mean(0).round(1).tolist()))
for c, items in tot.items():
    print(c, len(items), items[:4])
print("Tested cable vertices in final pose")
assert not tot, dict(tot)
