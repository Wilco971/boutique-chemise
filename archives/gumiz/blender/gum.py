"""Shared Blender helpers: gummy bears, pouch, materials, scene setup."""
import bpy, bmesh, math, random
from mathutils import Vector, Euler

FLAVORS = {
    'red':    ((0.9, 0.02, 0.03), (0.75, 0.0, 0.02)),
    'yellow': ((1.0, 0.68, 0.0), (1.0, 0.5, 0.0)),
    'orange': ((1.0, 0.25, 0.0), (0.95, 0.15, 0.0)),
    'green':  ((0.25, 0.75, 0.02), (0.12, 0.6, 0.0)),
    'clear':  ((1.0, 0.95, 0.85), (0.95, 0.9, 0.75)),
    'pink':   ((1.0, 0.35, 0.5), (0.95, 0.2, 0.35)),
}


def reset():
    _BEAR_MESH.clear()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.02
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 10
    sc.cycles.transmission_bounces = 10
    sc.cycles.transparent_max_bounces = 8
    sc.cycles.glossy_bounces = 4
    sc.cycles.diffuse_bounces = 3
    sc.cycles.volume_bounces = 0
    sc.cycles.caustics_reflective = False
    sc.cycles.caustics_refractive = False
    sc.cycles.blur_glossy = 1.0
    sc.view_settings.view_transform = 'Standard'
    sc.view_settings.look = 'None'
    sc.render.film_transparent = False
    sc.render.image_settings.file_format = 'PNG'
    sc.render.threads_mode = 'AUTO'
    world = bpy.data.worlds.new('World')
    sc.world = world
    world.use_nodes = True
    return sc


def set_world(color, strength=1.0):
    w = bpy.context.scene.world
    bg = w.node_tree.nodes.get('Background')
    bg.inputs[0].default_value = (*color, 1)
    bg.inputs[1].default_value = strength


# ---------------------------------------------------------------- materials
def mat_gummy(name):
    base, absorb = FLAVORS[name]
    key = 'gummy_' + name
    if key in bpy.data.materials:
        return bpy.data.materials[key]
    m = bpy.data.materials.new(key)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (*base, 1)
    p.inputs['Roughness'].default_value = 0.22
    p.inputs['IOR'].default_value = 1.42
    p.inputs['Transmission Weight'].default_value = 0.55
    p.inputs['Emission Color'].default_value = (*base, 1)
    p.inputs['Emission Strength'].default_value = 0.12
    p.inputs['Subsurface Weight'].default_value = 1.0
    p.inputs['Subsurface Radius'].default_value = (1.0, 0.6, 0.4)
    p.inputs['Subsurface Scale'].default_value = 0.25
    p.inputs['Coat Weight'].default_value = 0.35
    p.inputs['Coat Roughness'].default_value = 0.08
    out = nt.nodes['Material Output']
    va = nt.nodes.new('ShaderNodeVolumeAbsorption')
    va.inputs['Color'].default_value = (*absorb, 1)
    va.inputs['Density'].default_value = 1.1 if name != 'clear' else 0.3
    nt.links.new(va.outputs[0], out.inputs['Volume'])
    return m


def mat_simple(name, color, rough=0.5, spec=0.5, metal=0.0, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (*color, 1)
    p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metal
    p.inputs['Coat Weight'].default_value = coat
    return m


def mat_image(name, path, rough=0.38, coat=0.12, back_color=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes['Principled BSDF']
    tex = nt.nodes.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(path)
    tex.extension = 'EXTEND'
    nt.links.new(tex.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = rough
    p.inputs['Coat Weight'].default_value = coat
    p.inputs['Coat Roughness'].default_value = 0.12
    return m


def mat_tiles(name, tile=(0.95, 0.32, 0.08), grout=(1, 0.93, 0.88), scale=6.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes['Principled BSDF']
    br = nt.nodes.new('ShaderNodeTexBrick')
    br.offset = 0.0
    br.inputs['Color1'].default_value = (*tile, 1)
    br.inputs['Color2'].default_value = tuple(c * 0.93 for c in tile) + (1,)
    br.inputs['Mortar'].default_value = (*grout, 1)
    br.inputs['Scale'].default_value = scale
    br.inputs['Mortar Size'].default_value = 0.012
    br.inputs['Brick Width'].default_value = 0.5
    br.inputs['Row Height'].default_value = 0.5
    tc = nt.nodes.new('ShaderNodeTexCoord')
    nt.links.new(tc.outputs['Object'], br.inputs['Vector'])
    nt.links.new(br.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.3
    p.inputs['Coat Weight'].default_value = 0.3
    return m


# ---------------------------------------------------------------- objects
def link(obj):
    bpy.context.scene.collection.objects.link(obj)
    return obj


_BEAR_MESH = {}


def bear_mesh():
    if 'm' in _BEAR_MESH:
        return _BEAR_MESH['m']
    mb = bpy.data.metaballs.new('bearMB')
    mb.resolution = 0.035
    mb.render_resolution = 0.035
    mb.threshold = 0.6
    ob = bpy.data.objects.new('bearMBobj', mb)
    link(ob)

    def el(co, r, size=(1, 1, 1), neg=False, stiff=2.0, rot=None):
        e = mb.elements.new(type='ELLIPSOID')
        e.co = co
        e.radius = r
        e.size_x, e.size_y, e.size_z = size
        e.use_negative = neg
        e.stiffness = stiff
        if rot:
            e.rotation = Euler(rot).to_quaternion()
        return e

    el((0, 0, 1.45), 0.8, (1.0, 0.7, 0.85))                  # head
    for sx in (-1, 1):
        el((sx * 0.35, 0.0, 1.84), 0.38, (1, 0.62, 1))          # ears
        el((sx * 0.47, -0.1, 0.98), 0.4, (0.85, 0.68, 1.15), rot=(0.25, sx * 0.55, 0))  # arms
        el((sx * 0.3, -0.04, 0.27), 0.48, (0.9, 0.74, 0.95))    # legs
        el((sx * 0.31, -0.2, 0.13), 0.3, (1, 0.9, 0.7))         # feet
    el((0, -0.24, 1.35), 0.36, (1.15, 0.7, 0.8))               # snout
    el((0, 0, 0.72), 0.88, (0.95, 0.68, 1.05))                 # body
    for sx in (-1, 1):
        el((sx * 0.15, -0.36, 1.56), 0.09, neg=True, stiff=2.0)  # eye dimples
    el((0, -0.42, 1.41), 0.08, (1.3, 1, 0.8), neg=True, stiff=2.0)  # nose
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bpy.data.objects.remove(ob)
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(mat_gummy('red'))
    # recentre so feet rest at z=0
    zmin = min(v.co.z for v in me.vertices)
    for v in me.vertices:
        v.co.z -= zmin
    _BEAR_MESH['m'] = me
    return me


def bear(color='red', loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0, name=None):
    me = bear_mesh()
    ob = bpy.data.objects.new(name or ('bear_' + color), me)
    ob.data = me
    # per-object material via object slot link
    ob.location = loc
    ob.rotation_euler = rot
    ob.scale = (scale,) * 3
    link(ob)
    ob.material_slots[0].link = 'OBJECT'
    ob.material_slots[0].material = mat_gummy(color)
    sub = ob.modifiers.new('sub', 'SUBSURF')
    sub.levels = 0
    sub.render_levels = 0
    return ob


def bear_lying(color, x, y, z=0.0, spin=0.0, scale=1.0, face_up=True, tilt=0.0):
    """Bear lying on its back (or front) on a surface at height z. Bear depth ~0.92*scale."""
    rx = -math.pi / 2 if face_up else math.pi / 2
    ob = bear(color, (0, 0, 0), (rx + tilt, 0, spin), scale)
    # thickness half ~ 0.46 * scale
    ob.location = (x, y, z + 0.44 * scale)
    return ob


def pouch(label_path, back_color=(1, 1, 1), width=2.0, height=2.8, thick=0.55,
          name='pouch', res=(40, 60)):
    """Stand-up pouch built from a grid; front face UV mapped to label."""
    nx, ny = res
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new('UVMap')

    def depth(u, v):
        # u in [0,1] across, v in [0,1] bottom->top
        side = max(0.0, 1 - (2 * u - 1) ** 2) ** 0.55
        if v > 0.88:
            top = 0.0
        elif v > 0.62:
            t = (v - 0.62) / 0.26
            top = (1 - t) ** 1.6 * 1.0
        else:
            top = 1.0
        bottom = 1.0 + 0.25 * max(0, (0.18 - v) / 0.18)
        return thick * 0.5 * side * top * bottom

    grids = {}
    uvmap = {}
    for face_sign in (-1, 1):  # -1 = front (towards -y), +1 = back
        verts = []
        for j in range(ny + 1):
            row = []
            for i in range(nx + 1):
                u, v = i / nx, j / ny
                x = (u - 0.5) * width * (1 - 0.06 * (1 - v))
                d = depth(u, v)
                vert = bm.verts.new((x, face_sign * d, v * height))
                uvmap[vert] = (u if face_sign == -1 else 1 - u, v)
                row.append(vert)
            verts.append(row)
        grids[face_sign] = verts
    for fs in (-1, 1):
        g = grids[fs]
        for j in range(ny):
            for i in range(nx):
                q = [g[j][i], g[j][i + 1], g[j + 1][i + 1], g[j + 1][i]]
                if fs == 1:
                    q = q[::-1]
                f = bm.faces.new(q)
                f.material_index = 0 if fs == -1 else 1
                f.smooth = True
                for loop in f.loops:
                    loop[uv_layer].uv = uvmap[loop.vert]
    # bottom gusset: close with faces between front and back bottom rows
    for i in range(nx):
        q = [grids[-1][0][i + 1], grids[-1][0][i], grids[1][0][i], grids[1][0][i + 1]]
        f = bm.faces.new(q)
        f.material_index = 1
        for loop in f.loops:
            loop[uv_layer].uv = (0.5, 0.02)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    link(ob)
    me.materials.append(mat_image(name + '_front', label_path))
    me.materials.append(mat_image(name + '_back', label_path))
    ob.modifiers.new('ws', 'WEIGHTED_NORMAL') if False else None
    return ob


def cake_stand(color=(0.95, 0.35, 0.06), loc=(0, 0, 0), plate_r=1.6, h=1.0):
    m = mat_simple('stand', color, rough=0.18, coat=0.6)
    parts = []
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=plate_r * 0.55, depth=0.12,
                                        location=(loc[0], loc[1], loc[2] + 0.06))
    parts.append(bpy.context.active_object)
    bpy.ops.mesh.primitive_cone_add(vertices=96, radius1=plate_r * 0.45, radius2=0.16, depth=h * 0.5,
                                    location=(loc[0], loc[1], loc[2] + 0.12 + h * 0.25))
    parts.append(bpy.context.active_object)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=0.16, depth=h * 0.5,
                                        location=(loc[0], loc[1], loc[2] + 0.12 + h * 0.75))
    parts.append(bpy.context.active_object)
    bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=plate_r, depth=0.1,
                                        location=(loc[0], loc[1], loc[2] + 0.12 + h + 0.05))
    parts.append(bpy.context.active_object)
    for p in parts:
        p.data.materials.append(m)
        bev = p.modifiers.new('bev', 'BEVEL')
        bev.width = 0.03
        bev.segments = 3
        bpy.ops.object.shade_smooth()
    return loc[2] + 0.12 + h + 0.1  # top surface height


def plane(size, loc, mat, rot=(0, 0, 0), name='plane'):
    bpy.ops.mesh.primitive_plane_add(size=size, location=loc, rotation=rot)
    ob = bpy.context.active_object
    ob.name = name
    ob.data.materials.append(mat)
    return ob


def camera(loc, target, lens=50, dof=None, fstop=2.8):
    cam_data = bpy.data.cameras.new('cam')
    cam_data.lens = lens
    cam = bpy.data.objects.new('cam', cam_data)
    link(cam)
    cam.location = loc
    d = Vector(target) - Vector(loc)
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    if dof:
        cam_data.dof.use_dof = True
        cam_data.dof.focus_distance = dof
        cam_data.dof.aperture_fstop = fstop
    bpy.context.scene.camera = cam
    return cam


def sun(rot, strength=4.0, angle=2.0, color=(1, 0.97, 0.92)):
    l = bpy.data.lights.new('sun', 'SUN')
    l.energy = strength
    l.angle = math.radians(angle)
    l.color = color
    ob = bpy.data.objects.new('sun', l)
    ob.rotation_euler = [math.radians(a) for a in rot]
    link(ob)
    return ob


def area(loc, target, power=500, size=4, color=(1, 1, 1)):
    l = bpy.data.lights.new('area', 'AREA')
    l.energy = power
    l.size = size
    l.color = color
    ob = bpy.data.objects.new('area', l)
    ob.location = loc
    d = Vector(target) - Vector(loc)
    ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    link(ob)
    return ob


def render(path, w, h, samples=64, transparent=False):
    sc = bpy.context.scene
    sc.render.resolution_x = w
    sc.render.resolution_y = h
    sc.render.resolution_percentage = 100
    sc.cycles.samples = samples
    sc.render.film_transparent = transparent
    sc.render.image_settings.color_mode = 'RGBA' if transparent else 'RGB'
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


def cyclorama(mat, radius=3.0, back=4.0, depth=30, width=60, height=25, segs=24):
    """Floor that curves seamlessly into a back wall at y=back."""
    bm = bmesh.new()
    prof = [(-depth, 0.0)]
    y0 = back - radius
    prof.append((y0, 0.0))
    for i in range(1, segs + 1):
        a = (math.pi / 2) * i / segs
        prof.append((y0 + radius * math.sin(a), radius - radius * math.cos(a)))
    prof.append((back, height))
    rows = []
    for x in (-width / 2, width / 2):
        rows.append([bm.verts.new((x, y, z)) for y, z in prof])
    for i in range(len(prof) - 1):
        f = bm.faces.new([rows[0][i], rows[1][i], rows[1][i + 1], rows[0][i + 1]])
        f.smooth = True
    me = bpy.data.meshes.new('cyc')
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new('cyc', me)
    link(ob)
    me.materials.append(mat)
    return ob
