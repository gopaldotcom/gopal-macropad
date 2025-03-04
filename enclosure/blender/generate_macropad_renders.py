"""Generate non-AI mechanical concept renders for Gopal's landscape macropad.

The dimensions and locations mirror docs/layout-brief.md. The board is a layout
study: it is not a substitute for a routed KiCad board or a physical prototype.
"""

import bpy
import math
import os

OUT_DIR = os.path.join(os.path.dirname(__file__), "../../../docs/images")
BOARD_W, BOARD_H, PCB_Z = 180, 80, 1.6


def material(name, color, metallic=0.0, roughness=0.45):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    principled = mat.node_tree.nodes.get("Principled BSDF")
    principled.inputs["Base Color"].default_value = (*color, 1.0)
    principled.inputs["Metallic"].default_value = metallic
    principled.inputs["Roughness"].default_value = roughness
    return mat


PCB = None
BLACK = None
SILVER = None
SCREEN = None
CASE = None


def cube(name, location, scale, mat, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        bevel_mod = obj.modifiers.new("soft_edges", "BEVEL")
        bevel_mod.width = bevel
        bevel_mod.segments = 3
    obj.data.materials.append(mat)
    return obj


def cylinder(name, location, radius, depth, mat, vertices=64):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(mat)
    return obj


def text(label, location, size, mat):
    bpy.ops.object.text_add(location=location, rotation=(0, 0, 0))
    obj = bpy.context.object
    obj.name = label
    obj.data.body = label
    obj.data.align_x = "CENTER"
    obj.data.align_y = "CENTER"
    obj.data.size = size
    obj.data.extrude = 0.05
    obj.data.materials.append(mat)
    return obj


def create_scene():
    global PCB, BLACK, SILVER, SCREEN, CASE
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    PCB = material("PCB green", (0.015, 0.18, 0.10), roughness=0.38)
    BLACK = material("Matte black", (0.012, 0.014, 0.018), roughness=0.32)
    SILVER = material("Brushed metal", (0.42, 0.44, 0.47), metallic=0.85, roughness=0.28)
    SCREEN = material("OLED blue", (0.005, 0.05, 0.12), metallic=0.05, roughness=0.18)
    CASE = material("Case charcoal", (0.04, 0.045, 0.055), roughness=0.36)
    white = material("Legend white", (0.82, 0.86, 0.86), roughness=0.5)

    # Board and low-profile case surround.
    cube("Landscape PCB", (90, 40, 0), (BOARD_W, BOARD_H, PCB_Z), PCB, 2.8)
    cube("Case base", (90, 40, -4.4), (188, 88, 7), CASE, 5)
    # Four corner screws / mounting positions.
    for n, (x, y) in enumerate(((5, 5), (175, 5), (5, 75), (175, 75)), 1):
        cylinder(f"H{n}", (x, y, 1.1), 2.3, 0.7, SILVER)

    # Display breakout: board, active area, two mounting points, and label.
    cube("OLED breakout", (105, 17, 3.2), (35, 32, 1.4), BLACK, 1.0)
    cube("OLED active area", (105, 17, 4.1), (27, 15, 0.3), SCREEN, 0.4)
    for x in (89.75, 120.25):
        for y in (3, 31):
            cylinder("OLED mounting", (x, y, 4.3), 1.2, 0.35, SILVER, 32)
    text("MACROPAD", (105, 34, 2.0), 3.1, white)

    # Five EC11 encoder bodies and knurled caps.
    encoders = ((15, 17), (42, 17), (69, 17), (138, 17), (165, 17))
    for index, (x, y) in enumerate(encoders, 1):
        cylinder(f"E{index} body", (x, y, 4.0), 7.2, 5.0, BLACK)
        cylinder(f"E{index} knob", (x, y, 8.0), 8.7, 3.1, SILVER)
        text(str(index), (x, y, 9.65), 2.8, BLACK)

    # Eight MX-style key positions, arranged as a clear 4 x 2 grid.
    keys = [(55, 47), (80, 47), (105, 47), (130, 47), (55, 68), (80, 68), (105, 68), (130, 68)]
    for index, (x, y) in enumerate(keys, 1):
        cube(f"K{index} switch housing", (x, y, 4.0), (15.6, 15.6, 5.0), BLACK, 1.1)
        cap = cube(f"K{index} keycap", (x, y, 8.0), (17.5, 17.5, 3.2), CASE, 1.8)
        text(str(index), (x, y, 9.8), 3.4, white)

    # Right-edge USB-C opening representation, matching planned XIAO orientation.
    cube("USB-C insert", (180.3, 67, 1.0), (1.4, 10.0, 4.2), SILVER, 0.8)


def camera(location, target):
    bpy.ops.object.camera_add(location=location)
    cam = bpy.context.object
    bpy.context.scene.camera = cam
    direction = mathutils.Vector(target) - cam.location
    cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
    return cam


def render(path, location, target, lens=52):
    cam = camera(location, target)
    cam.data.lens = lens
    bpy.context.scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam, do_unlink=True)


if __name__ == "__main__":
    import mathutils

    create_scene()
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT"
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 900
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False
    scene.world.color = (0.012, 0.015, 0.022)

    bpy.ops.object.light_add(type="AREA", location=(90, 35, 120))
    bpy.context.object.data.energy = 1700
    bpy.context.object.data.shape = "DISK"
    bpy.context.object.data.size = 120
    bpy.ops.object.light_add(type="AREA", location=(15, -30, 55))
    bpy.context.object.data.energy = 750
    bpy.context.object.data.size = 65

    os.makedirs(OUT_DIR, exist_ok=True)
    render(os.path.join(OUT_DIR, "macropad-layout-top.png"), (90, 40, 230), (90, 40, 0), 58)
    render(os.path.join(OUT_DIR, "macropad-layout-iso.png"), (230, -125, 170), (90, 40, 0), 58)
