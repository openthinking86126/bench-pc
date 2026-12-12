"""Extract editable component trees and render isolated parts in native Cycles."""

import bpy as b, sys, os, json, math
from mathutils import Matrix, Vector

parts = [
    ("Ultra-9-285K", ["Processor"], (0.21, -0.26, 1), (0, 0, 1)),
    ("FURY-Beast", ["DIMM0", "DIMM1"], (1, 0.28, 0.37), (0, 0, 1)),
    ("990-PRO", ["Drive"], (-0.21, 0.47, 1), (0, 0, 1)),
    ("NH-U12A", ["Cooler"], (1, -0.68, 0.48), (0, 0, 1)),
    ("Z890-HERO", ["Motherboard"], (0, -0.034, 1), (0, 0, 1)),
    ("RM1000x", ["Supply"], (1, 0.66, 0.46), (0, 1, 0)),
    (
        "Headers",
        [
            "F_PANEL",
            "F_AUDIO",
            "U5G_E34",
            "U20G_C9",
            "CPU_12V_1",
            "ATX_PWR",
            "CPU_FAN",
            "PCIE_8PIN_PWR",
            "GPU_16",
        ],
        (0.29, -0.69, 1),
        (0, 0, 1),
    ),
    ("RTX-4070-FE", ["Graphics"], (0.31, 1, 0.63), (0, 0, -1)),
    ("NF-A12x25", ["Roof 0", "Roof 1"], (0.3, -0.21, 1), (0, 0, 1)),
    ("303C", ["Chassis"], (0.62, 0.24, 1), (0, 1, 0)),
]
path = os.path.abspath("src/Desktop.blend")
for number in sys.argv[sys.argv.index("--") + 1 :]:
    j = int(number)
    name, roots, vec, up = parts[j - 1]
    file = f"{j:02}-{name}"
    b.ops.wm.open_mainfile(filepath=path)
    b.context.preferences.filepaths.save_version = 0
    s = b.context.scene
    objs = b.data.objects
    cam = s.camera
    keep = set()

    def include(o):
        if j != 7 and o.get("socket"):
            return
        if j == 5 and (
            o.name in ["DIMM0", "DIMM1", "Processor", "Drive", "Cooler", "Socket cap"]
            or o.name.startswith("Anchor")
        ):
            return
        if o.name == "12V RGB unplugged":
            return
        keep.add(o)
        for c in o.children:
            include(c)

    for n in roots:
        o = objs[n]
        include(o)
        m = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = m
    if j == 2:
        objs["DIMM0"].location.z += 23
        objs["DIMM0"].location.x -= 18
        objs["DIMM0"].location.y -= 7
    if j == 7:
        locations = [
            (-40, 20),
            (-40, -9),
            (-8, -9),
            (-19, 20),
            (5, 20),
            (0, -39),
            (42, 20),
            (33, -9),
            (0, 48),
        ]
        for n, (x1, y1) in zip(roots, locations):
            objs[n].location = (x1, y1, 0)
            objs[n].rotation_euler = (0, 0, 0)
            for c in objs[n].children:
                if c.get("socket"):
                    c.location.z += 12
    b.data.batch_remove(ids=[o for o in s.objects if o not in keep and o != cam])
    for c in list(b.data.collections):
        if not c.objects:
            b.data.collections.remove(c)
    b.context.view_layer.update()

    def bounds():
        return [o.matrix_world @ Vector(x) for o in keep if o.type != "EMPTY" for x in o.bound_box]

    pts = bounds()
    mid = Vector([(min(v) + max(v)) * 0.5 for v in zip(*pts)])
    for n in roots:
        objs[n].location -= mid
    b.context.view_layer.update()
    pts = bounds()
    z = Vector(vec).normalized()
    x = Vector(up).cross(z).normalized()
    y = z.cross(x)
    rot = Matrix([x, y, z]).transposed()
    proj = [rot.transposed() @ p for p in pts]
    center = rot @ Vector([0.5 * (min(v) + max(v)) for v in zip(*proj)])
    w, h, d = [max(v) - min(v) for v in zip(*proj)]
    ratio = 0.8 if j == 5 else 1.5
    span = max(w, h * ratio) * 1.11 / min(1, ratio)
    s.render.resolution_x = 2560 if j == 5 else 2400
    s.render.resolution_y = 3200 if j == 5 else 1600
    s.render.resolution_percentage = 100
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = span
    cam.location = center + z * span * 2.3
    cam.rotation_euler = rot.to_euler()
    s.world.color = (0.29, 0.33, 0.42)
    for label, loc, power, sz, sz2, col in [
        ("Key", (-0.56, 0.56, 0.72), 5.6, 0.86, 0.74, (1, 0.91, 0.82)),
        ("Soft strip", (0.62, 0.52, 0.24), 4.2, 0.65, 0.14, (0.72, 0.87, 1)),
        ("Kicker", (-0.48, -0.32, -0.16), 1.56, 0.42, 0.16, (0.52, 0.72, 1)),
        ("Card", (0.31, -0.57, 0.86), 1.2, 0.94, 0.76, (1, 0.89, 0.76)),
    ]:
        data = b.data.lights.new(label, "AREA")
        data.shape = "RECTANGLE"
        data.size = sz * span
        data.size_y = sz2 * span
        data.color = col
        data.energy = span**2 * power
        o = b.data.objects.new(label, data)
        s.collection.objects.link(o)
        o.location = rot @ Vector(loc) * span
        o.rotation_euler = (-o.location).to_track_quat("-Z", "Y").to_euler()
    s.render.film_transparent = True
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_mode = "RGBA"
    s.view_settings.look = "AgX - Medium High Contrast"
    s.view_settings.exposure = 1.48 if j not in [4, 9, 10] else 0.87
    if j in [5, 7, 10]:
        s.view_settings.exposure = 1.98
    s.cycles.samples = 16
    s.cycles.max_bounces = 5
    s.cycles.use_denoising = True
    pref = b.context.preferences.addons["cycles"].preferences
    pref.compute_device_type = "METAL"
    pref.refresh_devices()
    for device in pref.devices:
        device.use = device.type == "METAL"
    s.cycles.device = "GPU" if any(x.use for x in pref.devices) else "CPU"
    s.render.filepath = "//../portraits/" + file + ".png"
    for area in b.context.screen.areas:
        if area.type == "VIEW_3D":
            v = area.spaces.active
            v.overlay.show_overlays = False
            v.region_3d.view_distance = span
            v.region_3d.view_rotation = rot.to_quaternion()
            v.region_3d.view_perspective = "CAMERA"
    print(file, len(keep), s.cycles.device, flush=True)
    assert b.ops.wm.save_as_mainfile(
        filepath=os.path.abspath("models/" + file + ".blend"), compress=True, relative_remap=False
    ) == {"FINISHED"}
    assert b.ops.render.render(write_still=True) == {"FINISHED"}
