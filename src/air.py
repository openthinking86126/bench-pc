def rotor(a, n, R, H, blades, plastic, style="A"):
    hub = group(n, par=a)
    ratio = 0.34 if style == "A" else 0.32
    C(hub, (0, 0, 0), R * ratio, H * 0.88, plastic, 0.94, N=64)
    C(hub, (0, 0, 0.445 * H), R * ratio * 0.91, 0.67, plastic, 0.18, N=64)
    if style == "A":
        C(hub, (0, 0, 0.45 * H + 0.42), R * 0.125, 0.41, "Lid", 0.12, N=44)
        C(hub, (0, 0, 0.45 * H + 0.68), R * 0.052, 0.36, "Brass", 0.09, N=32)
        for i in range(9):
            C(
                hub,
                (R * 0.302 * cos(i * pi / 4.5), R * 0.302 * sin(i * pi / 4.5), 0.445 * H + 0.42),
                0.49,
                0.13,
                "Mask",
                0,
                N=10,
            )
    if style == "FE":
        C(hub, (0, 0, 0.45 * H + 0.32), R * 0.292, 0.42, "Smoke", 0.18, N=64)
        for f in [0.15, 0.21, 0.255]:
            ring(hub, 0, 0, 0.45 * H + 0.56, R * f, 0.072, "Mid")
    verts = []
    faces = []
    nx, ny = 12, 7
    for face in range(2):
        for i in range(nx + 1):
            t = i / nx
            for j in range(ny + 1):
                v = j / ny
                radius = R * (
                    ratio - 0.043 + t * (0.979 - ratio + 0.043) - 0.045 * t**5 * (2 * v - 1) ** 6
                )
                theta = rad(-35 * t**1.8 + (v - 0.5) * (360 / blades) * (1.23 - 0.55 * t))
                verts.append(
                    (
                        radius * cos(theta),
                        radius * sin(theta),
                        H * ((v - 0.5) * (0.7 - 0.32 * t) + 0.11 * sin(pi * v) - 0.10 + t * 0.065)
                        + (0.44 if face else -0.44),
                    )
                )
    stride = (nx + 1) * (ny + 1)
    for i in range(nx):
        for j in range(ny):
            u = i * (ny + 1) + j
            face = [u, u + ny + 1, u + ny + 2, u + 1]
            faces.extend([face[::-1], [v + stride for v in face]])
    border = (
        [i * (ny + 1) for i in range(nx)]
        + [nx * (ny + 1) + j for j in range(ny)]
        + [i * (ny + 1) + ny for i in range(nx, 0, -1)]
        + list(range(ny, 0, -1))
    )
    for u, v in zip(border, border[1:] + border[:1]):
        faces.append((u, v, v + stride, u + stride))
    me = D.meshes.new(n + " • twisted section")
    me.from_pydata(verts, [], faces)
    for f in list(me.polygons)[: nx * ny * 2]:
        f.use_smooth = True
    for j in range(blades):
        blade = obj("Airfoil", me, (0, 0, 0), hub, plastic, (0, 0, j * 360 / blades))
        if style == "A":
            for i in range(3):
                path = [
                    Vector(verts[stride + k * (ny + 1) + i + 1]) + Vector((0, 0, 0.07))
                    for k in range(7, 12)
                ]
                tube(blade, path, 0.107, "Pad", False)
    return hub


def noctua(a, n, half, h):
    R = half - 3.9
    pitch = 52.5 if half == 60 else 41.25
    ann(a, (0, 0, 0), R + 2.1, R, h - 0.4, "Sand", n=96)
    for side in [-1, 1]:
        ann(a, (0, 0, side * (h / 2 - 1.17)), half, R + 0.3, 2.29, "Sand", n=96, square=True)
        for j in range(2):
            ann(
                a,
                (0, 0, side * (h / 2 - 0.37 - j * 0.65)),
                R + 0.42,
                R - 0.09 - 0.22 * j,
                0.33,
                "Sand",
                n=96,
            )
        for j in range(4):
            k = group("Corner", par=a, r=(0, 0, 90 * j))
            prism(
                k,
                (half + 0.14, half + 0.14, side * (h / 2 - 0.34)),
                [(-23, 0), (-3, 0), (0, -3), (0, -23), (-5, -23), (-23, -5)],
                1.47,
                "Cocoa",
                0.36,
            )
            C(k, (pitch, pitch, side * (h / 2 + 0.35)), 3.58, 0.54, "Sand", 0.08, N=24)
            C(k, (pitch, pitch, side * (h / 2 + 0.69)), 2.19, 0.17, "Black", 0.06, N=24)
            if side == 1:
                ann(k, (pitch, pitch, 0), 3.68, 2.19, h - 4.68, "Sand", n=20)
                B(
                    k,
                    (R * 0.52, R * 0.51, -h / 2 + 1.45),
                    (R * 0.89, 4.1, 2.89),
                    "Sand",
                    0.37,
                    (0, 0, 45),
                )
    C(a, (0, 0, -h / 2 + 1), R * 0.3, 2, "Sand", 0.4)
    C(a, (0, 0, -h / 2 - 0.15), R * 0.28, 0.45, "Mask")
    text(a, (0, 1, -h / 2 - 0.44), "noctua", 4.51, "Snow", (0, 180, 0))
    text(
        a,
        (0, -4, -h / 2 - 0.44),
        "NF-A12x25" if half == 60 else "NF-A9x14",
        2.55,
        "Badge",
        (0, 180, 0),
    )
    rotor(a, n, R - 0.48, h * 0.77, 9, "Cocoa")
