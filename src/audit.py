"""Validate the saved native scenes and independent reference points."""

import bpy as b, os, json, glob, sys
import numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

sys.path.insert(0, os.path.dirname(__file__))
from series import shots
from pathlib import Path

Path("logs").mkdir(exist_ok=True)
check_bake = "--baked" in sys.argv
reports = {}
for path in sorted(glob.glob("models/*.blend")) + ["src/Desktop.blend", "src/Bench-PC.blend"]:
    b.ops.wm.open_mainfile(filepath=os.path.abspath(path))
    s = b.context.scene
    if path.endswith("/Bench-PC.blend"):
        assert s.frame_end == 4800 and len(s.timeline_markers) == 10
        s.frame_set(4800)
    b.context.view_layer.update()
    O = s.objects
    parts = [
        o
        for o in O
        if o.type in ["MESH", "CURVE", "FONT"]
        and o.name != "Floor"
        and o.matrix_world.translation.z < 900
    ]
    assert len(parts) > 5 and s.camera
    assert not b.data.libraries
    assert not [o.name for o in parts if not o.data.materials]
    positions = [o.matrix_world @ Vector(p) for o in parts for p in o.bound_box]
    labels = [o.data.body for o in parts if o.type == "FONT"]
    report = dict(
        geometry=len(parts), mm=[round(max(v) - min(v), 3) for v in zip(*positions)], labels=labels
    )
    assert not any(
        "B650I" in s or "AMD" in s or "AM5" in s or "NR200" in s or "VENGEANCE" in s for s in labels
    )
    if path.startswith("models/"):
        assert (s.render.resolution_x, s.render.resolution_y) == (
            (2560, 3200) if "Z890" in path else (2400, 1600)
        )
    if path == "src/Desktop.blend":
        for name, num in [
            ("LGA1851 contact field", 1851),
            ("Package lands", 1851),
            ("DDR5 edge", 144),
            ("PCIe x16 fingers", 82),
        ]:
            assert len(O[name].data.vertices) == num * 8, (name, len(O[name].data.vertices))
        for n, c in [
            ("Tower motor 0", 9),
            ("Tower motor 1", 9),
            ("Exhaust 0", 9),
            ("Exhaust 1", 9),
            ("FE 0", 7),
            ("FE 1", 7),
        ]:
            assert sum(ch.name.startswith("Airfoil") for ch in O[n].children) == c
        assert np.allclose(O["Z890 • ATX"].dimensions, [244, 305, 1.6], atol=0.05)
        for n, key, c in [
            ("F_PANEL", [[4, 1]], 9),
            ("F_AUDIO", [[3, 1]], 9),
            ("U5G_E34", [[9, 1]], 19),
        ]:
            assert json.loads(O[n]["omit"]) == key and O[n]["pins"] == c
            assert len([o for o in O[n].children if o.name.startswith(n + " contact")]) == c
        for n, off in [
            ("P LED", (-3.81, 1.27)),
            ("PWR SW", (1.27, 1.27)),
            ("HDD LED", (-3.81, -1.27)),
            ("RESET", (1.27, -1.27)),
        ]:
            assert np.allclose(O[n].location.xy, off)
        assert O["P LED"]["positive_pin"] == 2 and O["HDD LED"]["positive_pin"] == 1
        for n in [
            "ATX 24",
            "CPU 1",
            "CPU 2",
            "PCIe AUX",
            "GPU 16",
            "MB 18",
            "MB 10",
            "EPS A",
            "EPS B",
            "PCIe 16",
            "AUX 8",
        ]:
            assert O[n].parent["keys"] == O[n]["keys"]
        assert O["CPU 1"]["keys"] != O["PCIe AUX"]["keys"]
        for n in ["HD AUDIO", "USB 3.0"]:
            assert O[n]["omit"] == O[n].parent["omit"]
        for n, skill in [("DIMM0", "DIMM_A2"), ("DIMM1", "DIMM_B2")]:
            assert np.allclose(O[n].location.xy, O[skill].location.xy)
        assert O["12V RGB unplugged"].parent == O["Chassis"]
        assert len([o for o in O if o.get("socket")]) == 22
        assert len([o for o in O if o.name.startswith("M.2 key M")]) == 6
        assert len([o for o in O if o.name.startswith("Anchor")]) == 9
    if path == "src/Bench-PC.blend":
        assert len([o for o in O if o.get("socket")]) == 22
        assert sum(bool(o.animation_data) for o in O) > 50
    if path == "src/Bench-PC.blend" and check_bake:
        points = np.fromfile("frames/leaders", "f").reshape(-1, 2)
        gs = json.load(open("logs/batches.json"))
        T = np.fromfile("frames/transforms", "f").reshape(4800, len(gs) + 1, 4, 4)
        worst = 0
        for i, shot in enumerate(shots):
            f = i * 96 + 51
            s.frame_set(f + 1)
            o = O[shot["target"]]
            pos = world_to_camera_view(s, s.camera, o.matrix_world @ Vector(shot["xyz"]))
            xy = np.array([1920 * pos.x, 1080 * (1 - pos.y)])
            worst = max(worst, np.linalg.norm(xy - points[f]))
            assert np.linalg.norm(xy - points[f]) < 0.15, (i, xy, points[f])
            for j, g in enumerate(gs[1:], 1):
                actual = np.array(O[g].matrix_world).T
                assert np.max(abs(actual - T[f, j])) < 0.02, (i, g, actual, T[f, j])
        report["max_leader_error_px"] = worst
    reports[path] = report
    print(path, len(parts), report["mm"], flush=True)
assert len(reports) == 12
json.dump(reports, open("logs/models.json", "w"), indent=1)
