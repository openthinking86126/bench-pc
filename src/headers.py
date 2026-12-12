"""Mating halves share one local coordinate system. The final axis is insertion."""

registry = {}
plugs = {}


def grid(nx, ny, pitch, omit=()):
    return [
        (i, j, (i - (nx - 1) / 2) * pitch, (j - (ny - 1) / 2) * pitch)
        for j in range(ny)
        for i in range(nx)
        if (i, j) not in omit
    ]


def rectkey(w, d, k):
    x = w / 2
    y = d / 2
    c = k * w
    return (
        [(-x, -y + c), (-x + c, -y), (x - c, -y), (x, -y + c), (x, y), (-x, y)]
        if k
        else [(-x, -y), (x, -y), (x, y), (-x, y)]
    )


def well(a, p, pitch, opening, key, h, m="Socket", angle=0, n="Keyed cavity"):
    # A hollow extrusion. Its inside has either two clipped corners or four full corners.
    k = ("well", pitch, opening, key, h, m)
    if k not in cache:
        ext = rectkey(pitch - 0.02, pitch - 0.02, 0.0009 if key else 0)
        inn = rectkey(opening, opening, key)
        v = [(x, y, z) for z, path in [(0, ext), (h, ext), (h, inn), (0, inn)] for x, y in path]
        L = len(inn)
        f = []
        for t in range(4):
            for j in range(L):
                i = t * L
                u = (t + 1) % 4 * L
                l = (j + 1) % L
                f.append((i + j, i + l, u + l, u + j))
        me = D.meshes.new(n)
        me.from_pydata(v, [], f)
        cache[k] = me
    return obj(n, cache[k], p, a, m, (0, 0, angle))


def dock(a, n, p, r=(0, 0, 0)):
    f = group(n, p, a, r)
    registry[n] = f
    return f


def power(a, n, p, count, scheme, angle=0, pitch=4.2, r=None):
    h = 9.96 if pitch > 4 else 6.4
    f = dock(a, n, p, r if r else (0, 0, angle))
    f["family"] = scheme
    f["pins"] = 2 * count
    f["pitch"] = pitch
    f["depth"] = h
    # Each row is read left to right with the retention ramp at the top.
    masks = {
        "EPS": ["SDDS", "DSSD"],
        "PCIE": ["DDSS", "SSDD"],
        "ATX": ["SDDSSDDSSDDS", "DSSDDSSDDSSD"],
        "GPU": ["DSDSDS", "SDSDSD"],
    }
    mask = masks.get(scheme, ["".join("SD"[(i + j) % 2] for i in range(count)) for j in range(2)])
    f["keys"] = "".join(mask)
    B(f, (0, 0, 0.87), (count * pitch + 1.1, pitch * 2 + 1.34, 1.71), "Jet", 0.37)
    for i, j, x, y in grid(count, 2, pitch):
        key = 0.235 if mask[j][i] == "D" else 0.0
        well(
            f,
            (x, y, 1.7),
            pitch,
            pitch * 0.84,
            key,
            h - 1.7,
            "POM",
            n="D well" if key else "Square well",
        )
        B(f, (x, y, h * 0.505), (0.88, 0.88, h * 0.72), "Tin", 0.13, n="Male terminal")
        B(f, (x, y, h * 0.874), (0.58, 0.58, 0.36), "Gilt", 0.07)
    for s in (-1, 1):
        B(
            f,
            (s * (count * pitch * 0.5 + 0.32), 0, h / 2),
            (0.64, pitch * 2 + 0.81, h - 0.13),
            "Socket",
            0.13,
        )
        B(f, (0, s * (pitch + 0.29), h / 2), (count * pitch + 0.08, 0.58, h - 0.07), "Socket", 0.12)
    B(
        f,
        (0, pitch + 1.01, h * 0.69),
        (min(7, count * pitch * 0.55), 1, h * 0.25),
        "Mid",
        0.18,
        n="Catch ramp",
    )
    if scheme == "GPU":
        B(f, (0, -pitch - 1.86, h * 0.59), (11.72, 2.78, h * 0.79), "Socket", 0.3)
        for i in range(4):
            x = (i - 1.5) * 2.25
            well(f, (x, -pitch - 1.88, h * 0.94), 2.18, 1.5, 0, 0.58, "Mid")
            B(f, (x, -pitch - 1.88, h * 0.96), (0.52, 0.6, 0.64), "Gilt", 0.08)
    return f


def head(a, n, x, y, w, h, p, skip=(), angle=0, kind="Signal", zbase=0):
    f = dock(a, n, (x, y, zbase), (0, 0, angle))
    f["family"] = kind
    f["pitch"] = p
    f["width"] = w
    f["rows"] = h
    f["omit"] = json.dumps(skip)
    f["pins"] = w * h - len(skip)
    shroud = kind == "USB3"
    bottom = 1.55 if shroud else 2.16
    f["depth"] = bottom
    B(f, (0, 0, bottom * 0.5), (p * w + 0.14, p * h + 0.11, bottom), "Socket", 0.14)
    for i, j, cx, cy in grid(w, h, p, skip):
        C(f, (cx, cy, bottom), 0.59, 0.41, "Satin", 0.05, N=8)
        B(
            f,
            (cx, cy, bottom + 2.95),
            (0.59, 0.59, 6.12),
            "Gilt" if kind == "USB3" else "Tin",
            0.078,
            n=n + " contact",
        )
    if kind == "PWM":
        B(f, (-1.27, 1.82, 4.76), (7.28, 1.09, 8.68), "Mid", 0.16, n="PWM guide fin")
        for s in [-1, 1]:
            B(f, (-1.27 + s * 3.4, 1.31, 4.36), (0.45, 0.5, 6.9), "Mid", 0.11)
    if shroud:
        for s in (-1, 1):
            B(f, (s * (p * w / 2 + 0.77), 0, 4.81), (1.03, p * h + 2.11, 9.42), "POM")
            B(f, (s * 6.51, -p * h / 2 - 0.74, 4.78), (7.64, 1.01, 9.37), "POM")
        B(f, (0, p * h / 2 + 0.71, 4.81), (p * w + 0.36, 1.08, 9.5), "POM")
        B(f, (0, -p * h / 2 - 0.74, 1.34), (5.51, 1.1, 2.48), "POM")
    return f


def usbc(a, n, x, y):
    f = dock(a, n, (x, y, 0))
    f["family"] = "Type E"
    f["pins"] = 20
    f["depth"] = 2.0
    B(f, (0, 0, 0.93), (6.62, 14.42, 1.86), "Jet")
    for s in (-1, 1):
        B(f, (s * 2.98, 0, 4.67), (0.65, 13.8, 9.19), "Nickel", 0.18)
        B(f, (0, s * 6.95, 4.62), (5.7, 0.56, 9.05), "Satin", 0.1)
        B(f, (s * 0.48, 0, 4.63), (0.89, 10.9, 6.4), "Socket", 0.17)
        array(
            f,
            "Type E contacts",
            [(s * 1.01, i * 0.93 - 4.19, 4.95, 0.25, 0.53, 5.15) for i in range(10)],
            "Gold",
        )
    B(f, (-2.09, 5.67, 5.02), (1.24, 1.7, 8.28), "POM", 0.12, n="Polarizing shoulder")
    return f


def sata(a, x, y):
    for j in range(2):
        f = group("SATA6G", (x, y, 4.4 + j * 7.9), a, (90, 0, 90))
        B(f, (0, 0, -5.02), (16.7, 7.7, 8), "Socket")
        for s in (-1, 1):
            B(f, (s * 7.81, 0, 1.05), (1.01, 7.53, 5.2), "POM")
            B(f, (0, s * 3.29, 1.17), (14.89, 1.02, 5.39), "POM")
        poly(
            f,
            0,
            0,
            1.28,
            [(-6, -1.76), (5.9, -1.76), (5.9, -0.59), (-4.86, -0.59), (-4.86, 1.46), (-6, 1.46)],
            4.64,
            "Jet",
            0.11,
            "SATA L key",
        )
        array(
            f,
            "SATA leaves",
            [(i * 1.27 - 3.4, -0.5, 1.26, 0.63, 0.21, 4.29) for i in range(7)],
            "Brass",
        )
