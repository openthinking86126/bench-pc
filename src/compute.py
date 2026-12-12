collection("01 | Intel Core Ultra 9 285K • LGA1851")
base = group("Socket", (12, 68.5, 0), board)
poly(base, 0, 0, 1.38, cham(54, 72, 4), 2.72, "Satin", 0.41)
B(base, (0, 0, 2.98), (41, 48.7, 1.58), "Socket")
B(base, (0, 0, 3.92), (11, 22, 0.44), "Deep")
array(
    base,
    "Center islands",
    [(x * 2.21, y * 2.17, 4.26, 1.37, 1.87, 0.42) for x in range(-2, 3) for y in range(-4, 5)],
    "Tin",
)
grid1851 = [
    (x * 0.844, y * 0.82, 4.088, 0.41, 0.53, 0.66, 24 if y > 0 else -24)
    for x in range(-21, 21)
    for y in range(-26, 26)
    if not (-6 <= x <= 6 and -12 <= y <= 12) and not (x in (-21, 20) and y in [-26, -25, 24, 25])
]
assert len(grid1851) == 1851
array(base, "LGA1851 contact field", grid1851, "Satin")
for s in [-1, 1]:
    for t in [-1, 1]:
        torx(base, s * 19.3, 31 * t, 2.71, 3.48)
        B(base, (s * 19.52, 16 * t, 4.46), (1.33, 13.86, 2.67), "Socket", 0.21)
    B(base, (0, s * 23.32, 4.79), (38, 1.57, 2.18), "Socket", 0.17)
    C(base, (14.95, s * 22.59, 4.71), 0.64, 2.12, "Ivory", 0.08, N=18, n="Orientation tab")
poly(base, -21, -25, 2.81, [(0, 0), (4.3, 0), (0, 4.3)], 0.17, "Marker")
chip = group("Processor", (0, 0, 4.44), base)
outline = [(-18.75, -22.5), (14.12, -22.5)]
outline.extend(
    [(14.95 + 0.83 * cos(rad(a)), -22.5 + 0.83 * sin(rad(a))) for a in range(165, -1, -15)]
)
outline.extend([(18.75, -22.5), (18.75, 22.5), (15.78, 22.5)])
outline.extend(
    [(14.95 + 0.83 * cos(rad(a)), 22.5 - 0.83 * sin(rad(a))) for a in range(15, 181, 15)]
)
outline.append((-18.75, 22.5))
poly(chip, 0, 0, 0.565, outline, 1.13, "Jade", 0.044, "37.5 x 45 • two registration notches")
array(chip, "Package lands", [(x, y, -0.026, 0.57, 0.56, 0.089) for x, y, *_ in grid1851], "Gold")
side = [
    (-13.52, -20.84),
    (13.83, -20.84),
    (15.76, -18.91),
    (15.76, -9),
    (18.25, -6.3),
    (18.25, 6.3),
    (15.76, 9),
    (15.76, 18.36),
    (13.52, 20.84),
    (-13.52, 20.84),
    (-15.76, 18.36),
    (-15.76, 9),
    (-18.25, 6.3),
    (-18.25, -6.3),
    (-15.76, -9),
    (-15.76, -18.85),
]
poly(chip, 0, 0, 1.86, side, 1.52, "Satin", 0.51, "Stepped IHS")
poly(chip, 0, 0, 2.87, cham(26.9, 40.4, 1.91), 0.72, "Lid", 0.21, "Contact face")
poly(chip, -18.28, -22, 1.21, [(0, 0), (1.99, 0), (0, 1.99)], 0.15, "Gold")
line(chip, [(-11, -17), (-11, -14), (-8, -17)], 3.275, 0.071, "Smoke", True)
for s in [-1, 1]:
    for j in range(6):
        B(chip, (17.4 * s, -16 + j * 1.09, 1.31), (1.21, 0.61, 0.37), "Tin", 0.1)
for x, y, label, h in [
    (0, 10.5, "INTEL  CORE  ULTRA  9", 2.07),
    (-7.14, 7.2, "285K", 2.33),
    (-5.75, 4.2, "SRQD5", 1.68),
    (-5.9, 1.17, "LGA1851", 1.57),
]:
    tag(chip, x, y, 3.29, label, h, "Mid")
array(
    chip,
    "Laser blocks",
    [
        (-9.8 + i * 0.29, -3 + j * 0.29, 3.283, 0.245, 0.247, 0.07)
        for i in range(26)
        for j in range(8)
        if rng.random() > 0.46
    ],
    "Smoke",
)
# Hinge at the bottom, lever pivot at the top. The two die-cut ears bear on the lower ledges.
frame = group("Retainer", (0, -32, 6.39), base)
for s in [-1, 1]:
    poly(
        frame,
        0,
        32,
        0,
        [
            (s * x, y)
            for x, y in [
                (15, -22),
                (19, -26),
                (23.4, -22),
                (23.4, 22),
                (18.95, 26),
                (15, 22),
                (15, 12),
                (18.82, 8.1),
                (18.82, 5),
                (14, 3.3),
                (14, -3.3),
                (18.82, -5),
                (18.82, -8.1),
                (15, -12),
            ]
        ],
        1.52,
        "Nickel",
        0.28,
    )
    B(frame, (0, 32 + s * 23.87, 0.07), (34.46, 6.36, 1.56), "Nickel", 0.47)
    B(frame, (s * 11.7, 32 + s * 28, 0), (5.1, 9.8, 1.41), "Satin", 0.32)
    C(base, (s * 10, -32, 6.25), 1.96, 10.11, "Satin", 0.15, (0, 90, 0))
    B(frame, (s * 22, 32, 0.84), (1.36, 40.7, 0.69), "Lid", 0.21)
B(frame, (0, 62.39, 0), (9.8, 6.2, 1.43), "Satin")
tag(frame, 0, 7.84, 1, "LGA1851", 1.89, "Smoke")
lever = group("Load lever", (26.08, 32, 6.62), base)
tube(
    lever,
    [
        (-38, 0, 0),
        (-31, 0, 0),
        (-27, -2, 0),
        (-19, -2, 0),
        (-16, 0, 0),
        (-3, 0, 0),
        (0, -3, 0),
        (0, -57, 0),
        (1, -65, 0),
        (-2, -69, 0),
        (-9, -63, 0),
    ],
    0.94,
    "Nickel",
    False,
)
B(base, (25.25, -18, 7.93), (4.8, 2.1, 2.3), "Lid", 0.61)
cap = group("Socket cap", (0, 32, 3.21), frame)
B(cap, (0, 0, 0), (40, 46.55, 1.95), "Jet", 0.85)
for i in [-1, 1]:
    B(cap, (i * 17, 0, 1), (1.32, 42, 1.35), "Mid")
tag(cap, 0, 4, 1.08, "LGA1851", 4.42, "Badge")
tag(cap, 0, -4, 1.08, "SAVE THIS COVER", 2, "Badge")
collection("02 | Kingston FURY Beast DDR5 • KF560C30BBK2-64")
for i, x in enumerate([66.4, 76.1, 85.8, 95.5]):
    n = ["A1", "A2", "B1", "B2"][i]
    f = group("DIMM_" + n, (x, 68, 0), board)
    B(f, (0, 0, 1.31), (6.58, 139.05, 2.52), "Jet", 0.17)
    for s in [-1, 1]:
        B(f, (s * 2.14, 0, 4.41), (2.27, 136.2, 7.91), "Socket" if i % 2 == 0 else "Mid", 0.14)
        B(f, (s * 2.58, 0, 7.47), (1.31, 132.7, 2.42), "Jet", 0.12)
        array(
            f,
            "DDR5 spring row",
            [
                (s * 0.878, yy + j * 0.9, 4.68, 0.23, 0.39, 4.73)
                for yy, k in [(-65.2, 73), (2.34, 71)]
                for j in range(k)
            ],
            "Brass",
        )
        latch = group(n + " catch " + str(s), (0, s * 68.61, 4), f)
        prism(
            latch,
            (0, 0, 0),
            [
                (s * x1, y)
                for x1, y in [
                    (-1, -2),
                    (2.5, -2),
                    (4.51, 7.4),
                    (2.61, 10),
                    (-2.25, 10),
                    (-3.38, 7.64),
                    (-1.32, 6.2),
                ]
            ],
            6.18,
            "Mid",
            0.45,
            (90, 0, 90),
        )
        C(latch, (0, 0, 1), 1.21, 6.86, "Smoke", 0.16, (0, 90, 0))
        for j in range(3):
            B(latch, (0, s * (j * 1.38 - 0.94), 10.09), (5.58, 0.67, 0.43), "Smoke", 0.11)
    B(f, (0, 1.19, 5.4), (2.1, 1.13, 5.54), "Satin", 0.12, n=n + " offset key")
    tag(board, x - 2, 140.8, 0.12, "DIMM_" + n, 1.37)
    if i % 2 == 0:
        continue
    stick = group("DIMM" + str(i // 2), (x, 68, 2.75), board)
    m = group("Kingston face", par=stick, r=(90, 0, 90))
    p = [
        (-66.675, 0),
        (0.42, 0),
        (0.42, 5.88),
        (1.96, 5.88),
        (1.96, 0),
        (66.675, 0),
        (66.675, 6.6),
        (65.5, 6.6),
        (65.5, 9.5),
        (66.675, 9.5),
        (66.675, 30.5),
        (-66.675, 30.5),
        (-66.675, 9.5),
        (-65.5, 9.5),
        (-65.5, 6.6),
        (-66.675, 6.6),
    ]
    poly(m, 0, 0, 0, p, 1.36, "Jet", 0.071, "DIMM PCB")
    for s in [-1, 1]:
        array(
            m,
            "DDR5 edge",
            [
                (yy + j * 0.9, 2.15, s * 0.712, 0.69, 4.15, 0.117)
                for yy, k in [(-65.2, 73), (2.34, 71)]
                for j in range(k)
            ],
            "Gold",
        )
        for j in range(8):
            B(m, (-54 + j * 15.4, 16, s * 1.21), (12, 13, 1.09), "Onyx", 0.24)
        poly(
            m,
            0,
            0,
            2.34 * s,
            [
                (-64, 5),
                (-5, 5),
                (-2, 7),
                (7, 7),
                (10, 5),
                (63, 5),
                (64, 21),
                (66, 26),
                (66, 31),
                (60, 31),
                (59, 34.9),
                (49, 34.9),
                (51, 29),
                (48, 29),
                (46, 34.9),
                (-10, 34.9),
                (-11, 31),
                (-25, 31),
                (-24, 34.9),
                (-59, 34.9),
                (-60, 31),
                (-65, 31),
                (-65, 24),
                (-63, 21),
            ],
            1.48,
            "Socket",
            0,
            "Asymmetric spreader",
        )
        array(
            m,
            "Vented ridge",
            [(7 + j * 5.1, 26, s * 3.11, 2.63, 6.33, 0.2, -16) for j in range(6)],
            "Jet",
        )
        bar(m, (-24, 6), (4, 27), s * 3.16, 1.74, 0.285, "Smoke")
        for j in range(2):
            bar(
                m,
                (6 + j * 8, 10.5 + j * 1.6),
                (58 - j * 2, 10.5 + j * 1.6),
                s * 3.137,
                0.84,
                0.33,
                "Edge",
            )
    tag(m, -37.5, 26.78, 3.17, "K I N G S T O N", 2.61, "Tin")
    label = tag(m, -37.4, 20.12, 3.17, "FURY", 11.78, "Ivory")
    label.data.shear = 0.3
    label = tag(m, 23.88, 17.05, 3.16, "BEAST", 6.65, "Tin")
    label.data.shear = 0.29
    tag(m, 54.9, 31.57, 3.15, "DDR5", 2.63)
    B(m, (0, 29.79, 0), (125.8, 2.73, 3.37), "Jet")
    B(m, (27.4, 20, -3.165), (54.88, 12.9, 0.22), "Ivory", 0.09)
    text(m, (27.4, 20, -3.32), "KF560C30BBK2-64", 2.6, "Jet", (0, 180, 0))
collection("03 | Samsung 990 PRO • Q-Slide")
B(board, (-36, -9.7, 4.5), (109, 21.3, 5.84), "Edge", 0.42)
loadmodule("ssd")
slide = group("Q-Slide", (-11.7, -9.7, 8.25), board)
B(slide, (5, 0, 0.81), (9.6, 14, 2.5), "Mid", 0.46)
C(slide, (0, 0, 0.07), 1.93, 1.94, "Satin", 0.3, N=20)
B(slide, (0.69, 0, 1.37), (6.6, 6.35, 1.1), "POM", 0.3)
tag(slide, 4.37, 0, 2.14, "<>", 4.74, "Tin")
shield = group("M2 armor", (-32.8, -9.7, 10.09), board)
B(shield, (-9, 0, 0.644), (78, 17.4, 1.32), "Smoke", 0.42)
poly(shield, 0, 0, 7.17, cham(121.5, 23.34, 1.64), 12.11, "Onyx", 0.7, "M.2 Q-Release")
for y in [-9, 9]:
    B(shield, (0, y, 13.18), (119, 1.14, 1.41), "Mid", 0.29)
for j in range(5):
    B(shield, (0, 0, 2.58 + j * 1.92), (121.74, 24.3, 0.85), "Edge", 0.14)
tag(shield, 7.1, 0, 13.32, "H E R O", 11.84, "Badge")
for i in range(4):
    bar(shield, (-51 + i * 5, -8), (-35 + i * 5, 8), 13.41, 1.7, 0.21, "Mid")
q = group("Q-Release", (29, -9.7, 14), board)
B(q, (0, 0, 3.8), (8, 22, 10.13), "Satin", 0.61)
tag(q, 0, 0, 8.96, ">", 7.9, "Onyx")
C(q, (1, 0, -1.61), 1.71, 25.5, "Smoke", 0.13, (90, 0, 0))
collection("04 | Noctua NH-U12A • dual NF-A12x25 PWM")
cooler = group("Cooler", (12, 68.5, 7.88), board)
B(cooler, (0, 0, -0.08), (28, 32, 0.31), "Smoke", 0.14, n="Thermal interface")
B(cooler, (0, 0, 4.4), (44.1, 42.58, 8.82), "Nickel", 1.71)
for s in [-1, 1]:
    B(board, (12, 68.5 + s * 39, 6.28), (85.1, 9, 3.12), "Satin", 1.24)
    for x in [-39, 39]:
        C(board, (x + 12, 68.5 + s * 39, 3.6), 3.49, 7.31, "Jet", 0.2, N=20)
        screw(board, (x + 12, 68.5 + s * 39, 7.95), 2.83)
    C(cooler, (0, 37 * s, 7.42), 2.1, 15, "Satin", 0.26)
    B(cooler, (0, 26 * s, 6), (12, 28, 2.17), "Nickel")
    for j in range(6):
        ring(cooler, 0, 37 * s, 3 + j * 1.8, 3, 0.59, "Smoke")
    screw(cooler, (0, 37 * s, 14.89), 3.25)
for j in range(7):
    x = -21 + j * 6.79
    y = [33, 49, 24, 43, 29, 51, 32][j]
    pipe = tube(
        cooler,
        [
            (x, -y, 156.7),
            (x, -y, 40),
            (x, -y + 4, 22),
            (j * 5 - 15, -12, 7),
            (j * 5 - 15, 12, 7),
            (x, y - 4, 22),
            (x, y, 40),
            (x, y, 156.7),
        ],
        3,
        "Nickel",
    )
    for s in [-1, 1]:
        C(cooler, (x, s * y, 154.74), 3.11, 4.3, "Nickel", 0.42, N=24)
        C(cooler, (x, s * y, 157.23), 2.44, 1.32, "Satin", 0.4, N=24)
array(
    cooler,
    "NH-U12A • aluminum fins",
    [(-1, 0, 34 + j * 2.31, 61.5, 124.8, 0.53) for j in range(51)],
    "Lid",
)
poly(cooler, -1, 0, 151.87, cham(61.73, 125, 3.7), 1.51, "Lid", 0.36)
tag(cooler, -1, 0, 152.69, "noctua", 7.26, "Smoke", 90)
for i, s in enumerate([-1, 1]):
    fan = group("Tower blower " + str(i), (-1 + s * 43.67, 0, 92.32), cooler, (90, 0, 90))
    noctua(fan, "Tower motor " + str(i), 60, 25)
    for k in [-1, 1]:
        tube(
            cooler,
            [
                (-1 + 53 * s, 53 * k, 40),
                (-1 + 54 * s, 61 * k, 40),
                (-1 + 30 * s, 63 * k, 40),
                (-1 + 17 * s, 63 * k, 64),
                (-1 + 21 * s, 63 * k, 93),
                (-1 + 17 * s, 63 * k, 119),
                (-1 + 29 * s, 63 * k, 144),
                (-1 + 54 * s, 61 * k, 144),
                (-1 + 53 * s, 53 * k, 144),
            ],
            0.61,
            "Satin",
            False,
        )
