import bpy as b, json
from mathutils import Vector

s = b.context.scene
objs = [o for o in s.objects if o.type in ("MESH", "FONT", "CURVE") and o.name != "Floor"]
p = [o.matrix_world @ Vector(x) for o in objs for x in o.bound_box]
sizes = [round(max(q) - min(q), 2) for q in zip(*p)]
report = dict(
    scene_objects=len(s.objects),
    product_geometry=len(objs),
    materials=len(set(o.data.materials[0].name for o in objs)),
    dimensions_mm=sizes,
    version=b.app.version_string,
)
print(report)
json.dump(report, open("logs/dimensions.json", "w"))
