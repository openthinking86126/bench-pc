"""Rig controls, path keys and camera solves. Frame numbers are one-based in Blender."""

import bpy as b, sys, os, json, numpy as np
from mathutils import Matrix, Vector, Euler
from math import sin, cos, radians as rad

sys.path.insert(0, os.path.dirname(__file__))
from series import *

obs = b.data.objects
sc = b.context.scene
b.context.preferences.filepaths.save_version = 0
cam = sc.camera
for j, n in enumerate(names):
    sc.timeline_markers.new(f"{j + 1:02}  {n}", frame=j * 480 + 1)


def F(ep, t):
    return 1 + (ep - 1) * 480 + round(t * 24)


zero = (0, 0, 0)


def z(d):
    return (0, 0, d)


def shift(n, ep, path, appear=None):
    o = obs[n]
    v = o.location.copy()
    if appear is not None:
        off = (
            o.parent.matrix_world.to_3x3().inverted() @ Vector(z(3500))
            if o.parent
            else Vector(z(3500))
        )
        path = [(appear - 1 / 24, off)] + path
    for t, p in path:
        o.location = v + Vector(p)
        o.keyframe_insert(data_path="location", frame=F(ep, t))


def rotate(n, ep, k, keys):
    o = obs[n]
    a = o.rotation_euler[k]
    for t, angle in keys:
        o.rotation_euler[k] = a + rad(angle)
        o.keyframe_insert(data_path="rotation_euler", frame=F(ep, t))


def gate(n, ep, t=0):
    shift("Harness " + n, ep, [(t, zero)], t)


shift("IO armor", 1, [(0, zero)])
shift("Processor", 1, [(0, z(51)), (4, z(33)), (8, z(21)), (10.68, z(3.5)), (11.3, zero)])
rotate("Retainer", 1, 0, [(0, 97), (11.69, 97), (15.34, 0)])
rotate("Load lever", 1, 0, [(0, -97), (15.68, -97), (17.91, 0)])
shift(
    "Socket cap",
    1,
    [
        (0, zero),
        (17.92, zero),
        (18.36, (-6, 2, 19)),
        (19.07, (-85, 24, 61)),
        (19.95, (-110, 40, 3500)),
    ],
)
rotate("Socket cap", 1, 0, [(17.91, 0), (18.95, -26)])
for j, name in enumerate(["A2", "B2"]):
    t = [11.2, 17.3][j]
    for s in [-1, 1]:
        rotate(
            name + " catch " + str(s),
            2,
            0,
            [(0, 0), (3.84, 0), (5.88, -s * 32), (t - 0.21, -s * 32), (t + 0.27, 0)],
        )
    if j == 0:
        shift(
            "DIMM0",
            2,
            [(0, z(75)), (4, z(58)), (7.95, z(52)), (8, z(20)), (10.63, z(6.5)), (11.2, zero)],
            0,
        )
    else:
        shift(
            "DIMM1",
            2,
            [
                (0, z(94)),
                (4, z(78)),
                (7.9, z(75)),
                (8, z(114)),
                (12, z(105)),
                (15.9, z(57)),
                (17.3, zero),
            ],
            0,
        )
rotate("Q-Release", 3, 1, [(0, 0), (0.81, 0), (2.3, 81), (18.17, 81), (18.98, 0)])
shift(
    "M2 armor",
    3,
    [
        (0, zero),
        (2.28, zero),
        (2.87, (3, 0, 0)),
        (3.95, (3, 0, 94)),
        (5, z(2100)),
        (14, z(2100)),
        (15.8, (3, 0, 48)),
        (17.5, (3, 0, 0.04)),
        (18.12, zero),
    ],
)
shift("Q-Slide", 3, [(0, (28, 0, 0)), (4.5, (28, 0, 0)), (6.87, zero)])
shift("Drive", 3, [(8, (17, 0, 7)), (9.55, (7, 0, 2.6)), (10.78, zero)], 8)
rotate("Drive", 3, 1, [(0, -20), (11.72, -20), (14.81, 0)])
shift("Cooler", 4, [(0, z(159)), (4, z(110)), (8, z(56)), (10.67, zero)], 0)
shift("Chassis", 5, [(0, zero)], 0)
for n in ["Motherboard", "Harness Tower"]:
    shift(n, 5, [(-1 / 24, zero), (0, z(218)), (4, z(99)), (6.94, zero)])
shift("Harness Tower", 4, [(12 - 1 / 24, z(3500)), (12, zero)])
for j in range(9):
    n = "Anchor" + str(j)
    t = 8.34 + j * 0.22 if j < 8 else 10.84
    shift(n, 5, [(7, z(99)), (t - 1.05, z(28)), (t - 0.41, z(4.47)), (t, zero)], 7)
    rotate(n, 5, 2, [(t - 0.53, 0), (t, -325)])
shift("Supply", 6, [(0, z(162)), (2.5, z(44)), (3.55, zero)], 0)
shift("Graphics", 8, [(0, z(211)), (3.9, z(132)), (4, z(48)), (8, z(25)), (10.91, zero)], 0)
rotate("Graphics", 8, 0, [(0, 5), (4, 0)])
rotate("Q-Release Slim", 8, 1, [(0, 0), (8.65, 0), (9.42, 32), (10.91, 32), (11.21, 0)])
for j in range(2):
    shift("Roof " + str(j), 9, [(0, z(109 + j * 32)), (4, z(60 + j * 39)), (7.12 + j * 4, zero)], 0)
shift("12V RGB unplugged", 7, [(16, z(41)), (19.8, zero)], 16)
shift("Button", 10, [(0, zero), (1.41, zero), (2, z(-0.96)), (2.37, zero)])
for i, n in enumerate(["Tower motor 0", "Tower motor 1", "Exhaust 0", "Exhaust 1"]):
    t = 2.27 + i * 0.21
    rotate(n, 10, 2, [(t, 0), (t + 2, 194 + i * 12), (20, (194 + i * 12) * (19 - t))])
    for c in (
        obs[n]
        .animation_data.action.layers[0]
        .strips[0]
        .channelbag(obs[n].animation_data.action_slot)
        .fcurves
    ):
        c.keyframe_points[-2].interpolation = "LINEAR"
p = next(n for n in b.data.materials["Power"].node_tree.nodes if n.type == "BSDF_PRINCIPLED")
p.inputs["Emission Color"].default_value = (0.17, 0.94, 1, 1)
for t, strength in [(2, 0), (2.29, 2.8)]:
    p.inputs["Emission Strength"].default_value = strength
    p.inputs["Emission Strength"].keyframe_insert(data_path="default_value", frame=F(10, t))
events = {}
homes = {n: obs[n].location.z for n in json.load(open("logs/docks.json"))}
homes["12V RGB unplugged"] = 0


def channels(o):
    a = o.animation_data
    return a.action.layers[0].strips[0].channelbag(a.action_slot).fcurves


def connect(ep, name, start, finish, distance):
    n = obs[name]
    keys = [(start, 1.0), (finish - 0.43, 0.23), (finish, 0.0)]
    shift(name, ep, [(t, z(distance * w)) for t, w in keys], start)
    events[name] = (ep, keys, distance)


for n, ep, t in [
    ("Audio", 5, 12),
    ("Panel", 5, 16),
    ("Board feed", 6, 4),
    ("EPS", 6, 8),
    ("Aux", 7, 12),
    ("USB A", 7, 4),
    ("USB C", 7, 8),
    ("Lighting", 7, 16),
    ("GPU", 8, 12),
    ("Chassis fans", 9, 12),
]:
    gate(n, ep, t)
for n, ep, t, end, d in [
    ("FAN 1", 4, 12, 15.28, 18),
    ("FAN 2", 4, 12, 18.98, 25),
    ("HD AUDIO", 5, 12, 15.22, 16),
    ("P LED", 5, 16, 18.19, 12),
    ("PWR SW", 5, 16, 19.16, 15),
    ("MB 18", 6, 4, 6.33, 21),
    ("MB 10", 6, 4, 7.32, 28),
    ("ATX 24", 6, 4, 19.09, 33),
    ("EPS A", 6, 8, 9.65, 21),
    ("EPS B", 6, 8, 10.72, 27),
    ("CPU 1", 6, 8, 13.74, 23),
    ("CPU 2", 6, 8, 15.29, 28),
    ("HDD LED", 7, 0, 2.1, 14),
    ("RESET", 7, 0, 3.21, 17),
    ("USB 3.0", 7, 4, 7.51, 23),
    ("USB-C", 7, 8, 11.26, 20),
    ("AUX 8", 7, 12, 13.37, 22),
    ("PCIe AUX", 7, 12, 15.19, 23),
    ("PCIe 16", 8, 12, 15.03, 20),
    ("GPU 16", 8, 12, 19.09, 23),
    ("CASE 1", 9, 12, 15.23, 19),
    ("CASE 2", 9, 12, 19.21, 22),
]:
    connect(ep, n, t, end, d)
events["12V RGB unplugged"] = (7, [(16, 1), (19.8, 0)], 41)
# A cable deforms from the same end translations as the plug bodies.
for o in list(obs):
    if not o.get("ring_count"):
        continue
    o.shape_key_add(name="Basis")
    size = o["sides"]
    rings = o["ring_count"]
    for field in ["flex_start", "flex_end"]:
        name = o[field]
        if not name and o.name.startswith("Unconnected"):
            name = "12V RGB unplugged"
        if not name:
            continue
        ep, keys, travel = events[name]
        delta = obs[name].matrix_world.to_3x3() @ Vector((0, 0, travel))
        morph = o.shape_key_add(name=name)
        for i in range(rings):
            d = i if field == "flex_start" else rings - i - 1
            x = min(1, max(0, (d - 4) / min(23, rings * 0.53)))
            v = delta * (1 - x * x * (3 - 2 * x))
            for k in range(size):
                morph.data[i * size + k].co += v
        source = next(
            c for c in channels(obs[name]) if c.data_path == "location" and c.array_index == 2
        )
        first = F(ep, keys[0][0])
        last = F(ep, keys[-1][0])
        for fr in range(first, last + 1):
            morph.value = max(0, min(1, (source.evaluate(fr) - homes[name]) / travel))
            morph.keyframe_insert(data_path="value", frame=fr)
        if name == "12V RGB unplugged":
            break
# Bake world matrices using evaluated Blender F-curves at every delivery frame.
L = 4800


def curves(o):
    d = o.animation_data
    if d and d.action:
        return d.action.layers[0].strips[0].channelbag(d.action_slot).fcurves
    return []


cache = {}


def world(o):
    if o.name in cache:
        return cache[o.name]
    if not o.animation_data:
        data = np.array(o.matrix_local)[None, :, :]
    else:
        v = np.tile(np.array(o.location), (L, 1))
        r = np.tile(np.array(o.rotation_euler), (L, 1))
        for c in curves(o):
            ar = v if c.data_path == "location" else r
            ar[:, c.array_index] = [c.evaluate(f) for f in range(1, L + 1)]
        data = np.tile(np.eye(4), (L, 1, 1))
        data[:, :3, 3] = v
        data[:, :3, :3] = [np.array(Euler(t).to_matrix()) for t in r]
    out = data if not o.parent else world(o.parent) @ data
    cache[o.name] = out
    return out


# Key native visibility as well as the delivery renderer mask.
hide = {}
for j, items in cutaways.items():
    for item in items:
        if not obs.get(item):
            continue
        for ob in obs[item].children_recursive:
            if ob.type in ["MESH", "CURVE", "FONT"]:
                hide.setdefault(ob, set()).add(j)
for ob, intervals in hide.items():
    changes = set([1])
    for j in intervals:
        changes.update([1 + (j - 1) * 96, 1 + j * 96])
    for f in sorted(changes):
        ob.hide_render = ((f - 1) // 96 + 1) in intervals
        ob.keyframe_insert(data_path="hide_render", frame=f)
sc.frame_set(L)
groups = [None] + [o for o in sc.objects if o.type == "EMPTY" and o.animation_data]
matrix = np.tile(np.eye(4, dtype="f"), (L, len(groups) + 1, 1, 1))
for i, g in enumerate(groups):
    if g:
        matrix[:, i] = world(g).transpose(0, 2, 1)
remarks = []
for i, sh in enumerate(shots):
    target = world(obs[sh["target"]])
    for k in range(96):
        f = i * 96 + k
        P = Vector((target[f if len(target) > 1 else 0] @ np.array([*sh["xyz"], 1]))[:3])
        q = k / 95
        q = 0.28 * q + 0.72 * q * q * (3 - 2 * q)
        w, az, el = [a * (1 - q) + c * q for a, c in zip(sh["a"], sh["b"])]
        az = rad(az)
        el = rad(el)
        direction = Vector((sin(az) * cos(el), -cos(az) * cos(el), sin(el)))
        right = Vector((cos(az), sin(az), 0))
        if i in (45, 49):
            bearing = (rad(90) - az) if i == 45 else az
            direction = Vector((sin(bearing) * cos(el), sin(el), cos(bearing) * cos(el)))
            right = Vector((cos(bearing), 0, -sin(bearing)))
        up = direction.cross(right)
        shiftX = 0.155 * sh["side"]
        center = P + Vector(sh["offset"])
        lens = 59 if i % 5 != 4 else 66
        cam.location = center + direction * w * lens / 36 - right * w * shiftX
        cam.rotation_euler = Matrix([right, up, direction]).transposed().to_euler()
        cam.keyframe_insert(data_path="location", frame=1 + f)
        cam.keyframe_insert(data_path="rotation_euler", frame=1 + f)
        cam.data.lens = lens
        if k in [0, 95]:
            cam.data.keyframe_insert(data_path="lens", frame=1 + f)
        matrix[f, -1, :3, :3] = np.array([right, up, direction])
        matrix[f, -1, 3] = [*cam.location, lens / 18]
        v = P - cam.location
        scale = 960 * lens / 18 / (-v.dot(direction))
        remarks.append([round(960 + v.dot(right) * scale, 2), round(540 - v.dot(up) * scale, 2)])
matrix.tofile("frames/transforms")
np.array(remarks, "f").tofile("frames/leaders")
json.dump([g.name if g else "World" for g in groups], open("logs/batches.json", "w"))
json.dump(events, open("logs/events.json", "w"))
sc.frame_set(1)
assert b.ops.wm.save_as_mainfile(filepath=os.path.abspath("src/Bench-PC.blend"), compress=True) == {
    "FINISHED"
}
print("Wrote", len(groups), L, flush=True)
