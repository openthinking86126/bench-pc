import bpy, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

s = bpy.context.scene
points = {}
for o in s.objects:
    if o.type == "EMPTY":
        p = world_to_camera_view(s, s.camera, o.matrix_world.translation)
        points[o.name] = [round(p.x * 2560), round((1 - p.y) * 3200)]
json.dump(points, open("logs/map-points.json", "w"))
for n in [
    "CPU_12V_1",
    "CPU_12V_2",
    "Socket",
    "CPU_FAN",
    "CPU_OPT",
    "CHA_FAN1",
    "ATX_PWR",
    "PCIE_8PIN_PWR",
    "U20G_C9",
    "F_AUDIO",
    "CHA_FAN2",
    "U5G_E34",
    "F_PANEL",
    "PCIEX16(G5)",
    "DIMM_A2",
    "DIMM_B2",
    "M2 armor",
]:
    print(n, points[n])
