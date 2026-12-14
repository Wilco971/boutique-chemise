"""Maison Tonkin — emblème MT 3D en métal doré, animé sous Blender (Cycles).

Une boucle courte : l'emblème oscille doucement, une bande de lumière glisse sur les lettres.
Rendu en PNG transparents (un par image) ; l'assemblage vidéo se fait ensuite avec ffmpeg.

Usage : python3 logo3d.py FONT_TTF OUT_DIR [--frames A-B] [--size 720] [--samples 40] [--blend FILE]
"""
import math, os, sys, argparse
import bpy
from mathutils import Vector

ap = argparse.ArgumentParser()
ap.add_argument("font"); ap.add_argument("out")
ap.add_argument("--frames", default="1-100"); ap.add_argument("--size", type=int, default=720)
ap.add_argument("--samples", type=int, default=40); ap.add_argument("--blend", default="")
a = ap.parse_args(sys.argv[1:])
F0, F1 = (int(x) for x in a.frames.split("-"))
FPS, N = 25, 100                       # boucle de 4 s

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
font = bpy.data.fonts.load(a.font)


def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c) + (1,)


def metal(name, color, rough, aniso=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color
    b.inputs["Metallic"].default_value = 1.0
    b.inputs["Roughness"].default_value = rough
    if "Anisotropic" in b.inputs: b.inputs["Anisotropic"].default_value = aniso
    return m


GOLD = metal("Or", (0.9, 0.55, 0.2, 1), 0.2)
CHAMPAGNE = metal("Champagne", (0.84, 0.62, 0.36, 1), 0.3, 0.3)

root = bpy.data.objects.new("Embleme", None); sc.collection.objects.link(root)


def link(ob):
    sc.collection.objects.link(ob); ob.parent = root; return ob


def letter(ch, height, depth, z, mat):
    """Glyphe extrudé, converti en maillage puis biseauté proprement (pas de pointe sur les angles aigus)."""
    cu = bpy.data.curves.new(ch, "FONT"); cu.body = ch; cu.font = font
    cu.extrude = depth; cu.resolution_u = 24
    tmp = bpy.data.objects.new(ch + "_c", cu); sc.collection.objects.link(tmp)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
    bpy.data.objects.remove(tmp)
    ob = link(bpy.data.objects.new(ch, me)); ob.data.materials.append(mat)
    for poly in me.polygons: poly.use_smooth = False
    bv = ob.modifiers.new("biseau", "BEVEL"); bv.width = depth * 0.16; bv.segments = 3
    bv.limit_method = "ANGLE"; bv.angle_limit = math.radians(50); bv.use_clamp_overlap = True
    wn = ob.modifiers.new("normales", "WEIGHTED_NORMAL"); wn.keep_sharp = True
    xs = [v.co.x for v in me.vertices]; ys = [v.co.y for v in me.vertices]
    k = height / (max(ys) - min(ys))
    ob.scale = (k, k, 1)
    ob.location = (-(min(xs) + max(xs)) / 2 * k, -min(ys) * k, z)
    return ob


# proportions identiques au logo 2D (rayon = 1)
H_M = 0.62; H_T = H_M * 1.34; BASE = -(H_T - 0.24) / 2
m = letter("M", H_M, 0.07, 0.0, CHAMPAGNE); m.location.y += BASE
t = letter("T", H_T, 0.09, 0.07, GOLD); t.location.y += BASE


def ring(radius, tube, z):
    cu = bpy.data.curves.new("anneau", "CURVE"); cu.dimensions = "3D"
    cu.bevel_depth = tube; cu.bevel_resolution = 6
    sp = cu.splines.new("NURBS"); n = 64; sp.points.add(n - 1)
    for i in range(n):
        ang = 2 * math.pi * i / n; sp.points[i].co = (radius * math.cos(ang), radius * math.sin(ang), z, 1)
    sp.use_cyclic_u = True; sp.order_u = 4; sp.resolution_u = 12
    ob = link(bpy.data.objects.new("anneau", cu)); ob.data.materials.append(GOLD); return ob


ring(1.0, 0.02, 0.0); ring(0.9, 0.008, 0.0)

# la mèche : courbe en S, plus épaisse au centre, effilée aux deux bouts
cu = bpy.data.curves.new("meche", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.036; cu.bevel_resolution = 6
sp = cu.splines.new("POLY"); n = 80; sp.points.add(n)
y0 = BASE - 0.15; half = 0.6; amp = 0.07
for i in range(n + 1):
    tt = i / n
    x = -half + 2 * half * tt
    y = y0 + amp * math.sin(2 * math.pi * tt) * (0.55 + 0.45 * tt)
    sp.points[i].co = (x, y, 0.02, 1)
    sp.points[i].radius = max(0.02, math.sin(math.pi * tt) ** 0.9)
st = link(bpy.data.objects.new("meche", cu)); st.data.materials.append(GOLD); st.scale.z = 0.8

# caméra
cam = bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera")); sc.collection.objects.link(cam)
cam.data.lens = 85; cam.location = (0, 0, 7.4); sc.camera = cam

# monde : pénombre chaude, juste assez pour que le métal ait de la matière
w = bpy.data.worlds.new("Monde"); w.use_nodes = True; sc.world = w
bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (0.05, 0.035, 0.022, 1); bg.inputs[1].default_value = 1.0


def area(name, loc, size, energy, color=(1, .9, .78), shape="RECTANGLE", size_y=None, rot=None):
    L = bpy.data.lights.new(name, "AREA"); L.energy = energy; L.color = color; L.shape = shape
    L.size = size; L.size_y = size_y or size
    ob = bpy.data.objects.new(name, L); sc.collection.objects.link(ob); ob.location = loc
    tr = ob.constraints.new("TRACK_TO"); tr.target = root; tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
    return ob


area("Cle", (-4, 4.5, 6), 5, 330)
area("Contre", (5, -2, 4), 3, 260, color=(1, .82, .62))
area("Dessous", (0, -5, 3), 6, 90, color=(.9, .7, .5))
area("Face", (0.6, 2.2, 10.5), 7, 170, color=(1, .8, .55))
# la bande de lumière qui glisse sur les lettres
sweep = area("Balayage", (-6, 1.2, 5.5), 0.35, 0, size_y=9, color=(1, .95, .86))
sweep.constraints.clear(); sweep.rotation_euler = (math.radians(-12), math.radians(-28), math.radians(18))

for f in range(1, N + 1):
    p = (f - 1) / N
    # oscillation douce et périodique (la boucle se raccorde parfaitement)
    root.rotation_euler = (math.radians(5 * math.sin(2 * math.pi * p + 1.1)), math.radians(11 * math.sin(2 * math.pi * p)), 0)
    root.keyframe_insert("rotation_euler", frame=f)
    # balayage : entre 6 % et 62 % de la boucle, puis éteint
    s = (p - 0.06) / 0.56
    if 0 <= s <= 1:
        sweep.location = (-5.5 + 11 * s, 1.2 - 1.6 * s, 5.5)
        sweep.data.energy = 420 * math.sin(math.pi * s) ** 1.5
    else:
        sweep.location = (-5.5, 1.2, 5.5); sweep.data.energy = 0
    sweep.keyframe_insert("location", frame=f); sweep.data.keyframe_insert("energy", frame=f)
for fc in (root.animation_data.action.fcurves if hasattr(root.animation_data.action, "fcurves") else []):
    for k in fc.keyframe_points: k.interpolation = "LINEAR"

# rendu
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
sc.cycles.samples = a.samples; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.02
try:
    sc.cycles.use_denoising = True; sc.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception:
    pass
sc.cycles.max_bounces = 6; sc.cycles.glossy_bounces = 4; sc.cycles.diffuse_bounces = 1; sc.cycles.transmission_bounces = 0
sc.render.film_transparent = True
sc.render.resolution_x = sc.render.resolution_y = a.size; sc.render.resolution_percentage = 100
sc.render.fps = FPS; sc.frame_start = F0; sc.frame_end = F1
sc.view_settings.view_transform = "AgX"
try:
    sc.view_settings.look = "AgX - Punchy"
except Exception:
    pass
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
sc.render.filepath = os.path.join(a.out, "f_####")
os.makedirs(a.out, exist_ok=True)
if a.blend:
    font.pack()
    bpy.ops.wm.save_as_mainfile(filepath=a.blend, compress=True)
bpy.ops.render.render(animation=True)
print("rendu terminé", F0, F1)
