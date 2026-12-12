B(gpu, (0, -12, 61.1), (241, 23, 99), "Jet", 1)
array(gpu, "Graphite fins", [(x, -12, 61.1, 1, 24, 98) for x in range(-118, 119, 2)], "Mid")
# Broad exposed side edge and recessed power connector.
for s in [-1, 1]:
    B(gpu, (s * 119, -11.28, 61.05), (6, 26.45, 108), "Ti", 2.2)
    B(gpu, (0, -11.28, 61.55 + s * 51.7), (236, 26.48, 3.3), "Ti", 1.43)
B(gpu, (0, -11.3, 115.14), (178, 24, 0.49), "Mask", 0.18)
text(gpu, (-38, -11.4, 115.46), "GEFORCE RTX", 11.24, "Lid")
for j in [0, 1]:
    face = group("Flow-through face", (0, 2.06 if j else -24.6, 61), gpu, (-90 if j else 90, 0, 0))
    q = 1 if j else -1
    B(face, (0, 0, 0), (237, 101, 1.25), "Jet", 0.54)
    for s in [-1, 1]:
        B(face, (0, s * 50.5, 1.26), (238, 5.52, 3.4), "Ti", 1.22)
        B(face, (s * 119, 0, 1.24), (5.8, 101, 3.31), "Ti", 1.39)
        # Opposite diagonal spines, channel cut into one edge.
        B(face, (0, 0, 1.61 + 0.09 * s), (128, 8.9, 3.51), "Ti", 1.4, (0, 0, s * 51))
    for k in range(2):
        x = (1 if k else -1) * 63
        B(face, (x, 0, 0.76), (105, 96, 0.7), "Mask", 0.25)
    if j:
        array(
            face,
            "Backplate grooves",
            [(-66, y, 1.18, 85, 0.44, 0.28) for y in range(-42, 43, 3)],
            "Mid",
        )
        text(face, (-65, 0, 1.49), "RTX 4070", 12.7, "Nickel", (0, 0, 0))
    else:
        array(
            face,
            "Exhaust fins",
            [(62, y, 1.42, 96, 0.85, 0.83) for y in range(-45, 46, 2)],
            "Smoke",
        )
    C(face, (q * 63, 0, 1.45), 47.5, 1.13, "Black", 0.3, N=96)
    ann(face, (q * 63, 0, 2.07), 47.52, 44.91, 1.96, "Smoke", n=96)
    ann(face, (q * 63, 0, 3.13), 47.62, 46.72, 0.57, "Ti", n=96)
    rotor(
        group("Axial motor", (q * 63, 0, 2.19), face), "FE " + str(j), 44.26, 3.3, 7, "Socket", "FE"
    )
bracket = group("2-slot I/O", (-122.1, -11.5, 60), gpu, (90, 0, -90))
B(bracket, (0, 0, 0), (34.9, 119, 1.21), "Smoke")
for j in range(4):
    B(bracket, (9, -39 + j * 21, 0.79), (6, 16, 1.69), "Jet")
    B(bracket, (9, -39 + j * 21, 1.71), (3.23, 12, 0.43), "Black")
array(
    bracket,
    "Bracket vents",
    [(-7, k, 0.72, 16, 2.56, 0.39, -19) for k in range(-47, 50, 5)],
    "Black",
)
