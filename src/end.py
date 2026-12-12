collection("Studio")
B(None, (0, 0, -54), (5000, 5000, 8), "Bench", 0, n="Floor")
for x, y, z, W, power, c in [
    (-200, -250, 500, 360, 5, (1, 0.88, 0.76)),
    (150, 350, 290, 320, 7, (0.44, 0.78, 1)),
    (400, -240, 130, 200, 3, (0.76, 0.94, 1)),
]:
    light = D.lights.new("Window", "AREA")
    light.energy = power * 1e6
    light.size = W
    light.color = c
    o = obj("Window", light, (x, y, z))
    o.rotation_euler = (-o.location).to_track_quat("-Z", "Y").to_euler()
cam = S.camera = obj("Taking camera", D.cameras.new("Macro"), (571, 319, 1230))
cam.rotation_euler = (-cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.clip_end = 5000
cam.data.lens = 51
for area in b.context.screen.areas:
    if area.type == "VIEW_3D":
        v = area.spaces.active
        v.clip_end = 10000
        v.region_3d.view_distance = 480
        v.overlay.show_overlays = False
        v.shading.color_type = "MATERIAL"
        v.region_3d.view_perspective = "CAMERA"
b.context.view_layer.update()
assert b.ops.wm.save_as_mainfile(filepath=os.path.abspath("src/Desktop.blend"), compress=True) == {
    "FINISHED"
}
