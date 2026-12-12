"""The local origin is the center of the motherboard. +Z is the component side."""

import os, sys, json, math, random
from mathutils import Matrix

root = os.path.dirname(os.path.abspath(__file__))


def loadmodule(n):
    f = os.path.join(root, n + ".py")
    exec(compile(open(f).read(), f, "exec"), globals())


loadmodule("library")
loadmodule("air")
for name, hexval, metal in [
    ("Onyx", "121217", 0.45),
    ("PCB matte", "19191c", 0.21),
    ("Edge", "36373c", 0.71),
    ("Vanadium", "676b70", 0.84),
    ("Tin", "b1b0ad", 0.69),
    ("Gilt", "dcac55", 0.75),
    ("Ivory", "e4e6e4", 0.35),
    ("Violet", "c0adff", 0.52),
    ("Rouge", "ef1b42", 0.21),
    ("Braid", "242529", 0.09),
    ("Lava", "eb4e39", 0.19),
    ("Marker", "ecbe58", 0.33),
    ("Deep", "08090d", 0.12),
    ("POM", "23232a", 0.13),
    ("Fiber", "484951", 0.22),
    ("Logo", "ecf1ff", 0.59),
    ("Indigo", "495eb1", 0.23),
    ("Varnish", "25252b", 0.25),
    ("Jade", "094053", 0.36),
]:
    mat(name, hexval, metal)


def tag(a, x, y, z, s, h=1.45, m="Ivory", angle=0):
    return text(a, (x, y, z), s, h, m, (0, 0, angle))


def bar(a, p, q, z, w, h, m="Edge", n="Inlay"):
    x, y = p
    u, v = q
    return B(
        a,
        ((x + u) / 2, (y + v) / 2, z),
        (math.hypot(u - x, v - y), w, h),
        m,
        min(0.12, h * 0.27),
        (0, 0, math.degrees(math.atan2(v - y, u - x))),
        n,
    )


def line(a, pts, z, r, m, loop=False):
    o = tube(a, [(x, y, z) for x, y in pts], r, m, False, loop)
    o.data.bevel_resolution = 0
    return o


def cham(w, d, c):
    x = w / 2
    y = d / 2
    return [
        (-x + c, -y),
        (x - c, -y),
        (x, -y + c),
        (x, y - c),
        (x - c, y),
        (-x + c, y),
        (-x, y - c),
        (-x, -y + c),
    ]


def poly(a, x, y, z, points, h, m, w=0, n="Machined element"):
    return prism(a, (x, y, z), points, h, m, w, n=n)


def torx(a, x, y, z, r=2.72):
    C(a, (x, y, z + 0.41), r, 0.89, "Satin", 0.31, N=24)
    poly(
        a,
        x,
        y,
        z + 0.873,
        [
            (
                r * (0.60 if j % 2 else 0.37) * cos(j * pi / 6),
                r * (0.60 if j % 2 else 0.37) * sin(j * pi / 6),
            )
            for j in range(12)
        ],
        0.076,
        "Deep",
    )


def block(a, n, p, d, m, w=0.26):
    return B(a, p, d, m, w, n=n)


def terminal(a, p, R=0.4, depth=6):
    return C(a, p, R, depth, "Tin", 0, N=6)


loadmodule("headers")
loadmodule("board")
loadmodule("compute")
loadmodule("chassis")
loadmodule("connect")
loadmodule("end")
