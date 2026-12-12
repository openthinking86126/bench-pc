"""Mechanically paired plugs. Distances and jacket paths are illustrative, not electrical pinouts."""

collection("11 | Keyed connectors • paired terminals")


def mate(n, label, offset=(0, 0), parent=None):
    f = registry[n]
    t = group(label, (offset[0], offset[1], f["depth"] + 0.12), f)
    t["socket"] = n
    t["axis"] = "+Z"
    plugs[label] = t
    return t


def shell(a, pos, outer, inner, k, h, material):
    key = ("barrel", outer, k, h, material)
    if key not in cache:
        ext = rectkey(outer, outer, k)
        inn = rectkey(inner, inner, 0.05 if k else 0)
        v = [(x, y, z) for z, path in [(0, ext), (h, ext), (h, inn), (0, inn)] for x, y in path]
        n = len(ext)
        me = D.meshes.new("Hollow contact")
        me.from_pydata(
            v,
            [],
            [
                (u * n + i, u * n + (i + 1) % n, (u + 1) % 4 * n + (i + 1) % n, (u + 1) % 4 * n + i)
                for u in range(4)
                for i in range(n)
            ],
        )
        cache[key] = me
    return obj("Crimp" if material == "Brass" else "Sleeve", cache[key], pos, a, material)


def mainplug(n, label):
    f = registry[n]
    m = mate(n, label)
    count = f["pins"] // 2
    pt = f["pitch"]
    key = f["keys"]
    H = f["depth"] - 2.13
    m["keys"] = key
    m["pins"] = 2 * count
    for i, j, x, y in grid(count, 2, pt):
        # Hollow square or D-shaped towers around the header pins.
        k = 0.23 if key[j * count + i] == "D" else 0.0
        R = 0.768 * pt
        shell(m, (x, y, -H), R, 1.56, k, H, "Mid")
        shell(m, (x, y, -H + 0.24), 1.48, 1.16, 0, H - 0.05, "Brass")
        B(m, (x, y, 9.46), (pt * 0.9, pt * 0.89, 1.4), "POM", 0.18)
        C(m, (x, y, 10.3), pt * 0.35, 0.64, "Deep", 0.09, N=12)
    width = count * pt
    B(m, (0, 0, 4.69), (width + 0.27, pt * 2 + 0.41, 9.34), "Socket", 0.43)
    B(m, (0, 0, 0.58), (width + 0.74, pt * 2 + 0.85, 1.18), "Braid", 0.17)
    for s in [-1, 1]:
        array(
            m,
            "Strain ribs",
            [
                (pt * (i - (count - 1) / 2), s * (pt + 0.14), 5.15, 0.54, 0.67, 7.46)
                for i in range(count)
            ],
            "Mid",
        )
    B(m, (0, pt + 1.5, 6.11), (4.55, 3.18, 1.85), "POM")
    B(m, (0, pt + 2.4, 2.17), (4.98, 1.04, 15.18), "Mid", 0.23, (-5, 0, 0), "Locking spring")
    B(m, (0, pt + 1.68, -5.32), (4.8, 1.61, 1.31), "POM", 0.21, n="Latch tooth")
    for k in range(3):
        B(m, (0, pt + 3.47, 7 + k * 1.02), (5.52, 0.63, 0.6), "Fiber", 0.11)
    if f["family"] == "EPS":
        B(m, (0, 0, 9.61), (0.38, 8.45, 0.82), "Black", 0.06)
    if f["family"] == "GPU":
        B(m, (0, -pt - 1.95, 3.34), (11.55, 2.72, 6.41), "POM", 0.26)
        for i in range(4):
            well(m, ((i - 1.5) * 2.25, -pt - 1.88, -0.36), 2.13, 1.14, 0, 0.88, "Fiber")
    text(m, (0, -pt - 0.58, 4.75), label, 1.79, "Ivory", (90, 0, 0))
    return m


for n, label in [
    ("ATX_PWR", "ATX 24"),
    ("CPU_12V_1", "CPU 1"),
    ("CPU_12V_2", "CPU 2"),
    ("PCIE_8PIN_PWR", "PCIe AUX"),
    ("GPU_16", "GPU 16"),
    ("PSU_18", "MB 18"),
    ("PSU_10", "MB 10"),
    ("PSU_16", "PCIe 16"),
    ("PSU_CPU_PCIe_1", "EPS A"),
    ("PSU_CPU_PCIe_2", "EPS B"),
    ("PSU_CPU_PCIe_3", "AUX 8"),
]:
    mainplug(n, label)


def signal(n, label, offset=(0, 0), twin=False):
    f = registry[n]
    m = mate(n, label, offset)
    w, h, pt, omit = (
        (2, 1, 2.54, []) if twin else (f["width"], f["rows"], f["pitch"], json.loads(f["omit"]))
    )
    m["omit"] = json.dumps(omit)
    m["pins"] = w * h - len(omit)
    usb = f["family"] == "USB3"
    pwm = f["family"] == "PWM"
    depth = 10.4 if usb else 9
    mat = "Indigo" if usb else "POM"
    # Every blank is solid while the other positions are open sleeves.
    for i, j, x, y in grid(w, h, pt):
        if [i, j] in omit:
            B(m, (x, y, 3.52), (pt - 0.06, pt - 0.06, 7.03), "Badge", 0.09, n="Blocked position")
        else:
            well(m, (x, y, 0.036), pt - 0.026, 1.34, 0.085, 7.02, mat, n="Female sleeve")
            C(m, (x, y, 6.83), 0.48, 0.65, "Brass", 0.075, N=12)
    B(m, (0, 0, (depth + 7) / 2), (pt * w - 0.08, pt * h - 0.06, depth - 6.9), mat, 0.2)
    for s in [-1, 1]:
        B(m, (0, s * (h * pt / 2 - 0.082), 4.7), (w * pt - 0.11, 0.152, 8.33), mat, 0.055)
    if usb:
        B(m, (0, -2.36, 5.11), (4.41, 0.79, 7.23), "Indigo", 0.18, n="USB polarizing rail")
        B(m, (0, 0, 11.4), (21.45, 6.11, 4.9), "Jet")
        for k in [-7, -3, 3, 7]:
            B(m, (k, 0, 14.2), (1, 6, 2.81), "Mid")
    if pwm:
        for x in [-5.01, 2.47]:
            B(m, (x, 1.63, 5.83), (0.36, 1.67, 7.33), "Mid", 0.07, n="Fan plug guide")
    if twin:
        tag(m, 0, 0, 9.12, "+" if "LED" in label else "SW", 1.18)
    text(m, (0, -pt * h / 2 - 0.032, 5.03), label, 1.6 if w > 2 else 1.03, "Ivory", (90, 0, 0))
    return m


for n, label in [
    ("CPU_FAN", "FAN 1"),
    ("CPU_OPT", "FAN 2"),
    ("CHA_FAN1", "CASE 1"),
    ("CHA_FAN2", "CASE 2"),
    ("F_AUDIO", "HD AUDIO"),
    ("U5G_E34", "USB 3.0"),
]:
    signal(n, label)
for i, label in enumerate(["P LED", "PWR SW", "HDD LED", "RESET"]):
    m = signal(
        "F_PANEL", label, ((-1.5 if i % 2 == 0 else 0.5) * 2.54, 1.27 if i < 2 else -1.27), True
    )
    if i % 2 == 0:
        poly(m, -1.3, -0.81, 9.19, [(-0.45, 0), (0.45, 0), (0, 0.76)], 0.09, "Gold")
        m["positive_pin"] = 2 if i == 0 else 1
m = mate("U20G_C9", "USB-C")
m["pins"] = 20
for s in [-1, 1]:
    B(m, (s * 1.84, -0.36, 4.38), (0.81, 10.76, 8.41), "Nickel", 0.21)
    array(
        m,
        "Type E wiping contacts",
        [(s * 1.32, i * 0.93 - 4.19, 4.25, 0.21, 0.51, 6.82) for i in range(10)],
        "Gold",
    )
B(m, (0, 0, 11.85), (6.32, 14.27, 8.07), "Socket", 0.55)
for i in range(3):
    B(m, (0, 0, 16.3 + i * 1.4), (5.84, 9.7, 0.89), "Mid", 0.23)
tag(m, 0, 0, 15.97, "TYPE E", 2.21, "Tin", 90)
# The older 12 V four-position case light lead is deliberately parked.
rgb = group("12V RGB unplugged", (251, 18, 19), case, (0, 0, -26))
B(rgb, (0, 0, 6.5), (11.31, 4.67, 11.56), "Socket")
for i in range(4):
    well(rgb, (i * 2.54 - 3.81, 0, 12.2), 2.52, 1.39, 0, 0.92, "Mid")
text(rgb, (0, -2.38, 7), "12V RGB", 2.03, "Ivory", (90, 0, 0))
poly(rgb, -3.81, 1.86, 12.42, [(-0.6, 0), (0.6, 0), (0, -0.6)], 0.12, "Gold")
b.context.view_layer.update()
collection("12 | Flexible cable runs")


# Ring-by-ring skinned paths, with endpoint shape keys. Weight falls off along the first bend.
def runmesh(name, pts, R, first, last, par=None, shade="Braid", resolution=8):
    par = par or wires
    ps = list(map(Vector, pts))
    path = []
    for i in range(len(ps) - 1):
        a, c = ps[i : i + 2]
        b0 = ps[max(0, i - 1)]
        d = ps[min(len(ps) - 1, i + 2)]
        L = (c - a).length
        t1 = (c - b0).normalized() * L * 0.82
        t2 = (d - a).normalized() * L * 0.82
        for k in range(resolution):
            t = k / resolution
            path.append(
                a * (2 * t**3 - 3 * t * t + 1)
                + c * (3 * t * t - 2 * t**3)
                + t1 * t * (1 - t) ** 2
                + t2 * t * t * (t - 1)
            )
    path.append(ps[-1])
    # Contain the curve, including its radius, above the removable intake grille.
    for q in path:
        if q.y < -174:
            q.y = -174 - 10.5 * math.tanh((-q.y - 174) / 10.5)
    normal = Vector((0.707, 0.707, 0))
    verts = []
    faces = []
    N = 8
    for i, p in enumerate(path):
        tang = (path[min(len(path) - 1, i + 1)] - path[max(0, i - 1)]).normalized()
        normal = (normal - tang * tang.dot(normal)).normalized()
        bi = tang.cross(normal)
        for j in range(N):
            v = normal * cos(j * pi * 2 / N) + bi * sin(j * pi * 2 / N)
            verts.append(p + v * R)
            if i:
                q = i * N + j
                l = i * N + (j + 1) % N
                faces.append((q - N, l - N, l, q))
    faces.extend([list(reversed(range(N))), list(range(len(verts) - N, len(verts)))])
    me = D.meshes.new(name)
    me.from_pydata(verts, [], faces)
    for f in me.polygons:
        f.use_smooth = True
    o = obj(name, me, (0, 0, 0), par, shade)
    o["flex_start"] = first or ""
    o["flex_end"] = last or ""
    o["ring_count"] = len(path)
    o["sides"] = N
    o["length_mm"] = sum((a - c).length for a, c in zip(path, path[1:]))
    return o


def gate(name):
    global wires
    wires = group("Harness " + name)


def P(key, x=0, y=0, z=10):
    return tuple(plugs[key].matrix_world @ Vector((x, y, z)))


def lift(key, k, pt, j, pitch, z):
    return P(key, (k - (pt - 1) * 0.5) * pitch, (j - 0.5) * pitch, z)


gate("Tower")
for j, (n, x) in enumerate([("FAN 1", 55), ("FAN 2", -33)]):
    y = 134 + j * 4
    start = P(n, z=8.55)
    for i in range(4):
        dx = (i - 1.5) * 1.23
        runmesh(
            "PWM strand",
            [
                P(n, (i - 1.5) * 2.54, 0, 8.06),
                P(n, dx, 0, 23),
                (start[0] + dx, 143, 44),
                (x + dx, y, 61),
                (x + dx, 125, 56),
                (x + dx, 121, 50),
            ],
            0.55,
            n,
            None,
            par=wires,
            shade="Fiber" if i == 0 else "Wire",
        )
# Power looms route around the right-hand edge, keeping the viewing side open.
gate("Board feed")
for j in range(2):
    for i in range(12):
        u = (i - 5.5) * 3.32
        v = (j - 0.5) * 3.7
        far = "MB 18" if i < 8 else "MB 10"
        pp = i if i < 8 else i - 8
        runmesh(
            "ATX sleeve",
            [
                lift("ATX 24", i, 12, j, 4.2, 9.5),
                lift("ATX 24", i, 12, j, 4.2, 31),
                (134 + v, 74 - u, 56 + v),
                (162 + v, 83 - u * 0.41, 34 + u * 0.69),
                (177 + v, 121, 19 + u),
                (176 + v, 161, 17 + u),
                (171 + v, 191, 44 + u),
                (136, 216 + v, 67 - u * 1.13),
                (85, 238 + v, 86 - u),
                lift(far, pp, 9 if i < 8 else 5, j, 4.2, 9.6),
            ],
            1.47,
            "ATX 24",
            far,
            shade="Wire" if j else "Braid",
        )
gate("EPS")
for k, n in enumerate(["CPU 1", "CPU 2"]):
    far = ["EPS A", "EPS B"][k]
    for j in range(2):
        for i in range(4):
            u = (i - 1.5) * 3.22
            v = (j - 0.5) * 3.41
            runmesh(
                "CPU sleeve",
                [
                    lift(n, i, 4, j, 4.2, 9.42),
                    lift(n, i, 4, j, 4.2, 31),
                    (-62 + k * 23 + u, 153 + v, 48),
                    (-34 + u, 153 + v, 58 + k * 17 + u),
                    (48, 153 + v, 61 + k * 17 + u),
                    (104 + k * 8, 154 + v, 53 + u),
                    (132 + k * 10, 178 + v, 23 + u),
                    (98, 223 + v, 17 + u - 17 * k),
                    (69, 241 + v, 26 + u - 19 * k),
                    lift(far, i, 4, j, 4.2, 9.4),
                ],
                1.43,
                n,
                far,
                shade="Braid",
            )
gate("Aux")
for j in range(2):
    for i in range(4):
        u = (i - 1.5) * 3.12
        v = (j - 0.5) * 3.32
        runmesh(
            "Auxiliary feed",
            [
                lift("PCIe AUX", i, 4, j, 4.2, 9.52),
                lift("PCIe AUX", i, 4, j, 4.2, 24),
                (138 + v, 41 - u, 41),
                (175 + v, 47 - u, 19),
                (186 + v, 82, -4 + u),
                (185 + v, 157, -5 + u),
                (173, 201 + v, -9 + u),
                (87, 241 + v, -11 + u),
                lift("AUX 8", i, 4, j, 4.2, 9.52),
            ],
            1.42,
            "PCIe AUX",
            "AUX 8",
        )
gate("Panel")
for k, n in enumerate(["P LED", "PWR SW", "HDD LED", "RESET"]):
    for i in range(2):
        a = P(n, (i - 0.5) * 2.54, 0, 8.34)
        x, y, z = a
        runmesh(
            "Panel pair",
            [
                a,
                (x, y, 24 + 3 * k),
                (x + 7, -155 - k * 2, 36 + i * 1.61),
                (156, -167 + k * 2, 30 + i * 1.78),
                (293, -165 + k * 2, 11 + i * 1.8),
                (321 + k * 1.8, -136, 10 + i * 1.78),
                (322 + k * 1.8, 187, 9 + i * 1.78),
                (332, 226 + k * 7 + i * 2, 5),
            ],
            0.69,
            n,
            None,
            shade=["Wire", "Fiber", "Wire", "Wire"][k] if i else ["Lid", "Braid", "Lava", "POM"][k],
        )
gate("Audio")
for j in range(2):
    for i in range(5):
        if (i, j) == (3, 1):
            continue
        end = (-75.85 + (i - 2) * 1.09, -149 + j * 1.36, 32)
        runmesh(
            "Audio lead",
            [
                P("HD AUDIO", (i - 2) * 2.54, (j - 0.5) * 2.54, 8.27),
                end,
                (-75.85 + (i - 2) * 0.8, -158 + j * 0.84, 38),
            ],
            0.56,
            "HD AUDIO",
            None,
        )
runmesh(
    "HD audio jacket",
    [
        (-75.85, -158, 38),
        (-71, -173, 34),
        (-32, -180, 25),
        (185, -183, 24),
        (313, -177, 25),
        (330, -63, 18),
        (332, 65, 8),
    ],
    2.37,
    None,
    None,
)
gate("USB A")
for i in [-1, 1]:
    runmesh(
        "SS pair",
        [
            P("USB 3.0", i * 4, 0, 13.52),
            P("USB 3.0", i * 4, 0, 29),
            (39 + i * 4, -157, 47),
            (66, -174, 45 + i * 3.31),
            (221, -174, 40 + i * 3.31),
            (324, -160, 35 + i * 3.3),
            (330, 18, 26 + i * 3.3),
            (333, 108 - i * 10, 9),
        ],
        2.71,
        "USB 3.0",
        None,
    )
gate("USB C")
runmesh(
    "Type E jacket",
    [P("USB-C", z=18), P("USB-C", z=36), (146, 20, 52), (188, 19, 22), (270, 36, 12), (332, 36, 5)],
    3.1,
    "USB-C",
    None,
)
gate("GPU")
for j in range(2):
    for i in range(6):
        u = (i - 2.5) * 2.91
        v = (j - 0.5) * 2.81
        runmesh(
            "GPU sleeve",
            [
                lift("GPU 16", i, 6, j, 3, 9.3),
                lift("GPU 16", i, 6, j, 3, 37),
                (23 + u, -57 + v, 170),
                (47 + u, -75 + v, 159),
                (132, -64 + v, 99 + u),
                (198, -28 + v, 65 + u),
                (210, 171 + v, 45 + u),
                (173, 235 + v, 44 + u),
                (87, 238 + v, 45 - u),
                lift("PCIe 16", i, 6, j, 3, 9.4),
            ],
            1.29,
            "GPU 16",
            "PCIe 16",
        )
gate("Chassis fans")
runmesh(
    "Top left PWM",
    [
        P("CASE 1", z=8.53),
        P("CASE 1", z=29),
        (98, 151, 86),
        (112, 150, 137),
        (125, 155, 147),
        (132, 168, 147),
    ],
    1.55,
    "CASE 1",
    None,
)
runmesh(
    "Top right PWM",
    [
        P("CASE 2", z=8.52),
        P("CASE 2", z=24),
        (-5, -166, 29),
        (118, -179, 33),
        (298, -180, 31),
        (318, 24, 49),
        (313, 133, 111),
        (297, 151, 145),
        (271, 156, 148),
        (257, 172, 148),
    ],
    1.6,
    "CASE 2",
    None,
)
gate("Lighting")
runmesh(
    "Unconnected legacy lighting",
    [tuple(rgb.matrix_world @ Vector((0, 0, 1))), (266, 6, 17), (315, 17, 21), (332, 167, 6)],
    1.69,
    None,
    None,
)
# Registry exported for independent mating checks.
b.context.view_layer.update()
json.dump(
    {
        n: {
            "part": m["socket"],
            "home": list(m.matrix_world.translation),
            "direction": list(m.matrix_world.to_3x3() @ Vector((0, 0, 1))),
        }
        for n, m in plugs.items()
    },
    open("logs/docks.json", "w"),
    indent=1,
)
