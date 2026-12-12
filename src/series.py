"""Five shots per film. Each shot has a target object, local witness point and two camera poses."""

names = [
    "Intel Core Ultra 9 285K",
    "Kingston FURY Beast DDR5",
    "Samsung 990 PRO 2 TB",
    "Noctua NH-U12A",
    "ROG Maximus Z890 Hero",
    "Corsair RM1000x",
    "InWin 303C front I/O",
    "GeForce RTX 4070 FE",
    "Noctua NF-A12x25 PWM",
    "InWin 303C",
]
hits = [
    [11.3, 15.34, 17.91],
    [11.2, 11.47, 17.3, 17.61],
    [2.3, 6.87, 10.78, 14.81, 18.98],
    [10.67, 15.28, 18.98],
    [6.94, 8.34, 9.41, 10.84, 15.22, 18.19, 19.16],
    [3.55, 6.33, 7.32, 10.72, 13.74, 15.29, 19.09],
    [2.1, 3.21, 7.51, 11.26, 15.19],
    [10.91, 11.21, 15.03, 19.09],
    [7.12, 11.16, 15.23, 19.21],
    [2, 2.37, 3.4],
]
covers = [
    (35, 238),
    (44, 221),
    (225, 349),
    (135, 356),
    (128, 349),
    (63, 412),
    (221, 139),
    (41, 258),
    (136, 422),
    (437, 74),
]
# Label, body, socket tag, tracking point, view from start to end. The camera tracks object space.
shots = []


def shot(kicker, title, body, target, xyz, pose, end, side=1, offset=(0, 0, 0)):
    shots.append(
        dict(
            kicker=kicker,
            title=title,
            body=body,
            target=target,
            xyz=xyz,
            a=pose,
            b=end,
            side=side,
            offset=offset,
        )
    )


shot(
    "LGA1851",
    "Core Ultra 9 285K",
    "The small triangle marks pin 1.",
    "Processor",
    (-17.6, -21.1, 1.3),
    (133, -17, 65),
    (123, 7, 74),
    1,
    (15, 20, 0),
)
shot(
    "ALIGNMENT",
    "Two notches",
    "Match the cutouts to the tabs along the socket edges.",
    "Processor",
    (15, 22.35, 0.75),
    (69, 140, 48),
    (58, 184, 45),
    -1,
    (-4, -3, -6),
)
shot(
    "1,851 CONTACTS",
    "Lower it flat",
    "Keep the chip level above the contact field.",
    "Processor",
    (12, -9, 3.3),
    (165, 34, 27),
    (123, 13, 39),
    1,
    (-11, 7, -4),
)
shot(
    "RETENTION",
    "Load plate",
    "The plate folds over the edges of the metal lid.",
    "Socket",
    (-20, 0, 7),
    (204, 123, 44),
    (174, 155, 53),
    -1,
    (17, 0, 9),
)
shot(
    "LOCK",
    "Socket lever",
    "The lever locks down and the protective cap lifts away.",
    "Socket",
    (26, -20, 7),
    (171, -9, 51),
    (155, 5, 74),
    1,
    (-20, 19, 1),
)
shot(
    "KF560C30BBK2-64",
    "FURY Beast",
    "Two 32 GB modules make up this 64 GB kit.",
    "DIMM1",
    (3.3, -37, 21),
    (239, 69, 11),
    (223, 102, 12),
    1,
    (0, 30, -2),
)
shot(
    "ASUS • TWO DIMMS",
    "A2 and B2",
    "Use the second and fourth slots from the CPU.",
    "Motherboard",
    (76.1, 69.19, 7.92),
    (275, 20, 68),
    (295, 4, 81),
    -1,
    (4, 0, 0),
)
shot(
    "DDR5 • KEY",
    "Offset notch",
    "The gap in the gold edge fits over a small rib in A2.",
    "DIMM0",
    (0.4, 1.19, 3.1),
    (63, 76, 13),
    (59, 102, 18),
    1,
    (0, 0, -4),
)
shot(
    "RETENTION",
    "End catches",
    "Both ends of the first stick are now held in place.",
    "Motherboard",
    (76.1, 136.6, 13.8),
    (85, 156, 30),
    (72, 111, 25),
    -1,
    (5, -7, 3),
)
shot(
    "DIMM_B2",
    "Second module",
    "The last slot takes the second stick. Watch both catches.",
    "DIMM1",
    (2.8, 0, 14),
    (263, 104, 31),
    (249, 73, 34),
    1,
    (0, 0, 3),
)
shot(
    "M.2_1",
    "Q-Release",
    "Open the latch before lifting the top heatsink.",
    "Q-Release",
    (0, 0, 8.7),
    (146, 21, 38),
    (122, 37, 49),
    1,
    (-14, 0, 5),
)
shot(
    "2280 • 80 MM",
    "Q-Slide",
    "The movable stop lines up with the end of the 80 mm drive.",
    "Q-Slide",
    (3, 2, 1.94),
    (102, 8, 61),
    (93, -12, 73),
    -1,
    (-6, 0, 0),
)
shot(
    "M KEY",
    "990 PRO",
    "The short group of gold contacts sits on one side of the gap.",
    "Drive",
    (3.4, 6.69, 0.45),
    (116, 180, 45),
    (146, 164, 52),
    1,
    (22, -4, 5),
)
shot(
    "M.2_1",
    "Lower the tail",
    "The half-round cutout meets the stop. No SATA cable is needed.",
    "Drive",
    (79.15, 2.3, 0.64),
    (143, 152, 25),
    (115, 183, 53),
    -1,
    (-15, -1, -3),
)
shot(
    "THERMAL PAD",
    "HERO cover",
    "The heatsink slides back in and the latch closes.",
    "M2 armor",
    (46, 0, 13),
    (239, 16, 25),
    (211, 0, 53),
    1,
    (-41, 0, 1),
)
shot(
    "LGA1851 • MOUNT",
    "Cold plate",
    "The flat base sits against the thermal compound.",
    "Cooler",
    (0, -10, 0),
    (201, -29, -28),
    (235, 34, -14),
    -1,
    (0, 0, 14),
)
shot(
    "NH-U12A",
    "Seven heatpipes",
    "The pipes run from the base through the aluminum fins.",
    "Cooler",
    (14, 41, 152),
    (352, 32, 47),
    (358, 63, 36),
    1,
    (-11, -37, -42),
)
shot(
    "158 MM TOWER",
    "Two fans",
    "The tower lands between the memory and rear ports.",
    "Cooler",
    (30, -26, 75),
    (498, 95, 18),
    (489, 46, 39),
    -1,
    (-28, 22, -18),
)
shot(
    "CPU_FAN",
    "First PWM lead",
    "The grooves on the plug straddle the guide on the header.",
    "FAN 1",
    (2, 0, 5),
    (71, 161, 27),
    (59, 184, 42),
    1,
    (-2, 0, -5),
)
shot(
    "CPU_OPT",
    "Second PWM lead",
    "The second fan uses the adjacent four-pin header.",
    "FAN 2",
    (1, 0, 5),
    (77, 219, 32),
    (69, 182, 53),
    -1,
    (-6, 0, -3),
)
shot(
    "ASUS • ATX",
    "Z890 Hero",
    "This 305 by 244 mm board carries four memory slots.",
    "Motherboard",
    (-89, 70, 44),
    (804, 13, 61),
    (807, -9, 78),
    1,
    (88, -67, 0),
)
shot(
    "INWIN 303C",
    "Standoffs",
    "The mounting holes line up with brass posts in the case.",
    "Motherboard",
    (115.7, -11.43, 0.14),
    (605, 45, 26),
    (514, 12, 58),
    -1,
    (-69, 20, -22),
)
shot(
    "ATX TRAY",
    "Nine screws",
    "A screw at each mounting point holds the board above the tray.",
    "Motherboard",
    (115.7, -136.45, 0.41),
    (108, 25, 35),
    (81, 5, 67),
    1,
    (-10, 8, 7),
)
shot(
    "F_AUDIO",
    "Front audio",
    "The blocked hole on the plug lines up with the missing pin.",
    "F_AUDIO",
    (2.54, 1.27, 5.6),
    (66, 35, 28),
    (57, 10, 43),
    -1,
    (-1, -1, 4),
)
shot(
    "F_PANEL • TOP ROW",
    "Power and LED",
    "Power LED goes on the left, positive first. The switch goes beside it.",
    "F_PANEL",
    (-3.81, 1.27, 5.72),
    (62, 3, 42),
    (57, -4, 57),
    1,
    (3, 0, 3),
)
shot(
    "ATX 3.1 • 1,000 W",
    "RM1000x",
    "The power supply occupies the upper chamber.",
    "Supply",
    (0, 0, 76),
    (407, 31, 37),
    (376, 11, 54),
    -1,
    (0, 0, -34),
)
shot(
    "TYPE 4 • PSU END",
    "18 plus 10",
    "Both parts of the motherboard cable go into the marked pair.",
    "MB 18",
    (0, 0, 2),
    (174, 110, 25),
    (159, 84, 18),
    1,
    (0, 7, -14),
)
shot(
    "CPU / PCIe • PSU END",
    "CPU cable pair",
    "Two separate EPS leads run from the supply to the board.",
    "EPS B",
    (0, 0, 4),
    (143, 101, 20),
    (140, 83, 11),
    -1,
    (4, 0, 0),
)
shot(
    "CPU_12V_1 + 2",
    "Two EPS plugs",
    "The split 4+4 plugs seat next to each other above the CPU.",
    "CPU_12V_2",
    (0, 3, 10),
    (125, 70, 51),
    (105, 94, 57),
    1,
    (-11, 0, 7),
)
shot(
    "ATX_PWR",
    "24-pin feed",
    "The spring clip faces the ridge on the outside edge.",
    "ATX 24",
    (0, 6, 3),
    (143, 119, 38),
    (127, 84, 25),
    -1,
    (-3, 0, -3),
)
shot(
    "F_PANEL • LOWER ROW",
    "Drive LED and reset",
    "Put the positive LED lead on pin 1. Leave the last pin free.",
    "F_PANEL",
    (-3.81, -1.27, 6.5),
    (55, 14, 35),
    (51, -11, 61),
    1,
    (3, 0, 2),
)
shot(
    "U5G_E34 • 19 PINS",
    "Front USB-A",
    "A blank corner and a guide rib set the orientation.",
    "U5G_E34",
    (9, 1, 6.6),
    (82, -33, 31),
    (85, 5, 49),
    -1,
    (-8, 0, 5),
)
shot(
    "U20G_C9 • TYPE E",
    "Front USB-C",
    "The keyed shell fits the upper of the two front USB-C headers.",
    "USB-C",
    (1, -2, 7),
    (81, 67, 32),
    (83, 51, 53),
    1,
    (-1, -4, -4),
)
shot(
    "PCIE_8PIN_PWR",
    "Auxiliary power",
    "This board connector supports extra power for front USB-C charging.",
    "PCIe AUX",
    (1, 6, 5),
    (81, 130, 38),
    (76, 99, 31),
    -1,
    (0, 0, -4),
)
shot(
    "12V RGB • FOUR HOLES",
    "Leave it unplugged",
    "The case lighting lead does not match the board’s 5V addressable headers.",
    "12V RGB unplugged",
    (0, 0, 12.34),
    (78, 10, 47),
    (53, -20, 72),
    1,
    (0, 0, -1),
)
shot(
    "FOUNDERS EDITION",
    "GeForce RTX 4070",
    "The silver frame separates the fan from the exhaust fins.",
    "Graphics",
    (-64, -31, 65),
    (435, 6, 23),
    (424, -15, 14),
    1,
    (63, 15, 2),
)
shot(
    "PCIEX16(G5)",
    "Short bank first",
    "The short contact bank faces the rear bracket. The notch clears the rib.",
    "Graphics",
    (-58.5, 0, 3),
    (143, 15, 26),
    (106, -11, 12),
    -1,
    (1, 0, -8),
)
shot(
    "Q-RELEASE SLIM",
    "Slot latch",
    "The end hook settles into the catch on the reinforced slot.",
    "Motherboard",
    (18, -30.5, 11),
    (112, 93, 22),
    (118, 108, 31),
    1,
    (7, -3, 6),
)
shot(
    "RM1000x • GPU LEAD",
    "Native GPU cable",
    "One end goes into the dedicated 12V-2x6 socket on the supply.",
    "PCIe 16",
    (0, 0, 5),
    (114, 110, 21),
    (98, 86, 11),
    -1,
    (2, 0, 1),
)
shot(
    "GPU • 12 + 4",
    "Card power",
    "The four smaller contacts sit beside the two larger rows.",
    "GPU_16",
    (0, -4.6, 6),
    (114, 13, 29),
    (128, -13, 44),
    1,
    (0, 2, 11),
)
shot(
    "NOCTUA • 120 MM",
    "NF-A12x25 PWM",
    "Nine curved blades sit inside the square frame.",
    "Roof 0",
    (0, 0, 6),
    (272, 31, 53),
    (258, -25, 66),
    -1,
    (0, 0, 0),
)
shot(
    "303C • UPPER VENT",
    "First exhaust fan",
    "The support struts face the honeycomb vent.",
    "Roof 0",
    (52, -52, 13),
    (417, 52, 43),
    (362, 18, 55),
    1,
    (-36, 42, 0),
)
shot(
    "SECOND EXHAUST",
    "Side by side",
    "The second frame lines up with the next set of holes.",
    "Roof 1",
    (-52, -52, 13),
    (492, -30, 51),
    (522, -2, 68),
    -1,
    (-14, 44, -12),
)
shot(
    "CHA_FAN1",
    "Top header",
    "The first case fan connects beside the pump header.",
    "CASE 1",
    (1, 0, 4),
    (76, 84, 42),
    (75, 63, 39),
    1,
    (0, -1, -4),
)
shot(
    "CHA_FAN2",
    "Lower header",
    "An extension brings the second PWM lead to the bottom edge.",
    "CASE 2",
    (1, 0, 5),
    (84, 19, 32),
    (80, -1, 51),
    -1,
    (0, 0, -5),
)
shot(
    "INWIN 303C",
    "Power switch",
    "The button sits above the vertical front ports.",
    "Button",
    (0, 0, 1),
    (127, 79, 9),
    (103, 95, 2),
    1,
    (0, -13, 0),
)
shot(
    "CPU_FAN + CPU_OPT",
    "Twin tower fans",
    "Two separate PWM leads serve the fans on the same heatsink.",
    "Cooler",
    (52, 0, 92),
    (343, 97, 11),
    (375, 70, 28),
    -1,
    (-15, 0, 5),
)
shot(
    "CHA_FAN1 + 2",
    "Air moves out",
    "Both case fans turn against the upper grille.",
    "Roof 1",
    (0, 0, 5),
    (505, 19, 52),
    (528, -4, 62),
    1,
    (-61, 2, 0),
)
shot(
    "FRONT I/O",
    "Along the bottom",
    "Audio, USB and the case controls each have their own header.",
    "F_PANEL",
    (0, 0, 7),
    (441, 11, 42),
    (457, -13, 63),
    -1,
    (-98, 9, 7),
)
shot(
    "OPEN SIDE • ATX",
    "The complete build",
    "The covers are back on. The glass stays off for one last look.",
    "Motherboard",
    (108, 26, 9),
    (1195, 33, 58),
    (1144, 10, 77),
    1,
    (-11, 11, 38),
)
assert len(shots) == 50


# Shot numbers in these tables are one-based.
def frameview(j, a, b, d=None, target=None):
    s = shots[j - 1]
    s.update(a=a, b=b)
    if d:
        s.update(offset=d)
    if target:
        s.update(target=target[0], xyz=target[1])


frameview(1, (149, -10, 62), (139, 5, 74))
frameview(2, (73, 125, 27), (67, 149, 35), (-3, -3, -8))
frameview(3, (159, 132, 33), (140, 177, 43))
frameview(4, (196, -23, 49), (172, 5, 54))
frameview(5, (151, 21, 61), (154, 6, 81))
frameview(6, (261, 69, 12), (258, 92, 17), (0, 37, 0))
frameview(7, (329, 21, 64), (318, 8, 83))
frameview(8, (65, 84, 7), (58, 91, 11), (0, 0, -2))
frameview(10, (283, 121, 26), (273, 81, 35))
frameview(11, (144, 25, 46), (141, 6, 69))
frameview(13, (125, 189, 64), (122, 173, 74), (16, -3, 1))
frameview(14, (121, 17, 49), (124, 9, 64), (-7, 1, -4))
frameview(15, (258, 17, 33), (250, 5, 57), (-42, 0, 0))
frameview(16, (225, -34, -16), (264, 2, -3), (0, 0, 19))
frameview(17, (385, 46, 55), (439, 74, 33))
frameview(18, (556, 75, 24), (482, 38, 45))
frameview(19, (62, 127, 26), (65, 158, 34), (0, 0, -3))
frameview(20, (73, 193, 32), (70, 163, 47), (-3, 0, -5))
frameview(21, (930, 14, 72), (905, 2, 86))
frameview(22, (687, 47, 33), (663, 13, 57))
frameview(23, (115, 10, 32), (84, 1, 45))
frameview(24, (64, 17, 17), (57, 40, 28), (0, 0, 2))
frameview(25, (59, 11, 26), (55, -19, 42), (3, 0, 3))
frameview(26, (459, 33, 39), (409, 8, 56))
frameview(27, (187, 117, 17), (159, 107, 12), (4, 0, -7))
frameview(28, (152, 113, 21), (133, 102, 16), (0, 0, 0))
frameview(29, (131, 169, 30), (136, 199, 32), (-9, 1, 8))
frameview(30, (163, 120, 30), (155, 91, 31))
frameview(31, (58, 20, 21), (49, -9, 33), (3, 0, 5))
frameview(32, (89, 24, 19), (84, -6, 24), (-6, 0, 9))
frameview(33, (98, 93, 25), (89, 67, 42))
frameview(34, (88, 67, 27), (75, 93, 37))
frameview(35, (77, 14, 48), (58, -10, 72))
frameview(36, (449, 18, 17), (423, -9, 15))
frameview(37, (130, 5, 5), (108, 21, 7), (3, 0, -6))
frameview(38, (123, 117, 13), (105, 103, 17), (8, 2, 5))
frameview(39, (104, 112, 16), (105, 95, 15))
frameview(40, (116, 1, 28), (132, 19, 46))
frameview(41, (295, -28, 45), (281, 8, 62))
frameview(42, (447, 39, 50), (411, 13, 67))
frameview(43, (517, -23, 49), (493, 3, 77))
frameview(44, (82, 155, 20), (78, 142, 30))
frameview(45, (78, -14, 27), (75, 11, 33))
frameview(46, (137, 92, -7), (98, 87, 14))
frameview(47, (382, 107, 14), (417, 76, 28))
frameview(49, (517, 9, 54), (517, -11, 66))
frameview(50, (1231, 19, 53), (1109, 4, 74))
cutaways = {
    j: ["Chassis"] for j in [23, 24, 25, 27, 28, 29, 31, 32, 33, 34, 37, 38, 39, 44, 45, 49]
}
for num in [29, 44]:
    cutaways[num] += ["Supply"]
for num in [37, 38]:
    cutaways[num] += ["Cooler"]
cutaways[3] = ["Socket cap"]
frameview(2, (83, 168, 47), (70, 185, 44), (-1, 2, -6))
frameview(3, (145, 167, 31), (126, 182, 43), (0, 3, -1), ("Processor", (1, 6, 3.29)))
frameview(11, (156, 34, 41), (145, 13, 59))
frameview(13, (108, 171, 61), (95, 188, 63), (17, -4, 0))
frameview(14, (134, 175, 57), (111, 187, 72), (-15, 2, 0))
frameview(19, (65, 193, 25), (68, 154, 32))
frameview(24, (60, -29, 28), (57, 1, 35), (0, 0, 5))
frameview(25, (62, -51, 21), (49, -32, 38), (3, 0, 4))
frameview(27, (176, 72, 27), (158, 84, 17))
frameview(28, (135, 109, 16), (106, 101, 22), (-5, 0, -3))
frameview(29, (125, 178, 27), (106, 193, 32), (-8, 0, 7))
frameview(30, (159, 107, 24), (144, 119, 26), (1, 3, 0))
frameview(31, (54, -36, 23), (57, -55, 32), (3, 0, 6))
frameview(32, (89, -31, 26), (88, -51, 33), (-5, 0, 8))
frameview(34, (91, 112, 24), (94, 132, 31), (0, -2, -2))
frameview(35, (92, 2, 62), (59, -7, 76))
frameview(39, (112, 108, 14), (106, 95, 22))
frameview(44, (73, 107, 24), (79, 131, 31))
frameview(45, (70, -27, 25), (76, -49, 31))
frameview(46, (112, 111, 27), (88, 118, 19), (0, -3, 0))
frameview(49, (507, 1, 69), (517, -7, 70), (-96, 8, 3))
frameview(50, (1240, 38, 44), (1150, 14, 65))
cutaways[2] = ["Load lever"]
cutaways[3] = ["Retainer", "Socket cap", "Load lever"]
cutaways[13] = ["IO armor"]
cutaways[19] = ["Cooler"]
cutaways[20] = ["Cooler"]
cutaways[24] += ["Harness Audio"]
cutaways[27] += ["Cooler"]
cutaways[29] += ["Cooler", "Harness Board feed", "Harness Tower"]
cutaways[30] = ["Chassis"] + ["Supply", "Cooler", "Harness EPS"]
cutaways[31] += ["Harness Audio"]
cutaways[32] += ["Harness Audio", "Harness Panel"]
cutaways[34] += ["Harness Board feed", "ATX 24", "Harness USB C"]
cutaways[39] += ["Harness Board feed", "Harness EPS", "Harness Aux"]
cutaways[44] += [
    "Harness Board feed",
    "Harness Tower",
    "Harness EPS",
    "Roof 0",
    "Exhaust 0",
    "Roof 1",
    "Exhaust 1",
]
cutaways[45] += ["Harness Audio", "Harness USB A", "Harness Panel", "Harness GPU"]
frameview(13, (99, 177, 46), (95, 191, 52), (12, -1, 0))
frameview(24, (63, -121, 30), (61, -143, 41), (-1, 0, 3))
cutaways[24] = ["Chassis"]
frameview(29, (94, 177, 23), (98, 190, 39), (-10, 0, 7))
frameview(30, (126, 95, 21), (132, 112, 27), (1, 3, -3))
frameview(35, (60, 35, 64), (48, 15, 78), (0, 0, -4))
cutaways[35] = ["Harness Audio", "Harness Panel", "Harness USB A", "Harness USB C"]
frameview(46, (188, 112, 15), (143, 99, 9), (0, -16, 0))
frameview(49, (451, 12, 59), (478, -11, 69), (-82, 4, 2))
frameview(23, (84, 17, 41), (68, 8, 64), (-6, 2, 3), ("Anchor8", (0, 0, 1.1)))
frameview(30, (137, 58, 24), (149, 72, 18), (1, 4, 1))
frameview(29, (99, 166, 34), (94, 189, 23), (-8, 0, 6))
frameview(34, (101, 123, 28), (99, 128, 26), (0, -1, 0))
frameview(49, (438, 6, 68), (442, 0, 75), (15, 6, 3), ("U5G_E34", (0, 0, 11)))
# Dots identify contact positions. Pin patterns are presented in board-view orientation.
shots[0]["body"] = "The triangle marks pin 1."
shots[1]["body"] = "Both cutouts line up with tabs on the socket."
shots[14]["body"] = "Slide the heatsink into place and close the latch."
shots[18]["body"] = "The plug grooves fit around the guide on the header."
shots[24]["body"] = "LED + goes first on the left. The switch fits beside the LED."
shots[29]["body"] = "The clip faces the ridge on the outside edge."
shots[30]["body"] = "Pin 1 takes HDD LED +. Leave the end pin free."
shots[34]["body"] = "The 12V case lead does not fit a 5V addressable header."
shots[46]["title"] = "Two CPU fans"
frameview(46, (411, 12, 16), (210, 3, 9), (0, -36, 34))
frameview(50, (1200, 31, 13), (1125, 12, 6), (-3, 13, 50))
