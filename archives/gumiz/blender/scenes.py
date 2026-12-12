"""Product scenes for the GUMIZ store. Usage: python3 scenes.py -- hero macro pouch3q beach burst trio"""
import sys, math, random, time
sys.path.insert(0, '/home/claude/scripts')
import bpy
import gum
from mathutils import Vector

R = '/home/claude/renders/'
COLORS = ['red', 'yellow', 'orange', 'green', 'red', 'yellow', 'orange', 'clear']


def hexc(h):
    h = h.lstrip('#')
    srgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92 for c in srgb)


def lying(color, x, y, z, spin, s, up=True, tilt=0.0):
    rx = -math.pi / 2 if up else math.pi / 2
    ob = gum.bear(color, (x, y, z + 0.33 * s), (rx + tilt, 0, spin), s)
    return ob


def scatter(n, cx, cy, rx, ry, z, s, seed, avoid=None, cols=COLORS):
    rnd = random.Random(seed)
    placed = []
    tries = 0
    while len(placed) < n and tries < n * 60:
        tries += 1
        a = rnd.random() * 2 * math.pi
        rr = math.sqrt(rnd.random())
        x, y = cx + math.cos(a) * rx * rr, cy + math.sin(a) * ry * rr
        if avoid and avoid(x, y):
            continue
        if any((x - px) ** 2 + (y - py) ** 2 < (1.15 * s) ** 2 for px, py in placed):
            continue
        placed.append((x, y))
        lying(rnd.choice(cols), x, y, z, rnd.random() * 6.28, s, up=rnd.random() < 0.75,
              tilt=rnd.uniform(-0.12, 0.12))
    return placed


# ------------------------------------------------------------------ HERO
def hero():
    sc = gum.reset()
    gum.set_world(hexc('#BFF7EF'), 0.35)
    wall = gum.plane(40, (0, 5, 10), gum.mat_simple('wall', hexc('#1592A6'), rough=0.85),
                     rot=(math.pi / 2, 0, 0), name='wall')
    floor = gum.plane(40, (0, 0, 0), gum.mat_tiles('tiles', hexc('#F05A1A'), (1, 0.9, 0.85), 1.2),
                      name='floor')
    top = gum.cake_stand(hexc('#FF7A1F'), (0, 0.6, 0), plate_r=2.0, h=1.5)
    p = gum.pouch(R + 'label_tropical.png', name='pouch')
    p.location = (0, 0.55, top)
    p.rotation_euler = (0, 0, math.radians(-8))
    # bears on the plate
    scatter(9, 0, 0.6, 1.75, 1.75, top, 0.22, 3,
            avoid=lambda x, y: abs(x) < 1.15 and abs(y - 0.55) < 0.45)
    # bears on the floor
    scatter(10, 0.5, -1.6, 3.6, 1.2, 0, 0.24, 9,
            avoid=lambda x, y: (x ** 2 + (y - 0.6) ** 2) < 1.4)
    gum.camera((1.2, -6.5, 3.75), (0, 0.4, 2.8), lens=48)
    gum.sun((48, 8, 38), strength=3.2, angle=1.2)
    gum.area((-5, -5, 6), (0, 0, 2), power=600, size=6, color=(1, 0.95, 0.9))
    gum.render(R + 'hero.png', 1000, 1000, samples=48)


# ------------------------------------------------------------------ MACRO PILE
def macro():
    sc = gum.reset()
    gum.set_world(hexc('#FFE9F2'), 0.5)
    gum.plane(40, (0, 0, 0), gum.mat_simple('ground', hexc('#FF8FC0'), rough=0.6), name='floor')
    rnd = random.Random(4)
    cols = ['red', 'yellow', 'orange', 'green', 'clear', 'yellow', 'red', 'orange']
    layer_pts = []
    for layer in range(3):
        n = [34, 22, 12][layer]
        rad = [3.4, 2.7, 1.8][layer]
        k = 0
        tries = 0
        pts = []
        while k < n and tries < 4000:
            tries += 1
            a = rnd.random() * 6.283
            rr = math.sqrt(rnd.random()) * rad
            x, y = math.cos(a) * rr, math.sin(a) * rr * 0.85
            if any((x - px) ** 2 + (y - py) ** 2 < 0.62 ** 2 for px, py in pts):
                continue
            pts.append((x, y))
            k += 1
            lying(rnd.choice(cols), x, y, layer * 0.36, rnd.random() * 6.28, 0.5,
                  up=rnd.random() < 0.7, tilt=rnd.uniform(-0.35, 0.35))
    gum.camera((0, -4.6, 7.4), (0, -0.2, 0.3), lens=55, dof=8.4, fstop=2.0)
    gum.sun((35, 10, 30), strength=2.6, angle=3)
    gum.area((-4, -3, 6), (0, 0, 0), power=500, size=5)
    gum.render(R + 'macro.png', 1000, 1000, samples=40)


# ------------------------------------------------------------------ POUCH 3/4 + FLOATING
def pouch3q():
    sc = gum.reset()
    gum.set_world(hexc('#D9B8FF'), 0.45)
    gum.cyclorama(gum.mat_simple('ground', hexc('#8B3FE0'), rough=0.7), radius=4, back=5)
    p = gum.pouch(R + 'label_tropical.png', name='pouch')
    p.location = (0, 0, 0)
    p.rotation_euler = (0, 0, math.radians(-22))
    rnd = random.Random(11)
    float_pos = [(-1.9, -0.6, 2.4), (1.8, -0.9, 3.0), (-1.5, -1.2, 0.9), (1.6, -1.4, 1.0),
                 (-0.9, -1.9, 3.5), (1.1, -0.2, 3.8), (2.4, 0.4, 1.9), (-2.5, 0.6, 1.5)]
    for i, (x, y, z) in enumerate(float_pos):
        gum.bear(['red', 'yellow', 'orange', 'green'][i % 4], (x, y, z),
                 (rnd.uniform(-0.8, 0.8), rnd.uniform(-0.8, 0.8), rnd.uniform(-1, 1)), 0.4)
    scatter(6, 0, -0.9, 2.2, 0.8, 0, 0.3, 21, avoid=lambda x, y: abs(x) < 1.2 and y > -0.5)
    gum.camera((0.8, -8.6, 2.4), (0, 0, 1.85), lens=46)
    gum.sun((50, -10, 25), strength=2.8, angle=1.5)
    gum.area((-5, -6, 4), (0, 0, 1.5), power=600, size=6)
    gum.area((5, -3, 5), (0, 0, 1.5), power=300, size=4, color=(1, 0.85, 0.95))
    gum.render(R + 'pouch3q.png', 1000, 1000, samples=48)


# ------------------------------------------------------------------ BEACH CARD
def towel_texture(path):
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (512, 1024), (255, 255, 255))
    d = ImageDraw.Draw(im)
    cols = [(232, 40, 50), (255, 255, 255), (255, 190, 40), (255, 255, 255)]
    w = 64
    for i in range(0, 512, w):
        d.rectangle([i, 0, i + w, 1024], fill=cols[(i // w) % 4])
    im.save(path)


def sunglasses(loc, rot):
    frame = gum.mat_simple('frame', hexc('#FF3D8B'), rough=0.25, coat=0.6)
    lens = gum.mat_simple('lens', (0.02, 0.02, 0.03), rough=0.05, coat=1.0)
    objs = []
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.42, minor_radius=0.06,
                                         location=(sx * 0.5, 0, 0))
        t = bpy.context.active_object
        t.scale = (1.15, 1, 1)
        t.data.materials.append(frame)
        objs.append(t)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.42, depth=0.03, location=(sx * 0.5, 0, 0))
        l = bpy.context.active_object
        l.scale = (1.15, 1, 1)
        l.data.materials.append(lens)
        objs.append(l)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.05, depth=0.3, location=(0, 0, 0.12),
                                        rotation=(0, math.pi / 2, 0))
    br = bpy.context.active_object
    br.data.materials.append(frame)
    objs.append(br)
    empty = bpy.data.objects.new('glasses', None)
    gum.link(empty)
    for o in objs:
        bpy.ops.object.shade_smooth() if False else None
        o.parent = empty
    empty.location = loc
    empty.rotation_euler = rot
    return empty


def beach():
    sc = gum.reset()
    gum.set_world(hexc('#BDEBFF'), 0.6)
    sand = bpy.data.materials.new('sand')
    sand.use_nodes = True
    nt = sand.node_tree
    pb = nt.nodes['Principled BSDF']
    pb.inputs['Base Color'].default_value = (*hexc('#E3B36B'), 1)
    pb.inputs['Roughness'].default_value = 0.95
    nz = nt.nodes.new('ShaderNodeTexNoise')
    nz.inputs['Scale'].default_value = 140
    nz.inputs['Detail'].default_value = 6
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.35
    nt.links.new(nz.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], pb.inputs['Normal'])
    gum.plane(60, (0, 0, 0), sand, name='sand')
    towel_texture(R + 'towel.png')
    tm = gum.mat_image('towel', R + 'towel.png', rough=0.9, coat=0.0)
    tw = gum.plane(1, (0.3, 0.5, 0.01), tm, rot=(0, 0, math.radians(14)), name='towel')
    tw.scale = (4.2, 8.4, 1)
    p = gum.pouch(R + 'label_tropical.png', name='pouch')
    p.rotation_euler = (math.radians(-90), 0, math.radians(18))
    p.location = (-0.4, -0.5, 0.3)
    sunglasses((1.55, -1.55, 0.09), (0, 0, math.radians(-28)))
    scatter(10, -0.4, -1.9, 1.6, 0.7, 0.01, 0.3, 5, avoid=lambda x, y: x > 0.9 and y < -1.0)
    gum.camera((0.4, -2.4, 7.6), (0.1, 0.0, 0), lens=40)
    gum.sun((30, 12, 40), strength=2.8, angle=1.0)
    gum.area((-4, -4, 6), (0, 0, 0), power=350, size=5)
    gum.render(R + 'card_beach.png', 800, 900, samples=40)


# ------------------------------------------------------------------ BURST CARD
def burst():
    sc = gum.reset()
    gum.set_world(hexc('#7CC4FF'), 0.6)
    gum.cyclorama(gum.mat_simple('floor', hexc('#2F95F0'), rough=0.75), radius=5, back=6)
    p = gum.pouch(R + 'label_tropical.png', name='pouch')
    p.location = (0, 0.4, 0)
    p.rotation_euler = (math.radians(6), 0, math.radians(-10))
    rnd = random.Random(7)
    cols = ['red', 'yellow', 'orange', 'green']
    for i in range(18):
        a = math.radians(rnd.uniform(-75, 75))
        r = rnd.uniform(0.7, 3.0)
        x = math.sin(a) * r * 1.1
        z = 2.75 + math.cos(a) * r * 0.9
        y = rnd.uniform(-1.4, 0.6)
        gum.bear(cols[i % 4], (x, y, z), (rnd.uniform(-1.4, 1.4), rnd.uniform(-1.4, 1.4),
                                          rnd.uniform(-3, 3)), rnd.uniform(0.3, 0.44))
    scatter(6, 0, -1.0, 2.0, 0.6, 0, 0.3, 17, avoid=lambda x, y: abs(x) < 1.2 and y > -0.6)
    gum.camera((0.2, -8.2, 2.9), (0, 0, 2.55), lens=40)
    gum.sun((40, -20, 30), strength=2.8, angle=1.5)
    gum.area((-5, -6, 4), (0, 0, 1), power=700, size=6)
    gum.area((5, -4, 2), (0, 0, 1), power=350, size=5, color=(1, 0.9, 0.95))
    gum.render(R + 'card_burst.png', 800, 900, samples=48)


# ------------------------------------------------------------------ TRIO CARD
def trio():
    sc = gum.reset()
    gum.set_world(hexc('#FFE0EE'), 0.45)
    gum.cyclorama(gum.mat_simple('floor', hexc('#FF6FA8'), rough=0.6), radius=4, back=5)
    for i, (lab, x, y, rz) in enumerate([('label_agrumes', -2.05, 0.9, 14),
                                          ('label_pomme', 2.05, 0.9, -14),
                                          ('label_tropical', 0, 0, 0)]):
        p = gum.pouch(R + lab + '.png', name='pouch' + str(i))
        p.location = (x, y, 0)
        p.rotation_euler = (0, 0, math.radians(rz))
    scatter(12, 0, -1.6, 3.4, 0.9, 0, 0.28, 13)
    gum.camera((0, -7.8, 2.3), (0, 0.3, 1.4), lens=42)
    gum.sun((50, 15, 30), strength=3.0, angle=1.5)
    gum.area((-5, -6, 5), (0, 0, 1.5), power=600, size=6)
    gum.render(R + 'card_trio.png', 800, 900, samples=48)


if __name__ == '__main__':
    jobs = sys.argv[sys.argv.index('--') + 1:]
    for j in jobs:
        t = time.time()
        globals()[j]()
        print(j, 'time', round(time.time() - t, 1), flush=True)
