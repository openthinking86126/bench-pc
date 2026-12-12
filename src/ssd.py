ssd = group("Drive", (-91.7, -9.7, 8.28), board)
a = group("990 PRO • label side", par=ssd, r=(0, 0, 180))
edge = [(0, -10), (-4.55, -10), (-4.55, -11), (-80, -11), (-80, -2.12)]
edge += [(-80 + 2.12 * cos(rad(k)), 2.12 * sin(rad(k))) for k in range(-78, 90, 12)]
edge.extend(
    [
        (-80, 2.12),
        (-80, 11),
        (-4.55, 11),
        (-4.55, 10),
        (0, 10),
        (0, -6.12),
        (-3.52, -6.12),
        (-3.52, -7.25),
        (0, -7.25),
    ]
)
prism(a, (0, 0, 0), edge, 0.86, "Jet", 0.1, n="M-key and half-round notch")
for s in [-1, 1]:
    array(
        a,
        "M-key fingers",
        [
            (-1.86, -9.53 + j * 0.5, s * 0.471, 3.64, 0.34, 0.101)
            for j in range(39)
            if j not in [5, 6, 7]
        ],
        "Gold",
    )
    C(a, (-77, s * 9.37, 0.45), 0.92, 0.12, "Brass", 0.03, N=12)
    array(
        a,
        "Passives",
        [(-71 + i * 1.94, s * 9.53, 0.65, 0.72, 1.14, 0.52) for i in range(33) if (i + s) % 5],
        "Satin",
    )
prism(
    a,
    (-80, 0, 0.49),
    [(2.91 * cos(rad(k)), 2.91 * sin(rad(k))) for k in range(-90, 91, 10)]
    + [(2.14 * cos(rad(k)), 2.14 * sin(rad(k))) for k in range(90, -91, -10)],
    0.12,
    "Gold",
)
for x in [-65, -45, -25, -11]:
    B(a, (x, 0, 0.99), (16 if x < -12 else 9, 14, 0.97), "Black", 0.28)
B(a, (-41.25, 0, 1.54), (69.25, 16, 0.25), "Mask", 0.09)
for x, y, l, s, m in [
    (-67, 5.11, "V-NAND SSD", 2.27, "Chalk"),
    (-71.01, 1.63, "990", 4.41, "Snow"),
    (-62.62, 1.63, "PRO", 4, "Red"),
    (-65, -2.4, "PCIe 4.0 NVMe M.2 SSD", 1.55, "Nickel"),
    (-68, -5.67, "MZ-V9P2T0BW", 1.32, "Badge"),
    (-47, -5.03, "2TB", 2.57, "Snow"),
    (-15, 5.2, "SAMSUNG", 2.35, "Snow"),
]:
    text(a, (x, y, 1.71), l, s, m)
B(a, (-60, -0.5, 1.73), (29, 0.21, 0.08), "Red", 0.01)
