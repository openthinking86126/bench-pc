"""Check evaluated meshes without depending on any locally installed Blender add-ons."""

from pathlib import Path
import bpy
import json
from math import isfinite

dg = bpy.context.evaluated_depsgraph_get()
meshes = {}
errors = []
for obj in bpy.context.scene.objects:
    if obj.type != "MESH" or obj.name == "Floor":
        continue
    evaluated = obj.evaluated_get(dg)
    mesh = evaluated.to_mesh()
    try:
        mesh.calc_loop_triangles()
        if not mesh.loop_triangles or not all(isfinite(x) for x in obj.dimensions):
            errors.append(obj.name)
        if not mesh.materials or any(m is None for m in mesh.materials):
            errors.append(obj.name)
        meshes[obj.name] = len(mesh.loop_triangles)
    finally:
        evaluated.to_mesh_clear()
if not meshes:
    errors.append("No product meshes found")
summary = {
    "pass": not errors,
    "errors": errors,
    "count": len(meshes),
    "triangles": sum(meshes.values()),
    "per_mesh": meshes,
}
Path("logs").mkdir(exist_ok=True)
Path("logs/mesh.json").write_text(json.dumps(summary, indent=2))
print(summary["count"], "meshes and", summary["triangles"], "triangles")
if errors:
    raise RuntimeError(errors)
