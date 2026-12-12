collection("05 | InWin 303C • black • open side")
case = group("Chassis")
B(case, (105.5, 46, -31.6), (482.7, 479.8, 4.82), "Onyx", 1.43, n="Cable side")
B(case, (105.5, -192, 73.5), (482.8, 4, 214.8), "Onyx", 1.23, n="Lower intake")
B(case, (105.5, 284, 73.5), (482.82, 3.94, 214.89), "Jet", 1.22, n="Roof")
B(case, (343, 46, 73.5), (8, 475.73, 214.7), "Onyx", 2.2, n="303C steel front")
B(case, (-33, 163.8, 54), (201, 1.85, 171), "Socket", 0.66, n="PSU shelf")
B(case, (279, 163.8, 52), (118, 1.87, 161), "Socket", 0.64, n="Cable return")
B(case, (143.8, 163.8, 131.5), (152.3, 1.82, 15.7), "Socket", 0.48, n="Bridge")
# Motherboard tray sections leave real openings for the looms.
B(case, (-2, 1, -12.8), (262, 320, 2.85), "Mid", 0.57)
B(case, (267, 0, -12.61), (144, 310, 2.66), "Socket", 0.57)
for y in [-140, -47, 52, 142]:
    B(case, (162, y, -12.73), (67, 20.74, 2.73), "Mid", 0.52)
for x, y in holes:
    C(case, (x, y, -6.52), 3.22, 9.81, "Brass", 0.21, N=6)
    C(case, (x, y, -1.61), 1.51, 0.13, "Deep", 0.04, N=16)
    a = group("Anchor" + str(holes.index((x, y))), (x, y, 0.21), board)
    screw(a, (0, 0, 0), 3.04, "Smoke")
    C(a, (0, 0, -2.15), 1.61, 4.48, "Satin", 0.12, N=16)
for x in [-130, 334]:
    B(case, (x, 45, 172), (11.6, 472, 11.27), "Jet", 1)
    for y in [-160, 140, 269]:
        C(case, (x, y, 178), 3.32, 4.36, "Smoke", 0.41, N=20)
        C(case, (x, y, 180.35), 1.56, 0.56, "Deep")
for x in [-99, 311]:
    B(case, (x, -204, 73.4), (42.4, 19.92, 214), "Onyx", 3)
    B(case, (x, -214.3, 73.4), (39, 2, 209), "Black", 0.7)
# Seven slot backs and honeycomb air paths.
B(case, (-133, 71, 102), (4.4, 175, 120), "Jet")
B(case, (-133, 222, 73), (4.42, 119, 206), "Onyx")
for j in range(7):
    y = -24.35 - j * 20.34
    B(case, (-133.24, y, 72), (4.82, 19.8, 166.3), "Socket", 0.58)
    array(case, "PCI vent", [(-130.71, y, zz, 0.64, 13, 2.39) for zz in range(4, 147, 6)], "Jet")
    C(case, (-129.7, y, 150), 2.64, 1.67, "Satin", 0.21, (0, 90, 0), 16)
for j in range(2):
    B(case, (235, 76 - j * 151, -7), (71, 116, 8.6), "Jet", 2.1)
    B(case, (235, 76 - j * 151, -2.4), (56, 89, 1.01), "Onyx", 0.43)
    for y in [27, 125]:
        torx(case, 235, y - j * 151, -2.68)


def meshgrill(a, n, x, y, z, w, h, r):
    g = group(n, (x, y, z), a, r)
    bars = []
    for row in range(h):
        for col1 in range(w):
            u = (col1 - (w - 1) / 2) * 12.48 + (row % 2) * 6.24
            v = (row - (h - 1) / 2) * 10.81
            for i in range(3):
                ang = rad(i * 60)
                bars.append(
                    (
                        u + 6.24 * cos(ang),
                        v + 6.24 * sin(ang),
                        i * 0.044,
                        7.32,
                        1.28,
                        0.99,
                        90 + 60 * i,
                    )
                )
    array(g, "Honeycomb", bars, "Smoke")


meshgrill(case, "Upper exhaust", 91, 222, 135, 32, 10, (0, 0, 0))
meshgrill(case, "Rear grille", -130.18, 68, 104, 9, 10, (90, 0, 90))
meshgrill(case, "Floor grille", 70, -189.21, 83, 30, 10, (-90, 0, 0))
for y in [164, 280]:
    B(case, (92, y, 135.2), (418, 9, 3.4), "Mid", 0.5)
for x in [-110, 10, 130, 250, 296]:
    B(case, (x, 222, 136.02), (5, 112, 3.7), "Jet", 0.48)
# Front face looks toward +X. Local X runs toward the far side panel.
panel = group("303C I/O", (347, 260, 0), case, (0, 90, 0))
B(panel, (0, -126, 0.1), (23.62, 272, 1.39), "Deep", 0.68)
B(panel, (0, -80, 1.11), (18.81, 85, 0.82), "Smoke", 0.31)
tag(panel, 0, -80, 1.59, "IN WIN", 15.2, "Deep", -90)
for y in [-143, -165]:
    B(panel, (0, y, 1.23), (11.5, 18, 0.97), "Nickel")
    B(panel, (0, y, 1.81), (8.6, 15, 0.59), "Deep")
    B(panel, (2.22, y, 2.19), (2.03, 12, 0.59), "Blue")
    array(
        panel,
        "USB fingers",
        [(0.99, y + j * 2.64 - 4, 2.21, 0.72, 1.19, 0.29) for j in range(4)],
        "Gilt",
    )
for y in [-186, -205]:
    ann(panel, (0, y, 1.78), 5.22, 2.82, 2.3, "Satin", n=28)
    C(panel, (0, y, 1.19), 2.77, 0.97, "Jet")
B(panel, (0, -224, 1.13), (5.65, 13.86, 0.88), "Nickel")
B(panel, (0, -224, 1.59), (3.94, 11.69, 0.47), "Black")
B(panel, (0, -224, 1.96), (1.05, 8.23, 0.43), "Mid")
tag(panel, 0, -242, 0.91, "SS 20", 3.39, "Badge")
B(panel, (0, 0, 1.21), (20.51, 20.65, 1.79), "Mid", 0.94)
button = group("Button", (0, 0, 2.46), panel)
B(button, (0, 0, 0), (17.6, 17.66, 1.9), "Jet", 0.7)
line(
    button,
    [(3.31 * cos(rad(i)), 3.31 * sin(rad(i))) for i in range(128, 414, 6)],
    0.987,
    0.41,
    "Power",
)
B(button, (0, 2.6, 1.01), (0.88, 4.43, 0.34), "Power")
B(panel, (0, -19.9, 1.37), (9.52, 4.19, 1.6), "POM", 0.4)
for x in [-9.9, 9.9]:
    B(panel, (x, 0, 2.21), (0.64, 16.2, 0.35), "Power")
B(case, (334, 139, 2), (9, 267, 26), "PCB matte", 0.7, n="303C internal I/O board")
collection("06 | Corsair RM1000x 2024 • Type 4")
supply = group("Supply", (-51, 222, 51))
B(supply, (0, 0, 0), (160, 86, 150), "Onyx", 3.6, n="RM1000x • 160 mm")
B(supply, (0, 0, 75.52), (149, 77, 1.38), "Jet", 0.63)
tag(supply, -9, 6, 76.29, "RM1000x", 16.1, "Ivory")
tag(supply, -9, -10, 76.31, "C O R S A I R", 6.79, "Badge")
for s in [-1, 1]:
    for t in [-1, 1]:
        torx(supply, s * 70, t * 34, 76.29, 2.41)
B(supply, (-80, 0, 0), (1.22, 79, 145), "Jet")
B(supply, (-81, -4, 41), (3.27, 23, 29), "Black", 0.71)
for z in (33, 41, 49):
    B(supply, (-83, -5, z), (1.51, 7.44, 1.45), "Nickel")
B(supply, (-81.32, 23, 41), (4.05, 17, 26), "Mid")
C(supply, (-82, 20, -51), 9, 6.2, "Socket", 0.5, (0, 90, 0))
# A 140 mm fan, triangular grille and faceplate.
h = group("PSU grille", (0, 43.41, 0), supply, (-90, 0, 0))
C(h, (0, 0, 0), 68, 1.3, "Deep", 0.3, N=80)
rotor(group("PSU bearing", (0, 0, 2.61), h), "PSU motor", 65, 3.56, 9, "Mid", "PSU")
for s in [-1, 1]:
    bars = []
    for j in range(-17, 18):
        x = j * 4
        half = math.sqrt(max(0, 68**2 - x * x))
        if half > 0:
            bars.append((x * 0.5, s * x * 0.866, 5 + s * 0.06, half * 2, 0.83, 0.65, -30 * s))
    array(h, "Diagonal web", bars, "Mid")
array(
    h,
    "Cross web",
    [(0, i, 5.31, 2 * math.sqrt(68**2 - i * i), 0.77, 0.68) for i in range(-64, 65, 5)],
    "Mid",
)
C(h, (0, 0, 5.7), 15, 1.7, "Jet")
tag(h, 0, 0, 6.61, "CORSAIR", 4)
psface = group("Modular face", (80, 0, 0), supply, (0, 90, 0))
for x, y, name1, num, kind, ang, pt in [
    (-48, 16, "PSU_18", 9, "MB18", 0, 4.2),
    (-16, 16, "PSU_10", 5, "MB10", 0, 4.2),
    (6, 16, "PSU_16", 6, "GPU", 0, 3),
]:
    power(psface, name1, (x, y, 0), num, kind, ang, pt)
for i in range(6):
    power(
        psface,
        "PSU_CPU_PCIe_" + str(i + 1),
        (24 + (i % 3) * 19, 21 - (i // 3) * 23, 0),
        4,
        "EPS",
        -90,
    )
for i in range(5):
    power(psface, "PATA_" + str(i + 1), (-62 + i * 15, -4.7, 0), 3, "SATA", 180)
for x, y, t in [
    (-34, 31, "MOTHERBOARD"),
    (6, 31, "12V-2x6"),
    (41, 35, "CPU / PCIe"),
    (-32, -18, "SATA / PATA"),
    (3, -31, "USE ONLY GENUINE CORSAIR TYPE 4 CABLE SETS"),
]:
    tag(psface, x, y, 0.12, t, 3.06 if y > -30 else 2.27, "Tin")
collection("08 | GeForce RTX 4070 Founders Edition")
gpu = group("Graphics", (-7, -30.5, 4.42))
# 82 contacts on each side, a true 11-contact first bank and a dividing cut.
prism(
    gpu,
    (0, 0, 0),
    [
        (-118, 9),
        (-71, 9),
        (-71, 0),
        (-59.63, 0),
        (-59.63, 8),
        (-57.36, 8),
        (-57.36, 0),
        (14, 0),
        (14, 9),
        (18, 9),
        (18, 5.9),
        (24, 5.9),
        (24, 14),
        (117, 14),
        (117, 109),
        (-118, 109),
    ],
    1.61,
    "PCB matte",
    0.12,
    (90, 0, 0),
    "PCIe edge and hook",
)
for s in [-1, 1]:
    array(
        gpu,
        "PCIe x16 fingers",
        [(-70 + j, s * 0.835, 3.64, 0.68, 0.103, 6.46) for j in range(84) if j not in [11, 12]],
        "Gold",
    )
loadmodule("fe")
power(gpu, "GPU_16", (29, -11.4, 115.35), 6, "GPU", 0, 3.0)
for j in range(4):
    array(
        bracket,
        "Display pins",
        [(9, -39 + j * 21 - 5 + i * 1.1, 1.99, 0.82, 0.56, 0.36) for i in range(10)],
        "Brass",
    )
collection("09 | Noctua NF-A12x25 PWM • top exhaust")
for i in range(2):
    a = group("Roof " + str(i), (83 + i * 122, 222, 153.88), r=(0, 0, 0))
    noctua(a, "Exhaust " + str(i), 60, 25)
    for x in [-52.5, 52.5]:
        for y in [-52.5, 52.5]:
            screw(a, (x, y, 13.42), 3.45, "Smoke")
