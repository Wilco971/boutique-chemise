"""
GUMBOUM — script maître de génération des visuels (Blender + Cycles)
====================================================================

Un seul script pour tous les visuels de la marque. Les trois formules (BEAUTÉ,
SOMMEIL, ÉNERGIE) sont des VARIANTES du même code : elles ne diffèrent que par
les paramètres du dictionnaire FORMULES ci-dessous (couleur des gummies, de la
rim light, du fond et de l'étiquette, nom de la formule).

Lancement
---------
  Dans Blender :   blender -b -P regenerer.py -- --visuel heros --formule beaute
  Avec le module bpy (pip install bpy) :   python3 regenerer.py --visuel heros --formule beaute

Options
-------
  --visuel    heros | levitation | boum | macro | scene | etiquettes | blend
  --formule   beaute | sommeil | energie         (inutile pour boum et blend)
  --res       LARGEURxHAUTEUR   (défaut : 2160x3840, maître 9:16 recadré ensuite)
  --samples   échantillons Cycles (défaut selon le visuel)
  --cadre     9x16 (défaut) | 1x1 (macro : cadrage plus large pour le carré réseaux)
  --frames    début-fin pour la boucle de lévitation (défaut 1-144, 24 i/s = 6 s)
  --sortie    dossier de sortie (défaut : ./rendus)

  --visuel blend construit toutes les scènes et enregistre gumboum-visuels.blend.

Réglages faciles
----------------
  - Couleurs : dictionnaire FORMULES et constantes MARQUE_*.
  - Lévitation : AMPLITUDE_LEVITATION, ANNEAUX (rayon, inclinaison, nombre, sens).
  - Rythme de la boucle : DUREE_BOUCLE_S, IPS.
  - Angles de caméra : fonctions construire_*  (appel camera(...)).
"""
import bpy, bmesh, math, os, sys, random, argparse
import numpy as np
from mathutils import Vector, Euler, Matrix

ICI = os.path.dirname(os.path.abspath(__file__))
SOURCES = os.path.join(ICI, 'sources')

# --------------------------------------------------------------------------- couleurs
MARQUE_TURQUOISE = '#5eebdb'        # turquoise de la boutique (--teal)
MARQUE_TURQUOISE_PROFOND = '#0c6f74'
MARQUE_VIOLET = '#8a3ae0'           # violet de contraste de la boutique (--purple)
MARQUE_ENCRE = '#0d4a44'            # vert foncé de la boutique (--ink)

FORMULES = {
    'beaute': dict(nom='BEAUTÉ', gummy='#ff4f6d', sss=(1.0, 0.32, 0.36), rim='#ff6a86',
                   etiq_haut='#ff9e9a', etiq_bas='#ff4f7a', etiq_fonce='#c8284f', bouchon='#ff5a7e',
                   fond_haut='#ffd3cf', fond_bas='#ff8c96', bokeh='#fff1ec'),
    'sommeil': dict(nom='SOMMEIL', gummy='#6a24e0', sss=(0.6, 0.28, 1.0), rim='#9a6bff',
                    etiq_haut='#7b4ae0', etiq_bas='#2b0e6e', etiq_fonce='#1b0750', bouchon='#3d1690',
                    fond_haut='#3a1690', fond_bas='#12052e', bokeh='#c9b6ff'),
    'energie': dict(nom='ÉNERGIE', gummy='#ff8a00', sss=(1.0, 0.55, 0.12), rim='#ffb21a',
                    etiq_haut='#ffd23a', etiq_bas='#ff7a00', etiq_fonce='#c85000', bouchon='#ff8a12',
                    fond_haut='#ffe27a', fond_bas='#ff9a1f', bokeh='#fffbe6'),
}
# pot du visuel signature BOUM : gummies des trois formules mélangés -> étiquette aux couleurs de la marque,
# sans nom de formule (hypothèse documentée dans MANIFEST.md)
MARQUE = dict(nom='', gummy='#5eebdb', sss=(0.3, 1.0, 0.9), rim='#5eebdb',
              etiq_haut='#8ff3e8', etiq_bas='#14a99f', etiq_fonce='#0b6f6a', bouchon='#14a99f',
              fond_haut=MARQUE_TURQUOISE, fond_bas=MARQUE_TURQUOISE_PROFOND, bokeh='#e6fffb')

# --------------------------------------------------------------------------- animation
IPS = 24
DUREE_BOUCLE_S = 6
AMPLITUDE_LEVITATION = 0.14        # unités Blender (1 unité ≈ 5 cm ; pot ≈ 14 cm)
# anneaux de gummies : (nombre, rayon, inclinaison X°, rotation Z°, hauteur centre, crans par boucle)
ANNEAUX = [(8, 2.45, 27, 0, 2.3, 2), (6, 1.75, -38, 25, 3.0, -2)]
TAILLE_GUMMY = 0.26
QUALITE_MACRO = False   # True : subsurface random walk + cristaux de sucre transmissifs (gros plans)


def hexlin(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


def hex4(h):
    return (*hexlin(h), 1.0)


# --------------------------------------------------------------------------- scènes
def nouvelle_scene(nom):
    if nom in bpy.data.scenes:
        bpy.data.scenes.remove(bpy.data.scenes[nom])
    sc = bpy.data.scenes.new(nom)
    sc.render.engine = 'CYCLES'
    c = sc.cycles
    c.device = 'CPU'
    c.use_adaptive_sampling = True
    c.adaptive_threshold = 0.03
    c.use_denoising = True
    c.denoiser = 'OPENIMAGEDENOISE'
    c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    c.denoising_prefilter = 'ACCURATE'
    c.max_bounces = 8
    c.diffuse_bounces = 2
    c.glossy_bounces = 3
    c.transmission_bounces = 6
    c.transparent_max_bounces = 8
    c.volume_bounces = 0
    c.caustics_reflective = False
    c.caustics_refractive = False
    c.blur_glossy = 1.0
    c.sample_clamp_indirect = 8.0
    c.sample_clamp_direct = 0.0
    sc.view_settings.view_transform = 'Standard'
    sc.view_settings.look = 'None'
    sc.view_settings.exposure = -0.35
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_depth = '8'
    sc.render.film_transparent = False
    sc.render.filter_size = 1.2
    sc.frame_start, sc.frame_end = 1, 1
    sc.render.fps = IPS
    return sc


def lier(sc, ob):
    sc.collection.objects.link(ob)
    return ob


def reglages(sc, res, samples, transparent=False):
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.cycles.samples = samples
    sc.render.film_transparent = transparent
    sc.render.image_settings.color_mode = 'RGBA' if transparent else 'RGB'


def rendre(sc, chemin, frame=None):
    sc.render.filepath = chemin
    if frame is not None:
        sc.frame_set(frame)
    bpy.ops.render.render(write_still=True, scene=sc.name)


def camera(sc, loc, cible, lens=50, dof=None, fstop=4.0, capteur=36.0):
    cd = bpy.data.cameras.new('cam_' + sc.name)
    cd.lens = lens
    cd.sensor_width = capteur
    cd.sensor_fit = 'HORIZONTAL'
    ob = lier(sc, bpy.data.objects.new('cam_' + sc.name, cd))
    ob.location = loc
    ob.rotation_euler = (Vector(cible) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    if dof:
        cd.dof.use_dof = True
        cd.dof.focus_distance = dof
        cd.dof.aperture_fstop = fstop
        cd.dof.aperture_blades = 7
        cd.dof.aperture_rotation = 0.3
    sc.camera = ob
    return ob


def lumiere(sc, nom, kind, loc, cible, puissance, couleur='#ffffff', taille=(2, 2), forme='RECTANGLE',
            spot=None, ombre=True):
    ld = bpy.data.lights.new(nom, kind)
    ld.use_shadow = ombre
    ld.energy = puissance
    ld.color = hexlin(couleur) if isinstance(couleur, str) else couleur
    if kind == 'AREA':
        ld.shape = forme
        ld.size, ld.size_y = taille
    if kind == 'SPOT' and spot:
        ld.spot_size = math.radians(spot)
        ld.spot_blend = 0.6
        ld.shadow_soft_size = taille[0]
    if kind == 'POINT':
        ld.shadow_soft_size = taille[0]
    ob = lier(sc, bpy.data.objects.new(nom, ld))
    ob.location = loc
    ob.rotation_euler = (Vector(cible) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return ob


def eclairage_studio(sc, rim, cible=(0, 0, 2.2), k=1.0):
    """Éclairage 3 points + rim light colorée (signature GUMBOUM)."""
    cx, cy, cz = cible
    lumiere(sc, 'cle', 'AREA', (cx - 6 * k, cy - 7 * k, cz + 6 * k), cible, 760 * k * k, '#fff6ec', (5 * k, 4 * k))
    lumiere(sc, 'debouchage', 'AREA', (cx + 7 * k, cy - 6 * k, cz + 1 * k), cible, 240 * k * k, '#f4fbff', (6 * k, 6 * k), ombre=False)
    lumiere(sc, 'rim_gauche', 'AREA', (cx - 5 * k, cy + 5.5 * k, cz + 2.5 * k), cible, 3200 * k * k, rim, (1.4 * k, 7 * k), ombre=False)
    lumiere(sc, 'rim_droite', 'AREA', (cx + 5 * k, cy + 5.5 * k, cz + 3.5 * k), cible, 2600 * k * k, rim, (1.4 * k, 7 * k), ombre=False)
    lumiere(sc, 'dessus', 'AREA', (cx, cy + 1 * k, cz + 8 * k), cible, 300 * k * k, '#ffffff', (4 * k, 4 * k))


# --------------------------------------------------------------------------- HDRI studio
def hdri_studio():
    """HDRI de studio généré (softboxes) : sert aux reflets du pot et des gummies."""
    if 'hdri_studio' in bpy.data.images:
        return bpy.data.images['hdri_studio']
    W, H = 2048, 1024
    u = (np.arange(W) + 0.5) / W
    v = (np.arange(H) + 0.5) / H
    az = (u - 0.5) * 360.0                      # azimut en degrés
    el = (v - 0.5) * 180.0                      # élévation (bas -> haut)
    AZ, EL = np.meshgrid(az, el)
    img = np.where(EL > 0, 0.05 + 0.05 * (EL / 90), 0.035).astype(np.float32)
    img += 0.08 * np.exp(-(EL / 12) ** 2)       # horizon légèrement clair

    def boite(a0, e0, la, ha, val, doux=4.0):
        da = (AZ - a0 + 180) % 360 - 180
        mx = 1 / (1 + np.exp((np.abs(da) - la / 2) / doux * 4))
        my = 1 / (1 + np.exp((np.abs(EL - e0) - ha / 2) / doux * 4))
        return val * mx * my

    img = img + boite(-50, 32, 46, 34, 9.0) + boite(65, 12, 16, 56, 6.0) + boite(-110, 15, 12, 50, 4.5)
    img = img + boite(0, 80, 360, 18, 3.5, 6) + boite(170, 25, 30, 30, 3.0) + boite(115, 40, 20, 20, 2.0)
    rgba = np.dstack([img, img * 0.99, img * 0.97, np.ones_like(img)]).astype(np.float32)
    im = bpy.data.images.new('hdri_studio', W, H, alpha=False, float_buffer=True)
    im.pixels.foreach_set(rgba.ravel())
    chemin = os.path.join(SOURCES, 'hdri-studio-gumboum.exr')
    im.filepath_raw = chemin
    im.file_format = 'OPEN_EXR'
    im.save()
    return im


def monde(sc, fond_camera, force_hdri=0.7, fond_vu_par_transmission=True, degrade=None):
    """Monde : la caméra (et la transmission) voient le fond de marque, les reflets voient le studio."""
    w = bpy.data.worlds.new('monde_' + sc.name)
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputWorld')
    env = nt.nodes.new('ShaderNodeTexEnvironment')
    env.image = hdri_studio()
    bg_h = nt.nodes.new('ShaderNodeBackground')
    bg_h.inputs['Strength'].default_value = force_hdri
    nt.links.new(env.outputs['Color'], bg_h.inputs['Color'])
    bg_f = nt.nodes.new('ShaderNodeBackground')
    if degrade:
        # dégradé radial (coordonnées fenêtre) : centre clair -> bords foncés
        tc = nt.nodes.new('ShaderNodeTexCoord')
        mp = nt.nodes.new('ShaderNodeMapping')
        mp.inputs['Location'].default_value = (-0.5, -0.5, 0)
        mp.inputs['Scale'].default_value = (1.0, 1.6, 1)
        gr = nt.nodes.new('ShaderNodeTexGradient')
        gr.gradient_type = 'SPHERICAL'
        ramp = nt.nodes.new('ShaderNodeValToRGB')
        ramp.color_ramp.elements[0].color = hex4(degrade[1])
        ramp.color_ramp.elements[1].color = hex4(degrade[0])
        ramp.color_ramp.elements[1].position = 0.85
        nt.links.new(tc.outputs['Window'], mp.inputs['Vector'])
        nt.links.new(mp.outputs['Vector'], gr.inputs['Vector'])
        nt.links.new(gr.outputs['Fac'], ramp.inputs['Fac'])
        nt.links.new(ramp.outputs['Color'], bg_f.inputs['Color'])
    else:
        bg_f.inputs['Color'].default_value = hex4(fond_camera)
    bg_f.inputs['Strength'].default_value = 1.0
    lp = nt.nodes.new('ShaderNodeLightPath')
    mx = nt.nodes.new('ShaderNodeMixShader')
    if fond_vu_par_transmission:
        mm = nt.nodes.new('ShaderNodeMath')
        mm.operation = 'MAXIMUM'
        nt.links.new(lp.outputs['Is Camera Ray'], mm.inputs[0])
        nt.links.new(lp.outputs['Is Transmission Ray'], mm.inputs[1])
        nt.links.new(mm.outputs[0], mx.inputs['Fac'])
    else:
        nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs['Fac'])
    nt.links.new(bg_h.outputs[0], mx.inputs[1])
    nt.links.new(bg_f.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs['Surface'])
    return w


# --------------------------------------------------------------------------- matériaux
_MATS = {}


def mat_plastique(nom, couleur='#ffffff', rugo=0.22, vernis=0.6):
    if nom in _MATS:
        return _MATS[nom]
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = hex4(couleur)
    p.inputs['Roughness'].default_value = rugo
    p.inputs['Coat Weight'].default_value = vernis
    p.inputs['Coat Roughness'].default_value = 0.06
    p.inputs['Subsurface Weight'].default_value = 0.08
    p.inputs['Subsurface Scale'].default_value = 0.02
    _MATS[nom] = m
    return m


def mat_etiquette(img):
    nom = 'etiquette_' + img.name
    if nom in _MATS:
        return _MATS[nom]
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes['Principled BSDF']
    tx = nt.nodes.new('ShaderNodeTexImage')
    tx.image = img
    tx.interpolation = 'Cubic'
    nt.links.new(tx.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.62         # étiquette mate veloutée
    p.inputs['Sheen Weight'].default_value = 0.25
    p.inputs['Sheen Roughness'].default_value = 0.5
    _MATS[nom] = m
    return m


def mat_gummy(cle, f, taille):
    """Gummy translucide : subsurface random walk + légère transmission + variations de teinte."""
    nom = f'gummy_{cle}_{taille:.3f}_{int(QUALITE_MACRO)}'
    if nom in _MATS:
        return _MATS[nom]
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes['Principled BSDF']
    p.subsurface_method = 'RANDOM_WALK' if QUALITE_MACRO else 'BURLEY'
    base = Vector(hexlin(f['gummy']))
    tc = nt.nodes.new('ShaderNodeTexCoord')
    nz = nt.nodes.new('ShaderNodeTexNoise')
    nz.inputs['Scale'].default_value = 2.2
    nz.inputs['Detail'].default_value = 3.0
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (*(base * 0.78), 1)
    ramp.color_ramp.elements[1].color = (*[min(1, c * 1.12 + 0.02) for c in base], 1)
    ramp.color_ramp.elements[0].position = 0.35
    ramp.color_ramp.elements[1].position = 0.68
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    nt.links.new(nz.outputs['Fac'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Subsurface Weight'].default_value = 1.0
    p.inputs['Subsurface Radius'].default_value = f['sss']
    p.inputs['Subsurface Scale'].default_value = 0.3 * taille
    p.inputs['Subsurface Anisotropy'].default_value = 0.4
    p.inputs['Transmission Weight'].default_value = 0.32
    p.inputs['Roughness'].default_value = 0.3
    p.inputs['IOR'].default_value = 1.45
    p.inputs['Coat Weight'].default_value = 0.5
    p.inputs['Coat Roughness'].default_value = 0.09
    # micro-relief de surface (pas de « plastique parfait »)
    bp = nt.nodes.new('ShaderNodeBump')
    nz2 = nt.nodes.new('ShaderNodeTexNoise')
    nz2.inputs['Scale'].default_value = 60.0 / max(taille, 0.05)
    nz2.inputs['Detail'].default_value = 4
    bp.inputs['Strength'].default_value = 0.12
    nt.links.new(tc.outputs['Object'], nz2.inputs['Vector'])
    nt.links.new(nz2.outputs['Fac'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], p.inputs['Normal'])
    _MATS[nom] = m
    return m


def mat_sucre():
    nom = 'sucre_macro' if QUALITE_MACRO else 'sucre'
    if nom in _MATS:
        return _MATS[nom]
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (0.98, 0.98, 0.97, 1)
    p.inputs['Roughness'].default_value = 0.06 if QUALITE_MACRO else 0.1
    p.inputs['Transmission Weight'].default_value = 0.85 if QUALITE_MACRO else 0.25
    p.inputs['IOR'].default_value = 1.54
    _MATS[nom] = m
    return m


def mat_bulle():
    if 'bulle' in _MATS:
        return _MATS['bulle']
    m = bpy.data.materials.new('bulle')
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.remove(nt.nodes['Principled BSDF'])
    g = nt.nodes.new('ShaderNodeBsdfGlass')
    g.inputs['IOR'].default_value = 1 / 1.45      # air piégé dans la gélatine de pectine
    g.inputs['Roughness'].default_value = 0.0
    nt.links.new(g.outputs[0], nt.nodes['Material Output'].inputs['Surface'])
    _MATS['bulle'] = m
    return m


def mat_emission(nom, couleur, force=1.0):
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.remove(nt.nodes['Principled BSDF'])
    e = nt.nodes.new('ShaderNodeEmission')
    e.inputs['Color'].default_value = hex4(couleur) if isinstance(couleur, str) else couleur
    e.inputs['Strength'].default_value = force
    nt.links.new(e.outputs[0], nt.nodes['Material Output'].inputs['Surface'])
    return m


# --------------------------------------------------------------------------- géométrie
def mesh_bm(nom, bm):
    me = bpy.data.meshes.new(nom)
    bm.to_mesh(me)
    bm.free()
    return me


_OURS = {}


def ours_mesh(resolution=0.03):
    """Gummy en forme d'ourson, modelé en métaballes puis converti en maillage."""
    if resolution in _OURS:
        return _OURS[resolution]
    atelier = bpy.context.scene
    mb = bpy.data.metaballs.new('ours_mb')
    mb.resolution = mb.render_resolution = resolution
    mb.threshold = 0.6
    ob = bpy.data.objects.new('ours_mb', mb)
    atelier.collection.objects.link(ob)

    def el(co, r, s=(1, 1, 1), neg=False, raid=2.0, rot=None):
        e = mb.elements.new(type='ELLIPSOID')
        e.co, e.radius = co, r
        e.size_x, e.size_y, e.size_z = s
        e.use_negative, e.stiffness = neg, raid
        if rot:
            e.rotation = Euler(rot).to_quaternion()

    el((0, 0, 1.45), 0.8, (1.0, 0.7, 0.85))
    for sx in (-1, 1):
        el((sx * 0.35, 0.0, 1.84), 0.38, (1, 0.62, 1))
        el((sx * 0.47, -0.1, 0.98), 0.4, (0.85, 0.68, 1.15), rot=(0.25, sx * 0.55, 0))
        el((sx * 0.3, -0.04, 0.27), 0.48, (0.9, 0.74, 0.95))
        el((sx * 0.31, -0.2, 0.13), 0.3, (1, 0.9, 0.7))
        el((sx * 0.15, -0.36, 1.56), 0.07, neg=True, raid=1.6)
    el((0, -0.24, 1.35), 0.36, (1.15, 0.7, 0.8))
    el((0, 0, 0.72), 0.88, (0.95, 0.68, 1.05))
    el((0, -0.42, 1.41), 0.06, (1.3, 1, 0.8), neg=True, raid=1.6)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    me.name = f'ours_{resolution}'
    bpy.data.objects.remove(ob)
    bpy.data.metaballs.remove(mb)
    # centre géométrique à l'origine (rotation propre en orbite)
    zs = [v.co.z for v in me.vertices]
    zc = (min(zs) + max(zs)) / 2
    for v in me.vertices:
        v.co.z -= zc
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(None)
    _OURS[resolution] = me
    return me


def cristal():
    """Cristal de sucre (instancié des milliers de fois)."""
    nom = 'cristal_sucre_macro' if QUALITE_MACRO else 'cristal_sucre'
    if nom in bpy.data.objects:
        return bpy.data.objects[nom]
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
    for v in bm.verts:
        v.co.x *= 1.0
        v.co.y *= 0.82
        v.co.z *= 0.62
    me = mesh_bm(nom, bm)
    me.materials.append(mat_sucre())
    ob = bpy.data.objects.new(nom, me)
    return ob


def gummy(sc, f, cle, loc=(0, 0, 0), rot=(0, 0, 0), taille=TAILLE_GUMMY, sucre=500, bulles=0,
          resolution=0.03, graine=0, nom=None):
    me = ours_mesh(resolution)
    ob = lier(sc, bpy.data.objects.new(nom or f'gummy_{cle}', me))
    ob.location, ob.rotation_euler = loc, rot
    ob.scale = (taille,) * 3
    ob.material_slots[0].link = 'OBJECT'
    ob.material_slots[0].material = mat_gummy(cle, f, taille)
    if sucre:
        cr = cristal()
        if cr.name not in sc.collection.objects:
            lier(sc, cr)
            cr.hide_render = True
            cr.location = (0, 0, -100)
        md = ob.modifiers.new('enrobage_sucre', 'PARTICLE_SYSTEM')
        ps = md.particle_system
        ps.seed = graine
        st = ps.settings
        st.type = 'HAIR'
        st.count = sucre
        st.hair_length = 1.0
        st.emit_from = 'FACE'
        st.distribution = 'RAND'
        st.use_emit_random = True
        st.use_even_distribution = True
        st.render_type = 'OBJECT'
        st.instance_object = cr
        st.particle_size = 0.022 * taille
        st.size_random = 0.75
        st.use_advanced_hair = True
        st.use_rotations = True
        st.rotation_mode = 'NOR'
        st.rotation_factor_random = 1.0
        st.phase_factor_random = 2.0
        st.use_scale_instance = False
        ob.show_instancer_for_render = True
    if bulles:
        rnd = random.Random(graine + 77)
        mb = mat_bulle()
        for i in range(bulles):
            # points à l'intérieur du ventre et de la tête (repère local de l'ours)
            if rnd.random() < 0.65:
                p = Vector((rnd.uniform(-0.32, 0.32), rnd.uniform(-0.18, 0.16), rnd.uniform(-0.65, 0.05)))
            else:
                p = Vector((rnd.uniform(-0.3, 0.3), rnd.uniform(-0.16, 0.14), rnd.uniform(0.45, 0.75)))
            bm = bmesh.new()
            bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=rnd.uniform(0.012, 0.035))
            bme = mesh_bm('bulle', bm)
            for pp in bme.polygons:
                pp.use_smooth = True
            bme.materials.append(mb)
            bo = lier(sc, bpy.data.objects.new('bulle', bme))
            bo.parent = ob
            bo.location = p
    return ob


def pot(sc, etiq_img, ouvert=False, nom='pot', couleur_bouchon='#ffffff', dessus_img=None):
    """Pot standard : cylindre droit, large bouchon à visser, étiquette pleine hauteur."""
    R, H = 1.0, 2.2
    blanc = mat_plastique('plastique_pot', '#fbfbf8', 0.2, 0.5)
    racine = lier(sc, bpy.data.objects.new(nom, None))
    # corps
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=128, radius1=R, radius2=R, depth=H)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, H / 2))
    if ouvert:
        haut = [f for f in bm.faces if f.calc_center_median().z > H - 1e-4 and len(f.verts) > 4]
        bmesh.ops.delete(bm, geom=haut, context='FACES')
    corps = lier(sc, bpy.data.objects.new(nom + '_corps', mesh_bm(nom + '_corps', bm)))
    for p in corps.data.polygons:
        p.use_smooth = True
    corps.data.materials.append(blanc)
    if ouvert:
        so = corps.modifiers.new('epaisseur', 'SOLIDIFY')
        so.thickness = 0.05
        so.offset = -1
    bv = corps.modifiers.new('arrondi', 'BEVEL')
    bv.width, bv.segments, bv.limit_method = 0.07, 5, 'ANGLE'
    bv.harden_normals = True
    corps.parent = racine
    # col fileté (visible quand le pot est ouvert)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=not ouvert, segments=128, radius1=0.84, radius2=0.84, depth=0.26)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, H + 0.13))
    if ouvert:
        pass
    col = lier(sc, bpy.data.objects.new(nom + '_col', mesh_bm(nom + '_col', bm)))
    for p in col.data.polygons:
        p.use_smooth = True
    col.data.materials.append(blanc)
    if ouvert:
        so = col.modifiers.new('epaisseur', 'SOLIDIFY')
        so.thickness = 0.05
        so.offset = -1
        # filets
        for k in range(2):
            bm = bmesh.new()
            bmesh.ops.create_circle(bm, cap_ends=False, segments=96, radius=0.86)
            tm = lier(sc, bpy.data.objects.new('filet', mesh_bm('filet', bm)))
            sk = tm.modifiers.new('tube', 'SKIN')
            tm.location = (0, 0, H + 0.07 + 0.1 * k)
            tm.rotation_euler = (0.03, 0.02 * k, 0)
            tm.data.materials.append(blanc)
            for v in tm.data.skin_vertices[0].data:
                v.radius = (0.022, 0.022)
            sb = tm.modifiers.new('lisse', 'SUBSURF')
            sb.levels = sb.render_levels = 1
            tm.parent = racine
    col.parent = racine
    # étiquette pleine hauteur (enveloppe cylindrique, UV : u = angle, v = hauteur)
    z0, z1, n = 0.16, H - 0.12, 256
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new('UVMap')
    anneau = []
    for i in range(n + 1):
        a = 2 * math.pi * i / n
        x, y = math.sin(a) * (R + 0.004), -math.cos(a) * (R + 0.004)
        anneau.append((bm.verts.new((x, y, z0)), bm.verts.new((x, y, z1)), i / n))
    for i in range(n):
        (b0, h0, u0), (b1, h1, u1) = anneau[i], anneau[i + 1]
        fc = bm.faces.new((b0, b1, h1, h0))
        fc.smooth = True
        for lp, (uu, vv) in zip(fc.loops, ((u0, 0), (u1, 0), (u1, 1), (u0, 1))):
            lp[uv].uv = ((uu + 0.5) % 1.0 if uu not in (0, 1) else (0.5 if uu == 0 else 1.5) % 1.0, vv)
    # recalcul propre des u (couture à l'arrière)
    for fc in bm.faces:
        cu = math.atan2(fc.calc_center_median().x, -fc.calc_center_median().y)
        for lp in fc.loops:
            vu = math.atan2(lp.vert.co.x, -lp.vert.co.y) / (2 * math.pi) + 0.5
            if cu > 2.5 and vu < 0.25:
                vu += 1.0
            if cu < -2.5 and vu > 0.75:
                vu -= 1.0
            lp[uv].uv = (vu, lp[uv].uv[1])
    et = lier(sc, bpy.data.objects.new(nom + '_etiquette', mesh_bm(nom + '_etiquette', bm)))
    et.data.materials.append(mat_etiquette(etiq_img))
    et.parent = racine
    # bouchon cranté
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=192, radius1=R + 0.04, radius2=R + 0.04,
                          depth=0.6)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, 0.3))
    for v in bm.verts:
        r = math.hypot(v.co.x, v.co.y)
        if r > R and 0.06 < v.co.z < 0.54:
            pass
    side = [v for v in bm.verts if math.hypot(v.co.x, v.co.y) > R]
    for v in side:
        a = math.atan2(v.co.y, v.co.x)
        k = round(a / (2 * math.pi) * 192)
        if k % 2 == 0:
            v.co.x *= 0.985
            v.co.y *= 0.985
    bouchon = lier(sc, bpy.data.objects.new(nom + '_bouchon', mesh_bm(nom + '_bouchon', bm)))
    for p in bouchon.data.polygons:
        p.use_smooth = True
    bouchon.data.materials.append(mat_plastique('bouchon_' + couleur_bouchon, couleur_bouchon, 0.55, 0.0))   # mat, assorti à l'étiquette
    if dessus_img is not None:
        bm = bmesh.new()
        uvl = bm.loops.layers.uv.new('UVMap')
        res = bmesh.ops.create_circle(bm, cap_ends=True, segments=128, radius=0.93)
        for fc in bm.faces:
            for lp in fc.loops:
                lp[uvl].uv = (lp.vert.co.x / 1.86 + 0.5, lp.vert.co.y / 1.86 + 0.5)
        bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, 0.6015))
        disque = lier(sc, bpy.data.objects.new(nom + '_dessus', mesh_bm(nom + '_dessus', bm)))
        m = bpy.data.materials.get('dessus_' + dessus_img.name)
        if m is None:
            m = bpy.data.materials.new('dessus_' + dessus_img.name)
            m.use_nodes = True
            tx = m.node_tree.nodes.new('ShaderNodeTexImage')
            tx.image = dessus_img
            pr = m.node_tree.nodes['Principled BSDF']
            m.node_tree.links.new(tx.outputs['Color'], pr.inputs['Base Color'])
            pr.inputs['Roughness'].default_value = 0.55
        disque.data.materials.append(m)
        disque.parent = bouchon
    bv = bouchon.modifiers.new('arrondi', 'BEVEL')
    bv.width, bv.segments, bv.limit_method = 0.06, 4, 'ANGLE'
    bv.angle_limit = math.radians(50)
    bv.harden_normals = True
    if ouvert:
        bouchon.parent = None
    else:
        bouchon.location = (0, 0, H - 0.02)
        bouchon.parent = racine
    return racine, bouchon


# --------------------------------------------------------------------------- étiquettes
def frise_gummies(nom, cles, chemin, n=4, samples=32):
    """Rendu Cycles d'une rangée de gummies (fond transparent) pour l'illustration de l'étiquette."""
    sc = nouvelle_scene('frise_' + nom)
    reglages(sc, (1500, 475), samples, transparent=True)
    monde(sc, '#ffffff', 0.9, fond_vu_par_transmission=False)
    pas = 1.62
    rnd = random.Random(len(nom))
    for i in range(n):
        cle = cles[i % len(cles)]
        x = (i - (n - 1) / 2) * pas
        gummy(sc, FORMULES[cle], cle, (x, 0, 0), (math.radians(rnd.uniform(-6, 6)), math.radians((-1) ** i * rnd.uniform(6, 14)), math.radians(rnd.uniform(-14, 14))),
              taille=1.0, sucre=1800, graine=30 + i, nom=f'frise_{i}')
    cd = bpy.data.cameras.new('cam_frise')
    cd.type = 'ORTHO'
    cd.ortho_scale = pas * n + 0.6
    cam = lier(sc, bpy.data.objects.new('cam_frise', cd))
    cam.location, cam.rotation_euler = (0, -10, 0), (math.radians(90), 0, 0)
    sc.camera = cam
    lumiere(sc, 'cle', 'AREA', (-4, -6, 5), (0, 0, 0), 900, '#ffffff', (5, 5))
    lumiere(sc, 'contre', 'AREA', (0, 5, 2), (0, 0, 0), 1400, '#ffffff', (6, 3))
    lumiere(sc, 'deb', 'AREA', (5, -5, -1), (0, 0, 0), 300, '#ffffff', (5, 5), ombre=False)
    rendre(sc, chemin)
    bpy.data.scenes.remove(sc)
    return chemin


def etiquette(cle, f):
    """Étiquette du pot (texture d'enroulement 4096×2048) + dessus du bouchon.
    Design 2D dans etiquettes_design.py (Pillow). Sans Pillow, on recharge les PNG de sources/."""
    chemin = os.path.join(SOURCES, f'etiquette-{cle}.png')
    dessus = os.path.join(SOURCES, f'bouchon-{cle}.png')
    try:
        sys.path[:0] = [ICI, SOURCES]
        import etiquettes_design as E
    except ImportError:
        E = None
    if E is not None:
        frise = os.path.join(SOURCES, f'frise-{cle}.png')
        if not os.path.exists(frise):
            frise_gummies(cle, [cle] if cle in FORMULES else list(FORMULES), frise, n=4 if cle in FORMULES else 5)
        E.etiquette_pot(chemin, f['nom'], f['etiq_haut'], f['etiq_bas'], f['etiq_fonce'], frise)
        E.dessus_bouchon(dessus, f['bouchon'])
    else:   # sans Pillow : textures livrées dans etiquettes/
        n = 'boum' if cle == 'marque' else cle
        chemin = os.path.join(ICI, 'etiquettes', f'gumboum-etiquette-{n}.png')
        dessus = os.path.join(ICI, 'etiquettes', f'gumboum-bouchon-{n}.png')
    img = bpy.data.images.load(chemin, check_existing=False)
    img.name = f'etiquette-{cle}'
    img.pack()
    im2 = bpy.data.images.load(dessus, check_existing=False)
    im2.name = f'bouchon-{cle}'
    im2.pack()
    return img


def pot_formule(sc, cle, f, ouvert=False):
    img = bpy.data.images.get(f'etiquette-{cle}') or etiquette(cle, f)
    return pot(sc, img, ouvert, nom='pot_' + cle, couleur_bouchon=f['bouchon'],
               dessus_img=bpy.data.images.get(f'bouchon-{cle}'))


# --------------------------------------------------------------------------- outils de pose
def anneau_pose(i, n, rayon, incl, rotz, zc, theta0):
    """Position et orientation d'un gummy sur un anneau incliné ; l'orientation ne dépend que
    de l'angle sur l'anneau, ce qui garantit une boucle parfaite."""
    th = theta0 + 2 * math.pi * i / n
    p = Vector((math.cos(th) * rayon, math.sin(th) * rayon, 0))
    p.rotate(Euler((math.radians(incl), 0, 0)))
    p.rotate(Euler((0, 0, math.radians(rotz))))
    p.z += zc
    rot = (0.45 * math.sin(th) + 0.35, 2 * th, th + 0.4 * math.cos(th))
    return p, rot


def cyclo(sc, mat, rayon=4.0, fond=6.0, profondeur=40, largeur=80, hauteur=40, seg=32):
    """Fond studio sans raccord : sol qui remonte en courbe vers le mur du fond."""
    bm = bmesh.new()
    prof = [(-profondeur, 0.0), (fond - rayon, 0.0)]
    for i in range(1, seg + 1):
        a = (math.pi / 2) * i / seg
        prof.append((fond - rayon + rayon * math.sin(a), rayon - rayon * math.cos(a)))
    prof.append((fond, hauteur))
    rangs = [[bm.verts.new((x, y, z)) for y, z in prof] for x in (-largeur / 2, largeur / 2)]
    for i in range(len(prof) - 1):
        f = bm.faces.new((rangs[0][i], rangs[1][i], rangs[1][i + 1], rangs[0][i + 1]))
        f.smooth = True
    ob = lier(sc, bpy.data.objects.new('cyclo', mesh_bm('cyclo', bm)))
    ob.data.materials.append(mat)
    return ob


def sol_ombre(sc, z=0.0, taille=60):
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=taille / 2)
    sol = lier(sc, bpy.data.objects.new('sol_ombre', mesh_bm('sol_ombre', bm)))
    sol.location.z = z
    sol.is_shadow_catcher = True
    sol.data.materials.append(mat_plastique('sol_neutre', '#d9d9d9', 0.7, 0))
    return sol


# --------------------------------------------------------------------------- 1. HÉROS + LÉVITATION
def construire_heros(cle, anime=False, produit=None, cles_gummies=None, nom=None, rim=None, echelle=1.0):
    """Packshot héros : produit en lévitation, gummies en orbite (deux anneaux inclinés).
    Variante sachet : produit = fonction qui pose le sachet, cles_gummies = mélange des formules."""
    f = FORMULES.get(cle, MARQUE)
    sc = nouvelle_scene(nom or f'heros_{cle}')
    monde(sc, MARQUE_TURQUOISE, 0.75)
    sol_ombre(sc)
    eclairage_studio(sc, rim or f['rim'], (0, 0, 2.3 * echelle))
    if produit is None:
        racine, _ = pot_formule(sc, cle, f)
    else:
        racine = produit(sc)
    racine.name = 'produit'
    base_z = 1.05
    racine.location = (0, 0, base_z)
    racine.rotation_euler = (0, 0, math.radians(-6))
    n_frames = IPS * DUREE_BOUCLE_S
    cles_gummies = cles_gummies or [cle]
    gummies = []
    for a, (n, r, inc, rz, zc, crans) in enumerate(ANNEAUX):
        g_ = math.gcd(n, abs(crans))          # couleurs répétées selon le cran de rotation : boucle sans saut
        for i in range(n):
            cg = cles_gummies[(i % g_ + a) % len(cles_gummies)]
            g = gummy(sc, FORMULES[cg], cg, taille=TAILLE_GUMMY, sucre=420, graine=7, nom=f'gummy_{cg}_{a}_{i}')
            gummies.append((g, a, i, n, r * echelle, inc, rz, zc * echelle, crans))
    sc.frame_start, sc.frame_end = 1, n_frames
    for fr in range(1, n_frames + 1 if anime else 2):
        t = (fr - 1) / n_frames
        racine.location.z = base_z + AMPLITUDE_LEVITATION * math.sin(2 * math.pi * t)
        if anime:
            racine.keyframe_insert('location', frame=fr)
        for g, a, i, n, r, inc, rz, zc, crans in gummies:
            sens = 1 if crans > 0 else -1
            theta0 = sens * 2 * math.pi * abs(crans) / n * t + (math.pi / 6 + 0.3 if a else math.pi / 8)
            p, rot = anneau_pose(i, n, r, inc, rz, zc + AMPLITUDE_LEVITATION * 0.6 * math.sin(2 * math.pi * t + 0.8), theta0)
            g.location, g.rotation_euler = p, rot
            if anime:
                g.keyframe_insert('location', frame=fr)
                g.keyframe_insert('rotation_euler', frame=fr)
    if anime:
        for ob in sc.objects:
            ad = ob.animation_data
            if ad and ad.action:
                for fc in _fcurves(ad):
                    for kp in fc.keyframe_points:
                        kp.interpolation = 'LINEAR'
    camera(sc, (0, -15.5 * echelle, 4.4 * echelle), (0, 0, 2.2 * echelle), lens=86, dof=15.7 * echelle, fstop=11)
    sc.frame_set(1)
    return sc


def descendants(ob):
    out = [ob]
    for c in ob.children:
        out += descendants(c)
    return out


def rendre_levitation(sc, dossier, res=(1080, 1350), samples=24):
    """Boucle de lévitation en 3 passes Cycles (produit, ombre, gummies) puis assemblage 2D.
    Le produit ne fait que monter et descendre : on le rend une fois, net et propre, et on le
    décale image par image ; les gummies (qui tournent autour) sont rendus image par image,
    masqués par le produit (holdout) là où ils passent derrière lui."""
    import json
    from bpy_extras.object_utils import world_to_camera_view
    os.makedirs(dossier, exist_ok=True)
    reglages(sc, res, samples, transparent=True)
    produit = descendants(sc.objects['produit'])
    gummies = [o for o in sc.objects if o.name.startswith('gummy_')]
    sol = sc.objects['sol_ombre']
    cam = sc.camera
    # passe A : produit seul (position de repos, image 1)
    sc.frame_set(1)
    for g in gummies:
        g.hide_render = True
    sol.hide_render = True
    rendre(sc, os.path.join(dossier, 'produit.png'), 1)
    # passe B : ombre portée seule (produit invisible à la caméra mais projetant son ombre)
    sol.hide_render = False
    for o in produit:
        o.visible_camera = False
    rendre(sc, os.path.join(dossier, 'ombre.png'), 1)
    # passe C : gummies image par image, le produit sert de masque
    sol.hide_render = True
    for o in produit:
        o.visible_camera = True
        o.is_holdout = True
    for g in gummies:
        g.hide_render = False
    decal = {}
    racine = sc.objects['produit']
    zc = [fc for fc in _fcurves(racine.animation_data) if fc.data_path == 'location' and fc.array_index == 2][0]
    for fr in range(sc.frame_start, sc.frame_end + 1):
        racine.location.z = zc.evaluate(fr)
        sc.view_layers[0].update()
        p = world_to_camera_view(sc, cam, racine.matrix_world.translation)
        decal[fr] = [(1 - p.y) * res[1], racine.location.z]
    racine.location.z = zc.evaluate(sc.frame_start)
    y0 = decal[sc.frame_start][0]
    with open(os.path.join(dossier, 'decalages.json'), 'w') as fh:
        json.dump({str(k): [v[0] - y0, v[1]] for k, v in decal.items()}, fh)
    sc.render.filepath = os.path.join(dossier, 'g_####')
    sc.render.use_persistent_data = True
    bpy.ops.render.render(animation=True, scene=sc.name)
    for o in produit:
        o.is_holdout = False


def _fcurves(ad):
    act = ad.action
    if hasattr(act, 'fcurves') and len(getattr(act, 'fcurves', [])):
        return list(act.fcurves)
    out = []
    for layer in getattr(act, 'layers', []):
        for strip in layer.strips:
            for cb in strip.channelbags:
                out.extend(cb.fcurves)
    return out


# --------------------------------------------------------------------------- 2. SIGNATURE BOUM
def construire_boum():
    sc = nouvelle_scene('signature_boum')
    monde(sc, None, 0.6, degrade=('#1aa8a6', '#052f35'))
    racine, bouchon = pot_formule(sc, 'marque', MARQUE, ouvert=True)
    racine.rotation_euler = (math.radians(-16), math.radians(5), math.radians(-12))
    racine.location = (0.0, 0, 0)
    bouchon.location = (-3.0, -0.8, 6.4)
    bouchon.rotation_euler = (math.radians(122), math.radians(-24), math.radians(18))
    sc.view_layers[0].update()
    mw = racine.matrix_world
    bouche = mw @ Vector((0, 0, 2.48))
    axe = (mw.to_3x3() @ Vector((0, 0, 1))).normalized()
    rnd = random.Random(2026)
    cles = ['beaute', 'sommeil', 'energie']
    poses = []
    essais = 0
    while len(poses) < 60 and essais < 20000:
        essais += 1
        s = 0.35 + 7.0 * rnd.random() ** 1.25
        ouverture = math.radians(10 + 34 * min(1, s / 4.5))
        a, b = rnd.uniform(0, 2 * math.pi), ouverture * math.sqrt(rnd.random())
        d = axe.copy()
        perp = axe.orthogonal().normalized()
        q = Matrix.Rotation(b, 3, perp) @ d
        q = Matrix.Rotation(a, 3, axe) @ q
        p = bouche + q * s
        p.y -= 1.6 * (s / 7.0) * rnd.random()          # certains jaillissent vers l'objectif
        if any((p - o).length < 0.42 for o, _ in poses):
            continue
        poses.append((p, s))
    for k, (p, s) in enumerate(poses):
        cle = cles[k % 3]
        gummy(sc, FORMULES[cle], cle, p, (rnd.uniform(0, 6.3), rnd.uniform(0, 6.3), rnd.uniform(0, 6.3)),
              TAILLE_GUMMY * rnd.uniform(0.95, 1.08), sucre=380, graine=k, nom=f'gummy_boum_{k}')
    # nuage de sucre qui scintille
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=0.6, radius2=4.6, depth=6.8)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, 3.4))
    nuage = lier(sc, bpy.data.objects.new('nuage_sucre', mesh_bm('nuage_sucre', bm)))
    nuage.matrix_world = Matrix.Translation(bouche) @ racine.matrix_world.to_3x3().to_4x4()
    md = nuage.modifiers.new('poudre', 'PARTICLE_SYSTEM')
    st = md.particle_system.settings
    md.particle_system.seed = 3
    st.type = 'EMITTER'
    st.count = 2600
    st.frame_start = st.frame_end = 1
    st.lifetime = 1000
    st.emit_from = 'VOLUME'
    st.physics_type = 'NO'
    st.render_type = 'OBJECT'
    cr = cristal()
    if cr.name not in sc.collection.objects:
        lier(sc, cr)
        cr.hide_render = True
        cr.location = (0, 0, -100)
    st.instance_object = cr
    st.particle_size = 0.011
    st.size_random = 0.8
    st.use_rotations = True
    st.rotation_factor_random = 1.0
    st.phase_factor_random = 2.0
    nuage.show_instancer_for_render = False
    # lumière dramatique
    c = (0, 0, 3.2)
    lumiere(sc, 'cle', 'AREA', (4.5, -6, 9), c, 2600, '#fff4e8', (1.6, 1.6))
    lumiere(sc, 'debouchage', 'AREA', (-7, -6, 2), c, 260, '#d8fff9', (6, 6))
    lumiere(sc, 'rim_violet', 'AREA', (-5.5, 5, 6), c, 4200, MARQUE_VIOLET, (1.5, 9))
    lumiere(sc, 'rim_turquoise', 'AREA', (5.5, 5, 4), c, 3800, MARQUE_TURQUOISE, (1.5, 9))
    lumiere(sc, 'contre', 'AREA', (0, 7, 3), c, 2200, '#ffffff', (5, 3))
    camera(sc, (0.5, -11.0, 3.0), (0, 0, 4.6), lens=40, dof=10.9, fstop=7.0)
    return sc


# --------------------------------------------------------------------------- 3. MACRO
def construire_macro(cle, cadre='9x16'):
    global QUALITE_MACRO
    QUALITE_MACRO = True
    f = FORMULES[cle]
    sc = nouvelle_scene(f'macro_{cle}' + ('' if cadre == '9x16' else '_1x1'))
    monde(sc, None, 0.5 if cle != 'sommeil' else 0.16, degrade=(f['fond_haut'], f['fond_bas']))
    g = gummy(sc, f, cle, (0, 0, 1.03), (math.radians(-8), 0, math.radians(-16)), taille=1.0, sucre=10000,
              bulles=16, resolution=0.018, graine=11, nom='gummy_macro')
    # support acrylique brillant teinté, qui remonte en fond sans raccord
    cyclo(sc, mat_plastique('acrylique_' + cle, f['fond_bas'] if cle != 'sommeil' else '#2a0f6b', 0.07 if cle != 'sommeil' else 0.22,
                            0.9 if cle != 'sommeil' else 0.45), rayon=6, fond=9)
    # bokeh : petites sources lointaines floues
    rnd = random.Random(9)
    mb = mat_emission('bokeh_' + cle, f['bokeh'], 3.0)
    for i in range(36):
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=rnd.uniform(0.05, 0.16))
        b = lier(sc, bpy.data.objects.new('bokeh', mesh_bm('bokeh', bm)))
        b.data.materials.append(mb)
        b.location = (rnd.uniform(-2.8, 2.8), rnd.uniform(4, 8.5), rnd.uniform(0.4, 5.5))
        b.visible_shadow = False
        b.visible_diffuse = False
        b.visible_glossy = False
    # contre-jour : la lumière traverse le gummy
    c = (0, 0, 1.1)
    lumiere(sc, 'contre_jour', 'AREA', (0.4, 3.2, 2.4), c, 520, '#ffffff', (1.4, 1.4))
    lumiere(sc, 'rim_g', 'AREA', (-3.2, 2.8, 2.2), c, 380, f['rim'], (0.6, 3))
    lumiere(sc, 'rim_d', 'AREA', (3.2, 2.6, 1.6), c, 300, f['rim'], (0.6, 3))
    cle_l = lumiere(sc, 'cle', 'AREA', (-2.6, -4.5, 3.4), c, 160, '#fffaf2', (3, 3))
    cle_l.visible_glossy = False
    lumiere(sc, 'paillettes', 'AREA', (3.5, -3.5, 4.5), c, 120, '#ffffff', (0.4, 0.4))
    dist = 6.2 if cadre == '9x16' else 9.0
    cam = camera(sc, (0.0, -dist, 1.5), (0, 0, 1.05), lens=100, dof=dist - 0.42, fstop=0.45)
    return sc


# --------------------------------------------------------------------------- 4. SCÈNES LIFESTYLE
def boite(sc, nom, dims, loc, mat, rot=(0, 0, 0), biseau=0.0):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= dims[0]
        v.co.y *= dims[1]
        v.co.z *= dims[2]
    ob = lier(sc, bpy.data.objects.new(nom, mesh_bm(nom, bm)))
    ob.location, ob.rotation_euler = loc, rot
    ob.data.materials.append(mat)
    if biseau:
        bv = ob.modifiers.new('b', 'BEVEL')
        bv.width, bv.segments = biseau, 3
        bv.harden_normals = True
        for p in ob.data.polygons:
            p.use_smooth = True
    return ob


def cylindre(sc, nom, r, h, loc, mat, rot=(0, 0, 0), seg=96, biseau=0.0, r2=None):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    ob = lier(sc, bpy.data.objects.new(nom, mesh_bm(nom, bm)))
    ob.location, ob.rotation_euler = loc, rot
    ob.data.materials.append(mat)
    for p in ob.data.polygons:
        p.use_smooth = True
    if biseau:
        bv = ob.modifiers.new('b', 'BEVEL')
        bv.width, bv.segments, bv.limit_method = biseau, 3, 'ANGLE'
        bv.harden_normals = True
    return ob


def mat_verre(nom, teinte='#ffffff', rugo=0.0):
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = hex4(teinte)
    p.inputs['Transmission Weight'].default_value = 1.0
    p.inputs['Roughness'].default_value = rugo
    p.inputs['IOR'].default_value = 1.5
    return m


def mat_marbre(nom):
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord')
    w = nt.nodes.new('ShaderNodeTexNoise')
    w.inputs['Scale'].default_value = 0.9
    w.inputs['Detail'].default_value = 9.0
    w.inputs['Distortion'].default_value = 0.8
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    cr = ramp.color_ramp
    cr.elements[0].color = (0.92, 0.91, 0.9, 1)
    cr.elements[0].position = 0.46
    cr.elements[1].color = (0.92, 0.91, 0.9, 1)
    cr.elements[1].position = 0.54
    e = cr.elements.new(0.5)
    e.color = (0.55, 0.53, 0.55, 1)
    nt.links.new(tc.outputs['Object'], w.inputs['Vector'])
    nt.links.new(w.outputs['Fac'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.12
    p.inputs['Coat Weight'].default_value = 0.4
    return m


def mat_metal(nom, couleur, rugo=0.25):
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = hex4(couleur)
    p.inputs['Metallic'].default_value = 1.0
    p.inputs['Roughness'].default_value = rugo
    return m


def plateau_gummies(sc, f, cle, centre, n, rayon, z, graine):
    rnd = random.Random(graine)
    pts, essais = [], 0
    while len(pts) < n and essais < 5000:
        essais += 1
        a, r = rnd.uniform(0, 6.28), rayon * math.sqrt(rnd.random())
        p = (centre[0] + math.cos(a) * r, centre[1] + math.sin(a) * r)
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > (TAILLE_GUMMY * 1.85) ** 2 for q in pts):
            pts.append(p)
    for k, (x, y) in enumerate(pts):
        gummy(sc, f, cle, (x, y, z + 0.36 * TAILLE_GUMMY), (math.radians(-90 + rnd.uniform(-8, 8)), 0, rnd.uniform(0, 6.28)),
              sucre=420, graine=graine + k, nom=f'gummy_{cle}_plateau_{k}')


def construire_scene(cle):
    f = FORMULES[cle]
    sc = nouvelle_scene(f'scene_{cle}')
    if cle == 'beaute':
        monde(sc, '#ffe9e2', 0.5, fond_vu_par_transmission=False)
        sc.world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.5
        mur = boite(sc, 'mur', (30, 0.2, 20), (0, 3.4, 8), mat_plastique('mur_corail', '#ffc7bd', 0.85, 0))
        boite(sc, 'coiffeuse', (9, 4.2, 0.3), (0, 0.9, -0.15), mat_marbre('marbre'), biseau=0.04)
        boite(sc, 'tiroir', (9, 4.0, 3.0), (0, 0.95, -1.8), mat_plastique('laque', '#fff3ee', 0.3, 0.5), biseau=0.05)
        # miroir rond (cadre laiton)
        cylindre(sc, 'miroir', 2.2, 0.06, (0.6, 3.25, 4.4), mat_metal('miroir', '#ffffff', 0.02),
                 rot=(math.radians(90), 0, 0), seg=128)
        bm = bmesh.new()
        bmesh.ops.create_circle(bm, segments=128, radius=2.22)
        cad = lier(sc, bpy.data.objects.new('cadre', mesh_bm('cadre', bm)))
        cad.location, cad.rotation_euler = (0.6, 3.2, 4.4), (math.radians(90), 0, 0)
        cad.modifiers.new('tube', 'SKIN')
        for v in cad.data.skin_vertices[0].data:
            v.radius = (0.07, 0.07)
        s = cad.modifiers.new('lisse', 'SUBSURF')
        s.levels = s.render_levels = 2
        cad.data.materials.append(mat_metal('laiton', '#e6b980', 0.22))
        racine, _ = pot_formule(sc, cle, f)
        racine.location, racine.rotation_euler = (0.55, 0.6, 0), (0, 0, math.radians(-10))
        cylindre(sc, 'coupelle', 0.9, 0.1, (-1.75, -0.3, 0.05), mat_plastique('ceramique', '#fff7f4', 0.25, 0.6),
                 biseau=0.04, r2=1.05)
        plateau_gummies(sc, f, cle, (-1.75, -0.3), 5, 0.7, 0.1, 31)
        cylindre(sc, 'flacon', 0.42, 1.6, (2.55, 1.5, 0.8), mat_verre('verre_rose', '#ffd2d6', 0.02), biseau=0.05)
        cylindre(sc, 'bouchon_flacon', 0.22, 0.5, (2.55, 1.5, 1.85), mat_metal('or', '#e6b980', 0.2), biseau=0.03)
        for i, (x, y) in enumerate([(-3.3, 0.6), (-0.9, 1.9), (2.2, -0.6)]):
            gummy(sc, f, cle, (x, y, 0.36 * TAILLE_GUMMY), (math.radians(-90), 0, i * 1.7), sucre=420, graine=50 + i,
                  nom=f'gummy_beaute_libre_{i}')
        # soleil du matin qui entre par une fenêtre (ombre de croisillons)
        sun = lumiere(sc, 'soleil', 'SUN', (-10, -4, 9), (0, 1, 1), 4.2, '#fff0dc')
        sun.data.angle = math.radians(2.5)
        boite(sc, 'mur_arriere', (30, 0.2, 20), (0, -17, 8), mat_emission('mur_lumineux', '#ffe6df', 0.85))
        boite(sc, 'mur_gauche', (0.2, 30, 20), (-9, -5, 8), mat_plastique('mur_clair', '#ffe3dc', 0.9, 0))
        boite(sc, 'plafond', (30, 30, 0.2), (0, -5, 13), mat_plastique('plafond', '#fff1ec', 0.9, 0))
        boite(sc, 'sol', (30, 30, 0.2), (0, -5, -3.4), mat_plastique('parquet', '#e9c9b4', 0.6, 0.2))
        boite(sc, 'mur_droit', (0.2, 30, 20), (9, -5, 8), mat_plastique('mur_clair', '#ffe3dc', 0.9, 0))
        for k, x in enumerate((-2.25, 2.25)):
            boite(sc, 'facade_tiroir', (4.3, 0.06, 1.35), (x, -1.09, -0.95), mat_plastique('laque', '#fff3ee', 0.3, 0.5), biseau=0.03)
            boite(sc, 'facade_tiroir_b', (4.3, 0.06, 1.35), (x, -1.09, -2.45), mat_plastique('laque', '#fff3ee', 0.3, 0.5), biseau=0.03)
            for z in (-0.95, -2.45):
                cylindre(sc, 'bouton', 0.09, 0.12, (x, -1.17, z), mat_metal('laiton', '#e6b980', 0.22), rot=(math.radians(90), 0, 0), biseau=0.02)
        lumiere(sc, 'douce', 'AREA', (3, -7, 5), (0, 0.5, 1), 650, '#fff6f2', (8, 6))
        lumiere(sc, 'rim', 'AREA', (4, 2.6, 3), (0.5, 0.6, 1.3), 240, f['rim'], (0.5, 3))
        camera(sc, (0.2, -10.5, 3.3), (0.1, 0.6, 1.75), lens=50, dof=10.6, fstop=4.0)
    elif cle == 'sommeil':
        monde(sc, '#0a0420', 0.12, fond_vu_par_transmission=False)
        mur = boite(sc, 'mur', (30, 0.2, 20), (0, 4.2, 8), mat_plastique('mur_nuit', '#2c1460', 0.9, 0))
        # fenêtre : ouverture dans le mur avec la lune derrière
        mur.modifiers.new('ouverture', 'BOOLEAN')
        trou = boite(sc, 'trou', (5.2, 2, 5.4), (-1.6, 4.2, 5.3), mat_plastique('x', '#000000'))
        trou.hide_render = True
        trou.display_type = 'WIRE'
        mur.modifiers['ouverture'].object = trou
        mur.modifiers['ouverture'].operation = 'DIFFERENCE'
        for x in (-4.2, -1.6, 1.0):
            boite(sc, 'montant', (0.16, 0.2, 5.4), (x, 4.15, 5.3), mat_plastique('bois_f', '#1b0b3b', 0.6, 0))
        for z in (2.6, 5.3, 8.0):
            boite(sc, 'traverse', (5.4, 0.2, 0.16), (-1.6, 4.15, z), mat_plastique('bois_f', '#1b0b3b', 0.6, 0))
        lune = cylindre(sc, 'lune', 1.0, 0.1, (-2.6, 20, 7.6), mat_emission('lune', '#f3edff', 6.0), rot=(math.radians(90), 0, 0))
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=1.4)
        lune2 = lier(sc, bpy.data.objects.new('lune_sphere', mesh_bm('lune_sphere', bm)))
        lune2.location = (-2.6, 22, 7.8)
        lune2.data.materials.append(mat_emission('lune_s', '#efe8ff', 5.0))
        for p in lune2.data.polygons:
            p.use_smooth = True
        bpy.data.objects.remove(lune)
        rnd = random.Random(4)
        me = mat_emission('etoile', '#ffffff', 12.0)
        for i in range(70):
            bm = bmesh.new()
            bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rnd.uniform(0.015, 0.04))
            e = lier(sc, bpy.data.objects.new('etoile', mesh_bm('etoile', bm)))
            e.location = (rnd.uniform(-7, 4), rnd.uniform(18, 24), rnd.uniform(2.5, 12))
            e.data.materials.append(me)
        boite(sc, 'chevet', (6.5, 3.6, 0.28), (0, 0.9, -0.14), mat_plastique('bois_violet', '#3b1f63', 0.38, 0.4), biseau=0.05)
        boite(sc, 'chevet_corps', (6.3, 3.4, 3.5), (0, 0.95, -1.9), mat_plastique('bois_violet2', '#2d1550', 0.45, 0.3), biseau=0.05)
        racine, _ = pot_formule(sc, cle, f)
        racine.location, racine.rotation_euler = (0.35, 0.5, 0), (0, 0, math.radians(8))
        # lampe champignon (chaude) + livres sans texte
        cylindre(sc, 'pied_lampe', 0.14, 2.2, (2.6, 1.6, 1.1), mat_plastique('pied', '#d9c8ff', 0.3, 0.4))
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=1.0)
        abat = lier(sc, bpy.data.objects.new('abat_jour', mesh_bm('abat_jour', bm)))
        abat.location, abat.scale = (2.6, 1.6, 2.35), (1.0, 1.0, 0.62)
        abat.data.materials.append(mat_emission('abat', '#ffbe7a', 1.15))
        for p in abat.data.polygons:
            p.use_smooth = True
        lumiere(sc, 'ampoule', 'POINT', (2.6, 1.6, 1.9), (2.6, 1.6, 0), 90, '#ffb36b', (0.3, 0.3))
        boite(sc, 'livre1', (2.2, 1.6, 0.26), (-2.3, 1.2, 0.13), mat_plastique('livre_a', '#5b2fb8', 0.55, 0.2),
              rot=(0, 0, 0.12), biseau=0.03)
        boite(sc, 'livre2', (2.0, 1.5, 0.22), (-2.25, 1.2, 0.37), mat_plastique('livre_b', '#d9c8ff', 0.55, 0.2),
              rot=(0, 0, -0.08), biseau=0.03)
        cylindre(sc, 'coupelle', 0.7, 0.08, (-1.75, -0.5, 0.04), mat_plastique('ceramique_n', '#ece6ff', 0.25, 0.5),
                 biseau=0.03, r2=0.82)
        plateau_gummies(sc, f, cle, (-1.75, -0.5), 3, 0.5, 0.08, 41)
        lumiere(sc, 'clair_de_lune', 'AREA', (-2.6, 10, 8), (0, 0.5, 0.5), 2600, '#b9a6ff', (5, 5))
        lumiere(sc, 'rim', 'AREA', (-4, 3, 3), (0.3, 0.5, 1.3), 520, f['rim'], (0.5, 3))
        lumiere(sc, 'face', 'AREA', (1.5, -8, 4), (0.3, 0.5, 1.3), 160, '#c6b6ff', (6, 6))
        camera(sc, (0.4, -10.0, 3.0), (-0.2, 0.8, 2.3), lens=50, dof=9.9, fstop=4.5)
    else:  # energie
        sc.render.use_motion_blur = True
        sc.render.motion_blur_shutter = 0.35
        w = monde(sc, '#ffb347', 0.45, fond_vu_par_transmission=False)
        nt = w.node_tree
        # ciel d'aube : dégradé vertical (vue caméra)
        tc = nt.nodes.new('ShaderNodeTexCoord')
        sep = nt.nodes.new('ShaderNodeSeparateXYZ')
        ramp = nt.nodes.new('ShaderNodeValToRGB')
        cr = ramp.color_ramp
        cr.elements[0].color = hex4('#ff5a14')
        cr.elements[0].position = 0.42
        cr.elements[1].color = hex4('#ffe2a6')
        cr.elements[1].position = 0.86
        em = cr.elements.new(0.6)
        em.color = hex4('#ffab3d')
        nt.links.new(tc.outputs['Window'], sep.inputs[0])
        nt.links.new(sep.outputs['Y'], ramp.inputs['Fac'])
        bgf = [n for n in nt.nodes if n.type == 'BACKGROUND'][1]
        nt.links.new(ramp.outputs['Color'], bgf.inputs['Color'])
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=3.6)
        soleil = lier(sc, bpy.data.objects.new('disque_soleil', mesh_bm('disque_soleil', bm)))
        soleil.location = (-15, 60, 9.5)
        soleil.data.materials.append(mat_emission('soleil_d', '#fff4c9', 8.0))
        for p in soleil.data.polygons:
            p.use_smooth = True
        # silhouettes de ville au loin
        rnd = random.Random(8)
        mv = mat_plastique('ville', '#f0874a', 0.95, 0)
        for i in range(26):
            h = rnd.uniform(3, 8)
            boite(sc, 'immeuble', (rnd.uniform(1.8, 4), 2, h), (-40 + i * 3.3, 70 + rnd.uniform(-3, 3), h / 2 - 2), mv)
        boite(sc, 'parapet', (16, 2.4, 0.5), (0, 0.6, -0.25), mat_plastique('beton', '#e8cdb5', 0.75, 0.1), biseau=0.04)
        boite(sc, 'parapet_bas', (16, 2.2, 12), (0, 0.7, -6.5), mat_plastique('beton2', '#d9b79a', 0.8, 0), biseau=0.04)
        racine, _ = pot_formule(sc, cle, f)
        racine.location, racine.rotation_euler = (0.2, 0.55, 0), (0, 0, math.radians(-12))
        tapis = cylindre(sc, 'tapis_roule', 0.62, 3.4, (-2.7, 1.0, 0.62), mat_plastique('tapis', '#ffb21a', 0.6, 0.1),
                         rot=(0, math.radians(90), math.radians(-18)), biseau=0.05)
        cylindre(sc, 'gourde', 0.42, 2.0, (2.6, 1.2, 1.0), mat_plastique('gourde', '#ffffff', 0.3, 0.6), biseau=0.06)
        cylindre(sc, 'gourde_bouchon', 0.3, 0.4, (2.6, 1.2, 2.18), mat_plastique('gourde_b', '#ff7a00', 0.35, 0.4), biseau=0.04)
        # gummies qui bondissent (flou de mouvement)
        sc.frame_start = sc.frame_end = 10
        poses = [((-1.0, -0.6, 3.6), (1.2, 0.3, 0.4), (0.0, 0.0, 0.5)), ((1.65, -0.9, 3.1), (0.4, 1.1, 2.2), (0.15, 0, 0.45)),
                 ((-1.9, -1.0, 2.2), (2.3, 0.2, 1.0), (-0.2, 0, 0.4)), ((0.9, -1.4, 4.2), (0.2, 2.0, 0.2), (0.0, 0, 0.55)),
                 ((-2.1, -1.7, 1.25), (1.6, 1.5, 2.6), (0.1, 0, 0.35))]
        for k, (p, r, v) in enumerate(poses):
            g = gummy(sc, f, cle, p, r, sucre=420, graine=60 + k, nom=f'gummy_energie_saut_{k}')
            for fr, s in ((9, -1), (10, 0), (11, 1)):
                g.location = (p[0] + v[0] * s, p[1] + v[1] * s, p[2] + v[2] * s)
                g.rotation_euler = (r[0] + 0.35 * s, r[1] + 0.2 * s, r[2])
                g.keyframe_insert('location', frame=fr)
                g.keyframe_insert('rotation_euler', frame=fr)
            g.location, g.rotation_euler = p, r
        for i, (x, y) in enumerate([(-1.3, -0.2), (1.6, -0.3)]):
            gummy(sc, f, cle, (x, y, 0.36 * TAILLE_GUMMY), (math.radians(-90), 0, i * 2.2), sucre=420, graine=80 + i,
                  nom=f'gummy_energie_pose_{i}')
        sun = lumiere(sc, 'soleil', 'SUN', (-6, 30, 6), (0, 0, 0), 5.5, '#ffc070')
        sun.data.angle = math.radians(1.5)
        lumiere(sc, 'ciel', 'AREA', (2, -8, 6), (0, 0.5, 1.5), 700, '#fff1df', (8, 6))
        lumiere(sc, 'rim', 'AREA', (-3, 3.5, 2.5), (0.2, 0.5, 1.4), 900, f['rim'], (0.6, 3))
        camera(sc, (0.6, -9.6, 3.1), (0.0, 0.8, 1.75), lens=48, dof=9.8, fstop=5.0)
    return sc


# --------------------------------------------------------------------------- programme
def construire(visuel, cle, cadre):
    if visuel in ('heros', 'levitation'):
        return construire_heros(cle, anime=(visuel == 'levitation'))
    if visuel == 'boum':
        return construire_boum()
    if visuel == 'macro':
        return construire_macro(cle, cadre)
    if visuel == 'scene':
        return construire_scene(cle)
    raise SystemExit('visuel inconnu : ' + visuel)


def main():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser()
    ap.add_argument('--visuel', required=True)
    ap.add_argument('--formule', default='beaute')
    ap.add_argument('--res', default='2160x3840')
    ap.add_argument('--samples', type=int, default=0)
    ap.add_argument('--cadre', default='9x16')
    ap.add_argument('--frames', default='1-144')
    ap.add_argument('--sortie', default=os.path.join(ICI, 'rendus'))
    a = ap.parse_args(argv)
    os.makedirs(a.sortie, exist_ok=True)
    os.makedirs(SOURCES, exist_ok=True)
    if 'bpy' in sys.modules and not bpy.data.filepath:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    res = tuple(int(x) for x in a.res.lower().split('x'))
    if a.visuel == 'etiquettes':
        for k, f in list(FORMULES.items()) + [('marque', MARQUE)]:
            etiquette(k, f)
        return
    if a.visuel == 'blend':
        scenes = [construire_heros(k, anime=True) for k in FORMULES]
        scenes += [construire_boum()] + [construire_scene(k) for k in FORMULES] + [construire_macro(k) for k in FORMULES]
        for sc in scenes:
            reglages(sc, (2160, 3840), 64, transparent=sc.name.startswith('heros'))
        for im in bpy.data.images:
            if im.source == 'FILE' and not im.packed_file:
                im.pack()
        bpy.context.scene.name = 'atelier'
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(a.sortie, 'gumboum-visuels.blend'), compress=True)
        return
    sc = construire(a.visuel, a.formule, a.cadre)
    defaut = {'heros': 64, 'levitation': 20, 'boum': 72, 'macro': 96, 'scene': 64}[a.visuel]
    reglages(sc, res, a.samples or defaut, transparent=a.visuel in ('heros', 'levitation'))
    nom = {'boum': 'signature-boum'}.get(a.visuel, f'{a.formule}-{a.visuel}' + ('' if a.cadre == '9x16' else '-1x1'))
    if a.visuel == 'levitation':
        d, fin = (int(x) for x in a.frames.split('-'))
        sc.frame_start, sc.frame_end = d, fin
        rendre_levitation(sc, os.path.join(a.sortie, f'levitation-{a.formule}'), res if a.res != '2160x3840' else (1080, 1350),
                          a.samples or 24)
    else:
        rendre(sc, os.path.join(a.sortie, f'maitre-{nom}.png'), sc.frame_start)


if __name__ == '__main__':
    main()
