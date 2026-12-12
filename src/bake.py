"""Write triangle lists and transform samples from the Blender dependency graph."""

import bpy, numpy as np, struct, json

sc = bpy.context.scene
sc.frame_set(4800)
dg = bpy.context.evaluated_depsgraph_get()
gn = json.load(open("logs/batches.json"))
groups = [None] + [bpy.data.objects[n] for n in gn[1:]]
weights = np.zeros((4800, len(groups)), "f")
batches = [[] for o in groups]
for o in sc.objects:
    if o.type not in ("CURVE", "MESH", "FONT"):
        continue
    a = o.parent
    while a and a not in groups:
        a = a.parent
    i = groups.index(a)
    mat = o.data.materials[0]
    pos = o.matrix_world if not a else a.matrix_world.inverted() @ o.matrix_world
    ev = o.evaluated_get(dg)
    me = ev.to_mesh()
    me.calc_loop_triangles()
    pts = np.empty(len(me.vertices) * 3, "f")
    me.vertices.foreach_get("co", pts)
    ids = np.empty(len(me.loop_triangles) * 3, "i")
    me.loop_triangles.foreach_get("vertices", ids)
    xyz = pts.reshape(-1, 3)[ids] @ np.array(pos)[:3, :3].T + np.array(pos)[:3, 3]
    tri = xyz.reshape(-1, 3, 3)
    normal = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    normal /= np.maximum(1e-10, np.linalg.norm(normal, axis=1)[:, None])
    buf = np.zeros((len(ids), 16), "f")
    buf[:, :3] = xyz
    buf[:, 3] = i
    buf[:, 4:7] = np.repeat(normal, 3, 0)
    if o.name.startswith("Airfoil") or o.get("ring_count"):
        tri_ids = np.empty(len(ids), "i")
        me.loop_triangles.foreach_get("loops", tri_ids)
        corners = np.empty(len(me.loops) * 3, "f")
        me.corner_normals.foreach_get("vector", corners)
        buf[:, 4:7] = corners.reshape(-1, 3)[tri_ids] @ np.array(pos)[:3, :3].T
    buf[:, 7] = mat.metallic
    buf[:, 8:11] = mat.diffuse_color[:3]
    buf[:, 11] = {"Power": 1, "Bench": 2}.get(mat.name, 0)
    if o.get("ring_count"):
        shape = o.data.shape_keys
        if shape.animation_data:
            ad = shape.animation_data
            for ch, c in enumerate(
                ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves
            ):
                key = shape.key_blocks[ch + 1]
                idx = gn.index(key.name)
                if not weights[:, idx].any():
                    weights[:, idx] = [c.evaluate(fr) for fr in range(1, 4801)]
                shift = np.empty(len(pts), "f")
                key.data.foreach_get("co", shift)
                delta = (shift - pts).reshape(-1, 3)[ids]
                buf[:, 12 + 2 * ch] = (
                    idx if abs(delta[:, 2]).max() > abs(delta[:, 0]).max() else -idx
                )
                buf[:, 13 + 2 * ch] = delta[:, 0] + delta[:, 2]
    batches[i].append(buf)
    ev.to_mesh_clear()
with open("frames/geometry", "wb") as out:
    np.array([len(batches)] + [sum(map(len, batch)) for batch in batches], "i").tofile(out)
    for batch in batches:
        np.concatenate(batch).tofile(out)
print("groups", len(groups), flush=True)
weights.tofile("frames/flex")
print(sum(sum(map(len, batch)) for batch in batches) // 3, "triangles")
