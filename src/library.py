"""Generate an editable, unanimated desktop in a fresh Blender process. Units are mm."""

import bpy as b, bmesh, math, random, sys, os
from math import sin, cos, pi, radians as rad
from mathutils import Vector

b.ops.wm.read_factory_settings(use_empty=True)
D = b.data
S = b.context.scene
S.unit_settings.system = "METRIC"
S.unit_settings.scale_length = 0.001
S.unit_settings.length_unit = "MILLIMETERS"
S.render.engine = "CYCLES"
S.cycles.samples = 24
S.render.resolution_x = 1920
S.render.resolution_y = 1080
S.render.resolution_percentage = 100
S.render.fps = 24
S.frame_end = 4800
S.world = D.worlds.new("Dusk")
S.world.color = (0.21, 0.25, 0.34)
b.context.preferences.filepaths.save_version = 0
mats = {}


def mat(n, c, metal=0.15, rough=0.38):
    m = mats[n] = D.materials.new(n)
    rgb = tuple((x / 255) ** 2.2 for x in bytes.fromhex(c))
    m.diffuse_color = (*rgb, 1)
    m.metallic = metal
    m.roughness = rough
    p = next(t for t in m.node_tree.nodes if t.type == "BSDF_PRINCIPLED")
    for k, v in [("Base Color", m.diffuse_color), ("Metallic", metal), ("Roughness", rough)]:
        p.inputs[k].default_value = v


for x in [
    ("Ink", "101523"),
    ("Graphite", "293344", 0.52),
    ("Slate", "53647a", 0.58),
    ("Nickel", "c4d2dd", 0.82, 0.27),
    ("Chalk", "eeeade", 0.26),
    ("Tea", "11615f"),
    ("PCB", "15454a"),
    ("Gold", "ffb54d", 0.73, 0.23),
    ("Copper", "e57944", 0.69),
    ("Tangerine", "ff591d", 0.21),
    ("Mint", "6deacb"),
    ("Power", "6effd5"),
    ("Rubber", "141c29", 0),
    ("Bench", "172335", 0),
]:
    mat(*x)


def collection(s):
    global col
    col = D.collections.new(s)
    S.collection.children.link(col)


def obj(n, data, p, par=None, m=None, r=(0, 0, 0)):
    o = D.objects.new(n, data)
    col.objects.link(o)
    o.parent = par
    o.location = p
    o.rotation_euler = tuple(map(rad, r))
    if m and not data.materials:
        data.materials.append(mats[m])
    if not data:
        o.empty_display_size = 3
    return o


def group(n, p=(0, 0, 0), par=None, r=(0, 0, 0)):
    return obj(n, None, p, par, None, r)


cache = {}


def shape(par, n, p, d, m, w=0.35, r=(0, 0, 0), sides=0):
    k = (d, m, w, sides)
    if k not in cache:
        me = D.meshes.new(n)
        bm = bmesh.new()
        if sides:
            bmesh.ops.create_cone(
                bm, cap_ends=True, segments=sides, radius1=d[0], radius2=d[0], depth=d[2]
            )
        else:
            bmesh.ops.create_cube(bm, size=1)
            bmesh.ops.scale(bm, vec=d, verts=bm.verts[:])
        if w:
            bmesh.ops.bevel(
                bm,
                geom=[
                    e
                    for e in bm.edges
                    if not sides or abs(e.verts[0].co.z - e.verts[1].co.z) < 0.0001
                ],
                offset=min(min(d) * 0.42, w),
                segments=3,
                affect="EDGES",
                clamp_overlap=True,
            )
        bm.to_mesh(me)
        bm.free()
        cache[k] = me
    return obj(n, cache[k], p, par, m, r)


def B(a, p, d, m="Graphite", w=0.35, r=(0, 0, 0), n="Panel"):
    return shape(a, n, p, d, m, w, r)


def C(a, p, R, h, m="Nickel", w=0.2, r=(0, 0, 0), N=40, n="Drum"):
    return shape(a, n, p, (R, R, h), m, w, r, N)


def text(a, p, s, size, m="Chalk", r=(0, 0, 0)):
    t = D.curves.new("Engraving", "FONT")
    t.body = s
    t.align_x = t.align_y = "CENTER"
    t.size = size
    t.offset = 0.009
    t.extrude = 0.022
    return obj(s, t, p, a, m, r)


def tube(a, pts, R, m="Slate", smooth=True, loop=False):
    t = D.curves.new("Bend", "CURVE")
    t.dimensions = "3D"
    t.bevel_depth = R
    t.bevel_resolution = 3
    t.use_fill_caps = True
    l = t.splines.new("BEZIER" if smooth else "POLY")
    u = l.bezier_points if smooth else l.points
    u.add(len(pts) - 1)
    for v, x in zip(u, pts):
        if smooth:
            v.co = x
            v.handle_left_type = v.handle_right_type = "AUTO"
        else:
            v.co = (*x, 1)
    l.use_cyclic_u = loop
    return obj("Loom", t, (0, 0, 0), a, m)


def ring(a, x, y, z, R, t, m):
    return tube(
        a,
        [(x + R * cos(i * pi / 48), y + R * sin(i * pi / 48), z) for i in range(96)],
        t,
        m,
        False,
        True,
    )


def bolt(a, x, y, z, R=2):
    C(a, (x, y, z + 0.48), R, 1.12, "Nickel", 0.28, N=24, n="Screw")
    for i in [0, 90]:
        B(a, (x, y, z + 1.06), (R * 1.35, 0.48, 0.08), "Ink", 0.02, (0, 0, i), "Phillips")


# Factory finishes. Keys are shared by the offline Metal pass and the native materials.
for key, co, metal, rough in [
    ("Mask", "181920", 0.1, 0.54),
    ("Mid", "373940", 0.28, 0.38),
    ("Smoke", "4d5157", 0.66, 0.29),
    ("Dye", "1d3634", 0.24, 0.55),
    ("Socket", "26252a", 0.12, 0.47),
    ("Black", "07090e", 0.11, 0.59),
    ("Jet", "101114", 0.38, 0.43),
    ("Lid", "b9babc", 0.79, 0.24),
    ("Satin", "878680", 0.75, 0.24),
    ("Ti", "c9bfac", 0.78, 0.21),
    ("Trace", "444047", 0.49, 0.26),
    ("Brass", "c79848", 0.83, 0.23),
    ("Badge", "a29d93", 0.42, 0.33),
    ("Red", "d52b22", 0.18, 0.32),
    ("Sand", "e5c7a6", 0.05, 0.52),
    ("Cocoa", "663932", 0.09, 0.4),
    ("Pad", "8f4b36", 0.04, 0.54),
    ("Snow", "dfdfe1", 0.23, 0.44),
    ("Wire", "242427", 0.01, 0.68),
    ("Ceramic", "a5876e", 0.19, 0.4),
    ("Blue", "1b67bf", 0.08, 0.45),
    ("Yellow", "edc624", 0.24, 0.4),
    ("Core", "1c4e40", 0.19, 0.46),
    ("Seal", "090a0c", 0.1, 0.65),
]:
    mat(key, co, metal, rough)


# Closed extrusions with a non-rectangular silhouette.
def prism(a, p, points, h, m, w=0, r=(0, 0, 0), n="Profile"):
    poly = list(points)
    if sum(x * v - y * u for (x, y), (u, v) in zip(poly, poly[1:] + poly[:1])) < 0:
        poly.reverse()
    L = len(poly)
    k = (tuple(poly), h, m, w)
    if k not in cache:
        me = D.meshes.new(n)
        me.from_pydata(
            [(x, y, z) for z in [-h / 2, h / 2] for x, y in poly],
            [],
            [list(reversed(range(L))), list(range(L, L * 2))]
            + [(i, (i + 1) % L, (i + 1) % L + L, i + L) for i in range(L)],
        )
        if w:
            bm = bmesh.new()
            bm.from_mesh(me)
            bmesh.ops.bevel(
                bm,
                geom=bm.edges[:],
                offset=min(w, h * 0.36),
                segments=2,
                affect="EDGES",
                clamp_overlap=True,
            )
            bm.to_mesh(me)
            bm.free()
        cache[k] = me
    return obj(n, cache[k], p, a, m, r)


def array(a, n, blocks, m):
    # One mesh for a regular bank of contacts, vias or surface components.
    me = D.meshes.new(n)
    verts = []
    faces = []
    for x, y, z, s, t, u, *rot in blocks:
        A = rad(rot[0]) if rot else 0
        co, si = cos(A), sin(A)
        i = len(verts)
        for Z in (-u * 0.5, u * 0.5):
            for X, Y in [
                (-s * 0.5, -t * 0.5),
                (s * 0.5, -t * 0.5),
                (s * 0.5, t * 0.5),
                (-s * 0.5, t * 0.5),
            ]:
                verts.append((x + X * co - Y * si, y + X * si + Y * co, z + Z))
        faces.extend(
            [
                tuple(i + j for j in f)
                for f in [
                    (3, 2, 1, 0),
                    (4, 5, 6, 7),
                    (0, 1, 5, 4),
                    (1, 2, 6, 5),
                    (2, 3, 7, 6),
                    (3, 0, 4, 7),
                ]
            ]
        )
    me.from_pydata(verts, [], faces)
    return obj(n, me, (0, 0, 0), a, m)


def ann(a, p, outer, inner, h, m, r=(0, 0, 0), n=64, square=False):
    key = (outer, inner, h, m, n, square)
    if key not in cache:
        me = D.meshes.new("Bore")
        verts = []
        faces = []
        for z, R in [(-h / 2, outer), (h / 2, outer), (h / 2, inner), (-h / 2, inner)]:
            for j in range(n):
                t = j * 2 * pi / n
                scale = R / max(abs(cos(t)), abs(sin(t))) if square and R == outer else R
                verts.append((scale * cos(t), scale * sin(t), z))
        for k in range(4):
            for i in range(n):
                x = k * n
                y = (k + 1) % 4 * n
                l = (i + 1) % n
                faces.append((x + i, x + l, y + l, y + i))
        me.from_pydata(verts, [], faces)
        cache[key] = me
    return obj("Bore", cache[key], p, a, m, r)


def screw(a, p, R=2.25, m="Satin", r=(0, 0, 0)):
    g = group("Fastener", p, a, r)
    C(g, (0, 0, 0.56), R, 1.17, m, 0.39, N=24)
    prism(
        g,
        (0, 0, 1.16),
        [
            (R * x, R * y)
            for x, y in [
                (-0.17, -0.66),
                (0.17, -0.66),
                (0.17, -0.17),
                (0.66, -0.17),
                (0.66, 0.17),
                (0.17, 0.17),
                (0.17, 0.66),
                (-0.17, 0.66),
                (-0.17, 0.17),
                (-0.66, 0.17),
                (-0.66, -0.17),
                (-0.17, -0.17),
            ]
        ],
        0.06,
        "Black",
        0,
        (0, 0, 18),
        "Drive recess",
    )
    return g


def pins(a, x, y, z, k, step=2.54):
    for j in range(k):
        B(a, (x + j * step, y, z + 2.6), (0.64, 0.64, 5.3), "Brass", 0.12)


def ic(a, x, y, w, h, mark=""):
    B(a, (x, y, 0.77), (w, h, 1.45), "Jet", 0.25)
    if mark:
        text(a, (x, y, 1.53), mark, min(h * 0.36, w / len(mark) * 1.24), "Badge")
    C(a, (x - w * 0.34, y + h * 0.34, 1.51), 0.29, 0.08, "Smoke", 0, N=10)
    array(
        a,
        "Gull wings",
        [
            (x + s * (w / 2 + 0.3), y + j - (int(h) - 2) * 0.5, 0.42, 0.79, 0.45, 0.51)
            for j in range(int(h) - 1)
            for s in [-1, 1]
        ],
        "Satin",
    )


def capbank(a, x, y, n, dx, dy):
    for j in range(n):
        px = x + dx * j
        py = y + dy * j
        C(a, (px, py, 3.2), 2.65, 6.42, "Mid", 0.23, N=20)
        C(a, (px, py, 6.44), 2.36, 0.2, "Satin", 0.05, N=20)
        B(a, (px, py - 1.45, 6.56), (3, 0.7, 0.09), "Mask", 0.01)
        text(a, (px, py + 0.45, 6.57), "560", 1.25, "Mask")
