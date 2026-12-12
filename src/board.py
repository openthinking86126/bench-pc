"""ROG Maximus Z890 Hero. Coordinates in millimeters from the board center."""

collection("00 | ASUS ROG Maximus Z890 Hero • ATX")
board = group("Motherboard")
pcb = poly(board, 0, 0, -0.8, cham(244, 305, 2.38), 1.6, "PCB matte", 0.16, "Z890 • ATX")
holes = [
    (-89, 146.1),
    (68.8, 146.1),
    (115.7, 146.1),
    (-111.8, -11.43),
    (45.8, -11.43),
    (115.7, -11.43),
    (-111.8, -136.45),
    (45.8, -136.45),
    (115.7, -136.45),
]
for x, y in holes:
    ann(board, (x, y, 0.054), 3.53, 1.99, 0.13, "Tin", n=24)
    C(board, (x, y, 0.023), 1.9, 0.11, "Deep", 0, N=20)
    for j in range(8):
        C(
            board,
            (x + 3 * cos(j * pi / 4), y + 3 * sin(j * pi / 4), 0.14),
            0.248,
            0.1,
            "Gilt",
            0,
            N=8,
        )
# A separate backplate leaves a rectangular socket access opening.
for x, y, w, h in [(-72, 73, 96, 136), (84, 73, 57, 134), (0, -66, 226, 141)]:
    poly(board, x, y, -3.08, cham(w, h, 6.7), 2.88, "POM", 0.6, "Rear armor")
B(board, (12, 68, -3.17), (63, 84, 3.22), "Vanadium", 1)
for j in range(14):
    bar(board, (-106, -91 + j * 3), (-5, -5 + j * 3), -4.71, 0.81, 0.3, "Edge")
text(board, (49, -73, -4.65), "MAXIMUS", 11, "Smoke", (180, 0, 0))
# Dense passives, traces and plated joints in exposed strips.
rng = random.Random(1851)
wraps = []
chips = []
lands = []
occupied = []
for x, y, n, rows, step in [
    (-35, 31, 6, 39, 1.89),
    (-29, 30, 3, 39, 1.87),
    (44, 27, 6, 45, 1.78),
    (51, 22, 6, 54, 1.86),
    (103, 11, 4, 67, 1.84),
    (79, -20, 15, 5, 1.85),
    (-20, 24, 27, 3, 1.96),
    (-17, 106, 33, 3, 1.83),
    (-115, -150, 24, 7, 1.75),
    (-67, -138, 94, 3, 1.8),
    (-104, -24, 13, 4, 1.87),
    (37, -32, 33, 6, 1.7),
    (60, -7, 18, 4, 1.64),
    (92, 105, 6, 9, 1.75),
    (27, 86, 4, 8, 1.7),
]:
    for i in range(n):
        for j in range(rows):
            if rng.random() < 0.31:
                continue
            u = x + i * step
            v = y + j * 1.65
            if any((u - t) ** 2 + (v - r) ** 2 < 19 for t, r in holes):
                continue
            if -84 < u < -66 and v < -139:
                continue
            if any(abs(u - a) < 1.43 and abs(v - b) < 0.76 for a, b in occupied):
                continue
            occupied.append((u, v))
            if rng.random() < 0.31:
                lands.append((u, v, 0.12, 0.4, 0.41, 0.18))
                continue
            wraps.extend([(u + q * 0.47, v, 0.239, 0.36, 0.59, 0.41) for q in [-1, 1]])
            chips.append((u, v, 0.3, 0.71, 0.56, 0.496))
array(board, "SMD tin ends", wraps, "Tin")
array(board, "0402 banks", chips, "Smoke")
array(board, "Via field", lands, "Brass")
for j in range(40):
    line(
        board,
        [
            (33, 35 + j * 1.41),
            (39 + j * 0.39, 35 + j * 1.41),
            (53 + j * 0.19, 48 + j * 1.22),
            (72, 48 + j * 1.22),
        ],
        0.059,
        0.081,
        "Varnish",
    )
    line(
        board,
        [(-71 + j * 0.58, -31), (-71 + j * 0.58, 5), (-39 + j * 0.58, 37), (-39 + j * 0.58, 51)],
        0.043,
        0.076,
        "Varnish",
    )
for i in range(23):
    tag(board, 39.72, 28 + i * 3.37, 0.089, ("C", "R", "U")[i % 3] + str(174 + i), 0.91, "Tin")
for x, y in [(-98, -143), (-90, -143), (56, -10), (98, -7), (-53, -138), (99, 128)]:
    ic(board, x, y, 5.51, 5.48, "")


def caps(x, y, k, dx, dy):
    for i in range(k):
        u = x + i * dx
        v = y + i * dy
        C(board, (u, v, 3.51), 3.07, 7.05, "Onyx", 0.31, N=24)
        C(board, (u, v, 7.08), 2.81, 0.24, "Edge", 0.07, N=24)
        tag(board, u, v + 0.5, 7.26, "5K", 1.56, "Mid")
        tag(board, u, v - 1, 7.26, "560", 1.19, "Mid")


caps(-17.6, 48, 8, 0, 7.06)
caps(-24.8, 55, 7, 0, 7.06)
caps(-17, 113, 8, 7.22, 0)
caps(105, 51, 5, 0, 8.95)
caps(105, 105, 3, 0, 7.12)
caps(53, -16, 2, 7.6, 0)
# Rear I/O stack and faceted parallel VRM sinks.
io_group = group("IO armor", par=board)
start_io = len(list(col.objects))
poly(board, -78, 73, 11.71, cham(33, 116, 3.6), 23.41, "Onyx", 0.8)
for k in range(11):
    B(board, (-57 + 2.33 * k, 72, 16.3), (1.58, 104, 32.4), "Jet", 0.25)
poly(
    board,
    0,
    0,
    21.7,
    [(-130, 0), (-66, 0), (-50, 16), (-50, 131), (-79, 161), (-130, 161)],
    43.3,
    "Onyx",
    0.72,
    "Polymo lighting housing",
)
poly(
    board,
    0,
    0,
    43.63,
    [(-129, 2), (-66, 2), (-54, 14), (-54, 126), (-87, 159), (-129, 159)],
    0.86,
    "Deep",
    0.25,
    "Black glass",
)
B(board, (-119, 80, 44.25), (19.5, 154, 0.44), "Onyx", 0.21)
tag(board, -119, 81, 44.52, "M A X I M U S", 12, "Smoke", -90)
line(
    board,
    [(-109, 16), (-109, 137), (-100, 137), (-62, 99), (-62, 16), (-109, 16)],
    44.33,
    0.49,
    "Red",
)
tag(board, -65, 49, 44.41, "REPUBLIC OF GAMERS", 3.01, "Rouge", 90)
# Three angular wordmark glyphs, built as separate raised pieces.
logo = group("ROG light guide", (-86, 77, 44.38), board, (0, 0, -90))
for j, path in enumerate(
    [
        [(-12, -13), (-12, 13), (12, 13), (12, 0), (5, -4), (-3, -4), (11, -13)],
        [(9, -13), (-12, -13), (-12, 13), (12, 13), (12, -11)],
        [(10, 9), (7, 13), (-12, 13), (-12, -13), (12, -13), (12, 0), (0, 0)],
    ]
):
    for l, (p, q) in enumerate(zip(path, path[1:])):
        bar(
            logo,
            (p[0] + (j - 1) * 31, p[1]),
            (q[0] + (j - 1) * 31, q[1]),
            0.13 + l * 0.032,
            4.05,
            0.24,
            "Violet" if l % 2 else "Logo",
            "Light pipe",
        )
for k in range(3):
    sink = group(
        "VRM spine " + str(k),
        [(12, 133, 0), (-46, 69, 0), (13, 11.2, 0)][k],
        board,
        (0, 0, 90 if k == 1 else 0),
    )
    length = [98, 104, 95][k]
    wid = [22, 12, 16][k]
    height = [32, 29, 24][k]
    B(sink, (0, 0, height * 0.5), (length, wid, height), "Jet", 0.56)
    for j in range(7):
        B(sink, (0, 0, height - 13 + j * 2), (length + 0.3, wid + 1.62, 0.86), "Edge", 0.2)
    for i in range(6):
        x = -length * 0.5 + i * length / 6 + 4
        poly(
            sink,
            x,
            0,
            height + 1,
            [(0, -wid / 2), (length / 6 - 2, -wid / 2), (length / 6 - 10, wid / 2), (-8, wid / 2)],
            2.28,
            "Mid" if i % 2 else "Onyx",
            0.3,
        )
for j in range(3):
    bar(board, (-31 + j * 22, 143), (-16 + j * 22, 123), 34.43, 2, 1.34, "Edge")
# Rear connector silhouettes and internal tongues.
io = group("Rear shield", (-130, 78, 21), board, (90, 0, -90))
B(io, (0, 0, 0.2), (159, 43, 1.25), "Socket", 0.34)
for x, name1 in [
    (-69, "CLR CMOS"),
    (-56, "BIOS"),
    (-41, "HDMI"),
    (-24, "2.5G"),
    (-6, "5G"),
    (13, "USB"),
    (31, "USB"),
    (48, "WiFi"),
    (65, "AUDIO"),
]:
    tag(io, x, 17, 1, name1, 2.3, "Tin")
    if x < -52:
        B(io, (x, 0, 1.17), (10, 9, 2.36), "POM", 0.64)
        C(io, (x, 0, 2.39), 2.56, 0.43, "Satin")
    elif x == -41:
        B(io, (x, 0, 1.3), (13, 5, 1.64), "Deep")
    elif x == 65:
        for v in [-7, 6]:
            ann(io, (x, v, 2.3), 4, 2.4, 3.55, "Brass", n=24)
    elif x == 48:
        for v in [-8, 4]:
            C(io, (x, v, 1.44), 3.44, 1.8, "Jet")
    else:
        for j in range(4 if x == 13 else 3):
            y = -13 + j * 7.25
            B(io, (x, y, 1.15), (14, 6, 1.56), "Satin", 0.3)
            B(io, (x, y, 1.99), (13, 5.2, 0.43), "Black")
            B(io, (x, y, 2.21), (11, 1.45, 0.42), "Red" if x != 13 else "Blue")
        if x < 0:
            B(io, (x, 9, 2.58), (13.94, 11.4, 2.2), "Jet")
for piece in list(col.objects)[start_io:]:
    if piece.parent == board:
        piece.parent = io_group
# Q-Code module, status LEDs and start switches.
B(board, (102.1, 146.6, 4.17), (15.6, 10.89, 8.11), "Socket")
for x in [98.58, 105.54]:
    for y in [-3.56, 0, 3.56]:
        B(board, (x, 146.6 + y, 8.32), (4.53, 0.58, 0.22), "Smoke", 0.07)
    for u in [-1, 1]:
        for v in [-1, 1]:
            B(board, (x + u * 2.52, 146.6 + v * 1.82, 8.32), (0.6, 2.92, 0.19), "Smoke", 0.05)
for j in range(4):
    B(board, (96 + j * 3.57, 139, 1.26), (2.28, 1.37, 2.5), "Badge")
    tag(board, 96 + j * 3.57, 134, 0.12, ["CPU", "DRAM", "VGA", "BOOT"][j], 1.16, "Tin", 90)
for y, r, label in [(121, 6.51, "START"), (107.6, 4.98, "FLEX")]:
    C(board, (115.1, y, 4.6), r, 9.1, "Satin")
    C(board, (115.1, y, 9.27), r - 0.68, 0.64, "Ivory" if y == 121 else "Jet")
    tag(board, 115.1, y, 9.67, label, 2.72, "Socket" if y == 121 else "Ivory")
# Header locations use the manual's page 18 orientation.
power(board, "CPU_12V_1", (-69.4, 146.87, 0), 4, "EPS")
power(board, "CPU_12V_2", (-48.1, 146.87, 0), 4, "EPS")
power(board, "ATX_PWR", (116, 75.3, 0), 12, "ATX", -90)
power(board, "PCIE_8PIN_PWR", (116, 39.5, 0), 4, "PCIE", -90)
for i, n in enumerate(["CPU_FAN", "CPU_OPT", "AIO_PUMP", "CHA_FAN1"]):
    head(board, n, 56.4 + i * 10.88, 149.52, 4, 1, 2.54, kind="PWM")
    tag(board, 56.4 + i * 10.88, 145.56, 0.1, n, 1.4)
for i, n in enumerate(["CHA_FAN2", "CHA_FAN3", "CHA_FAN4", "W_PUMP+"]):
    x = [-3.2, 8.11, 19.6, 88.3][i]
    head(board, n, x, -148.55, 4, 1, 2.54, angle=180, kind="PWM")
    tag(board, x, -144.67, 0.12, n, 1.48)
for x, y, k in [(118.4, 133.6, 90), (-29.4, -148, 0), (-15.21, -148, 0)]:
    n = "ADD_GEN2_" + str([118.4, -29.4, -15.21].index(x) + 1)
    head(board, n, x, y, 4, 1, 2.54, [(2, 0)], k, "ARGB")
    tag(board, x - 0.22, y + 3.6, 0.11, "5V", 1.23)
usbc(board, "U20G_C9", 116, 21.14)
usbc(board, "U10G_C4", 116, 5.17)
for y, label in [(21.14, "U20G_C9"), (5.17, "U10G_C4")]:
    tag(board, 111.01, y, 0.08, label, 1.68, "Tin", 90)
head(board, "U5G_E34", 36.78, -146.93, 10, 2, 2, [(9, 1)], kind="USB3")
head(board, "U5G_E12", 116.3, -32.8, 10, 2, 2, [(9, 1)], -90, "USB3")
head(board, "F_PANEL", 113.4, -146.61, 5, 2, 2.54, [(4, 1)])
head(board, "F_AUDIO", -75.85, -147.84, 5, 2, 2.54, [(3, 1)])
for i in range(2):
    head(board, ["USB_E12", "USB_E34"][i], 57.2 + i * 15.6, -147.2, 5, 2, 2.54, [(4, 1)])
for x, n in [
    (-75.85, "F_AUDIO"),
    (36.78, "U5G_E34"),
    (57.2, "USB_E12"),
    (72.8, "USB_E34"),
    (113.4, "F_PANEL"),
]:
    tag(board, x, -141.6, 0.1, n, 1.81)
head(board, "T_SENSOR", 95.8, -146.8, 2, 1, 2.54)
head(board, "TB_HEADER", -43.9, -147.83, 7, 2, 2)
head(board, "CPU_OV", -72, -141.9, 3, 1, 2)
B(board, (-59, -147.4, 1.47), (12, 5.7, 3), "Tin")
B(board, (-59, -147.4, 3.43), (6, 2.9, 1.22), "Black")
B(board, (102.3, -146.9, 1.2), (5.7, 5.7, 2.35), "Tin")
C(board, (102.3, -146.9, 2.8), 1.86, 1.13, "Socket")
for y in [-60.4, -77.65]:
    sata(board, 117.9, y)
B(board, (115, -93.7, 4.3), (16.3, 12.4, 8.6), "Jet")
B(board, (123.27, -93.7, 4.3), (0.67, 10.7, 6.4), "Satin")
tag(board, 115, -93.7, 8.68, "SLIMSAS", 1.88)


# Six keyed M.2 sockets, including five beneath the large removable armor.
def M2slot(x, y, left=True, z=0):
    f = group("M.2 key M", (x, y, z), board, (0, 0, 0 if left else 180))
    B(f, (1.4, 0, 1.55), (5.2, 22.42, 3.07), "Socket")
    B(f, (-0.6, 0, 4.08), (1.32, 22.05, 3.07), "Jet")
    B(f, (1.29, 0, 5.72), (4.93, 22.42, 0.86), "Mid")
    B(f, (1.49, 6.7, 4.09), (3.14, 0.78, 2.41), "Badge", 0.13, n="M-key divider")
    for s in (-1, 1):
        B(f, (1.3, 10.56 * s, 4.16), (4.94, 0.85, 2.65), "POM")
    array(
        f,
        "M.2 springs",
        [(1.87, 9.53 - j * 0.5, 3.16, 3.11, 0.28, 0.36) for j in range(39) if j not in (5, 6, 7)],
        "Gilt",
    )
    array(
        f,
        "M.2 tails",
        [(4.21, 9.53 - j * 0.5, 0.52, 1.13, 0.31, 0.42) for j in range(39) if j not in (5, 6, 7)],
        "Tin",
    )


for i, (x, y, s) in enumerate(
    [
        (-91.7, -9.7, 1),
        (-80, -47.9, 1),
        (2, -70, -1),
        (2, -93, -1),
        (15.7, -90, 1),
        (34.45, -115.6, 1),
    ]
):
    M2slot(x, y, s > 0, 4.2 if not i else 0)
    for l in [42, 60, 80]:
        u = x + l * s
        C(board, (u, y, 1.09), 2.24, 2.15, "Satin", 0.15, N=12)
        C(board, (u, y, 2.25), 1.13, 0.37, "Deep", 0.09, N=12)
    if i:
        B(board, (x + s * 80, y, 3.29), (5.33, 4.03, 2.44), "Smoke", 0.8)
C(board, (-95, -80, 3.48), 11.7, 6.9, "Socket")
C(board, (-95, -80, 7), 10, 1.62, "Nickel")
tag(board, -95, -80, 7.9, "CR2032", 2.47, "Smoke")
B(board, (94, -61, 3), (25, 26, 5.94), "Deep")
tag(board, 94, -61, 6.1, "Z890", 4.2)
arm = group("Lower M2 shield", par=board)
B(arm, (-1, -69, 11.62), (216, 62, 7.9), "Onyx", 1)
poly(arm, 0, 0, 16.13, [(-105, -98), (-35, -98), (24, -39), (-105, -39)], 1.68, "Jet", 0.41)
poly(arm, 0, 0, 16.19, [(-32, -98), (107, -98), (107, -39), (27, -39)], 1.64, "Mid", 0.32)
# Cut lines and a layered, angled ROG eye on the large heat spreader.
for i in range(3):
    line(
        arm,
        [(44 + i * 29, -40), (0 + i * 16, -81), (8 + i * 23, -98)],
        17.1 + i * 0.062,
        0.44 + 0.24 * i,
        "Tin",
    )
poly(
    arm,
    0,
    0,
    17.71,
    [
        (24, -82),
        (67, -58),
        (105, -44),
        (73, -59),
        (43, -79),
        (79, -91),
        (95, -67),
        (60, -77),
        (102, -59),
        (84, -96),
        (64, -96),
    ],
    0.24,
    "Satin",
)
poly(arm, 0, 0, 17.31, [(-45, -54), (-26, -72), (-10, -86), (-34, -74)], 0.32, "Smoke")
tag(arm, -76, -49, 17.1, "REPUBLIC OF GAMERS", 2.65, "Badge")
array(
    arm,
    "Radial engraving",
    [
        (x, y, 17.083, 0.42, 1.37, 0.1, (x - 56) * 0.54)
        for x in range(31, 105, 4)
        for y in range(-95, -42, 5)
    ],
    "Jet",
)
poly(
    arm,
    0,
    0,
    11.1,
    [
        (-109, -124),
        (-98, -124),
        (-98, -119),
        (-51, -119),
        (-34, -104),
        (119, -104),
        (119, -127),
        (38, -127),
        (29, -121),
        (-47, -121),
        (-52, -126),
        (-109, -126),
    ],
    6.14,
    "Mid",
    0.37,
)
B(arm, (-114, -76, 9.26), (13.72, 104, 18.52), "Onyx", 0.77)
tag(arm, -114, -76, 18.61, "S U P R E M E F X", 7.12, "Smoke", -90)
for x, y, h in [(-101, -51, 17), (101, -51, 17), (115, -116, 14.2), (-101, -120, 14.2)]:
    torx(arm, x, y, h)


# The short and full-length expansion slots have separate banks of spring contacts.
def expansion(n, x, y, length, main):
    f = group(n, (x, y, 0), board)
    B(f, (0, 0, 2.18), (length, 7.4, 4.33), "Socket", 0.35)
    for s in [-1, 1]:
        B(f, (0, s * 2.25, 7.9), (length, 2.56, 7.8), "Jet", 0.22)
        B(f, (s * (length / 2 - 0.63), 0, 8.12), (1.21, 7.42, 7.46), "POM", 0.17)
        if main:
            B(f, (0, s * 4.1, 7.11), (length, 0.89, 9.72), "Nickel", 0.16)
            B(f, (0, s * 3.31, 11.95), (length, 2.4, 0.53), "Lid", 0.18)
            for j in range(5):
                B(f, (-35 + j * 17.5, s * 4.27, 12.24), (9, 0.53, 0.17), "Mid", 0.04)
        array(
            f,
            "PCIe contact bank",
            [
                (i - length / 2 + 3, s * 0.956, 8.15, 0.48, 0.22, 5.68)
                for i in range(84 if length > 45 else 20)
                if i not in (11, 12)
            ],
            "Brass",
        )
    B(
        f,
        (-length / 2 + 14.48, 0, 8.15),
        (1.54, 2.18, 7.69),
        "Ivory" if main else "POM",
        0.11,
        n="PCIe bridge",
    )
    if length > 45:
        lock = group("Q-Release Slim" if main else "Secondary lock", (length / 2 + 3, 0, 5), f)
        poly(
            lock,
            2,
            0,
            3.13,
            [(-5, -3), (2, -5.6), (11, -5.6), (11, 5.6), (2, 5.6), (-5, 3)],
            5.7,
            "Mid",
            0.55,
        )
        B(lock, (5, 0, 6.52), (11, 4.56, 1.56), "Jet")
        for i in range(3):
            B(lock, (5 + i * 1.5, 0, 7.4), (0.63, 4, 0.43), "Edge")


expansion("PCIEX16(G5)", -35, -30.5, 90, True)
expansion("PCIEX1(G4)", -67.7, -112.1, 25, False)
expansion("PCIEX16(G4)", -35, -132.8, 90, False)
tag(board, -58, -24.1, 0.14, "PCIEX16(G5)", 1.91)
