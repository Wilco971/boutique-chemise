"""
GUMBOUM — Édition limitée « ARC-EN-CIEL » : script paramétrique du sachet doypack
================================================================================

Complète regenerer.py (même dossier) : mêmes gummies, même studio, même lumière.

Lancement
---------
  blender -b -P regenerer-sachet-le.py -- --visuel heros
  python3 regenerer-sachet-le.py --visuel heros          (module bpy)

  --visuel   heros | levitation | boum | scene | etiquette | blend
  --res      LARGEURxHAUTEUR (défaut 2160x3840, maître 9:16 recadré ensuite)
  --samples  échantillons Cycles
  --sortie   dossier de sortie (défaut ./rendus)

Réglages faciles : ARC_EN_CIEL (ordre et teintes du dégradé, dans etiquettes_design.py),
FILM_IRIDESCENCE (épaisseur du film mince en nm : 0 = pas d'iridescence), dimensions du sachet.
"""
import os, sys, math, random, argparse
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ICI, os.path.join(ICI, 'sources')]
import bpy, bmesh
from mathutils import Vector, Euler, Matrix
import regenerer as R

LARGEUR, HAUTEUR, EPAISSEUR = 2.3, 3.2, 0.92
FILM_IRIDESCENCE = (320, 560)          # épaisseur du film mince (nm) : reflets holographiques légers
MELANGE = ['beaute', 'energie', 'sommeil']


def etiquette_sachet():
    if 'etiquette-sachet-le' in bpy.data.images:
        return bpy.data.images['etiquette-sachet-le']
    chemin = os.path.join(R.SOURCES, 'etiquette-sachet-le.png')
    try:
        import etiquettes_design as E
    except ImportError:
        E = None
    if E is not None:
        frise = os.path.join(R.SOURCES, 'frise-arc-en-ciel.png')
        if not os.path.exists(frise):
            R.frise_gummies('arc', ['beaute', 'energie', 'sommeil', 'beaute', 'energie'], frise, n=5)
        E.etiquette_sachet(chemin, frise)
    else:
        chemin = os.path.join(ICI, 'etiquettes', 'gumboum-etiquette-sachet-le.png')
    img = bpy.data.images.load(chemin, check_existing=False)
    img.name = 'etiquette-sachet-le'
    img.pack()
    return img


def mat_film(img):
    """Film mat imprimé + film mince iridescent (reflets holographiques) ; soudures crantées ;
    intérieur métallisé argent (vu quand le sachet est ouvert)."""
    if 'film_sachet' in bpy.data.materials:
        return bpy.data.materials['film_sachet']
    m = bpy.data.materials.new('film_sachet')
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes['Principled BSDF']
    out = nt.nodes['Material Output']
    tx = nt.nodes.new('ShaderNodeTexImage')
    tx.image = img
    tx.interpolation = 'Cubic'
    tx.extension = 'EXTEND'
    nt.links.new(tx.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.4
    p.inputs['Specular IOR Level'].default_value = 0.55
    # iridescence : épaisseur du film mince variable (bruit doux)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    nz = nt.nodes.new('ShaderNodeTexNoise')
    nz.inputs['Scale'].default_value = 1.6
    mr = nt.nodes.new('ShaderNodeMapRange')
    mr.inputs['To Min'].default_value, mr.inputs['To Max'].default_value = FILM_IRIDESCENCE
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    nt.links.new(nz.outputs['Fac'], mr.inputs['Value'])
    nt.links.new(mr.outputs['Result'], p.inputs['Thin Film Thickness'])
    p.inputs['Thin Film IOR'].default_value = 1.38
    # soudures : masques UV (bords latéraux, haut, bas) -> crantage en relief
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['UV'], sep.inputs[0])

    def seuil(entree, op, val):
        n = nt.nodes.new('ShaderNodeMath')
        n.operation = op
        nt.links.new(entree, n.inputs[0])
        n.inputs[1].default_value = val
        return n.outputs[0]

    haut = seuil(sep.outputs['Y'], 'GREATER_THAN', 0.905)
    bas = seuil(sep.outputs['Y'], 'LESS_THAN', 0.03)
    g = seuil(sep.outputs['X'], 'LESS_THAN', 0.022)
    d = seuil(sep.outputs['X'], 'GREATER_THAN', 0.978)
    mx = nt.nodes.new('ShaderNodeMath')
    mx.operation = 'MAXIMUM'
    nt.links.new(haut, mx.inputs[0])
    nt.links.new(bas, mx.inputs[1])
    mx2 = nt.nodes.new('ShaderNodeMath')
    mx2.operation = 'MAXIMUM'
    nt.links.new(g, mx2.inputs[0])
    nt.links.new(d, mx2.inputs[1])
    mx3 = nt.nodes.new('ShaderNodeMath')
    mx3.operation = 'MAXIMUM'
    nt.links.new(mx.outputs[0], mx3.inputs[0])
    nt.links.new(mx2.outputs[0], mx3.inputs[1])
    wv = nt.nodes.new('ShaderNodeTexWave')
    wv.wave_type = 'BANDS'
    wv.bands_direction = 'Y'
    wv.inputs['Scale'].default_value = 160
    nt.links.new(tc.outputs['UV'], wv.inputs['Vector'])
    wv2 = nt.nodes.new('ShaderNodeTexWave')
    wv2.wave_type = 'BANDS'
    wv2.bands_direction = 'X'
    wv2.inputs['Scale'].default_value = 220
    nt.links.new(tc.outputs['UV'], wv2.inputs['Vector'])
    mxw = nt.nodes.new('ShaderNodeMath')
    mxw.operation = 'MAXIMUM'
    nt.links.new(wv.outputs['Fac'], mxw.inputs[0])
    nt.links.new(wv2.outputs['Fac'], mxw.inputs[1])
    mul = nt.nodes.new('ShaderNodeMath')
    mul.operation = 'MULTIPLY'
    nt.links.new(mxw.outputs[0], mul.inputs[0])
    nt.links.new(mx3.outputs[0], mul.inputs[1])
    bp = nt.nodes.new('ShaderNodeBump')
    bp.inputs['Strength'].default_value = 0.35
    bp.inputs['Distance'].default_value = 0.01
    nt.links.new(mul.outputs[0], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], p.inputs['Normal'])
    # intérieur métallisé
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    alu = nt.nodes.new('ShaderNodeBsdfMetallic') if 'ShaderNodeBsdfMetallic' in dir(bpy.types) else None
    if alu is None:
        alu = nt.nodes.new('ShaderNodeBsdfPrincipled')
        alu.inputs['Metallic'].default_value = 1.0
        alu.inputs['Base Color'].default_value = (0.82, 0.83, 0.85, 1)
        alu.inputs['Roughness'].default_value = 0.22
    else:
        alu.inputs['Roughness'].default_value = 0.22
    mixs = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(geo.outputs['Backfacing'], mixs.inputs['Fac'])
    nt.links.new(p.outputs[0], mixs.inputs[1])
    nt.links.new(alu.outputs[0], mixs.inputs[2])
    nt.links.new(mixs.outputs[0], out.inputs['Surface'])
    return m


def sachet(sc, ouvert=False, nom='sachet'):
    """Doypack : deux faces gonflées soudées sur les côtés, soufflet au fond, zip en haut,
    soudure haute crantée (supprimée quand le sachet est ouvert), légers plis du film."""
    img = etiquette_sachet()
    nx, ny = 56, 84
    W, H, T = LARGEUR, HAUTEUR, EPAISSEUR
    rnd = random.Random(12)
    plis = [(rnd.uniform(0.1, 0.9), rnd.uniform(0.15, 0.75), rnd.uniform(0.06, 0.16), rnd.uniform(-1, 1))
            for _ in range(7)]
    v_coupe = 0.885 if ouvert else 1.0

    def profondeur(u, v, face):
        cote = max(0.0, 1 - (2 * u - 1) ** 2) ** 0.5
        if ouvert:
            haut = 0.55 + 0.45 * max(0.0, 1 - max(0.0, (v - 0.55) / 0.33) ** 1.5) if v > 0.55 else 1.0
        elif v > 0.905:
            return 0.012 * max(0.0, 1 - (2 * u - 1) ** 2) ** 0.25      # soudure haute : film plat, jamais confondu
        elif v > 0.6:
            t = (v - 0.6) / 0.305
            haut = (1 - t) ** 1.5
        else:
            haut = 1.0
        bas = 1.0 + 0.32 * max(0.0, (0.16 - v) / 0.16)
        zip_ = 0.045 if 0.80 < v < 0.825 else (0.03 if 0.835 < v < 0.855 else 0.0)
        pli = sum(a * math.exp(-((u - cu) ** 2 + (v - cv) ** 2) / (r * r)) * 0.028 for cu, cv, r, a in plis)
        return T * 0.5 * cote * haut * bas + (zip_ + pli) * cote

    bm = bmesh.new()
    uvl = bm.loops.layers.uv.new('UVMap')
    grilles, uvs = {}, {}
    for sgn in (-1, 1):
        g = []
        for j in range(ny + 1):
            v = j / ny * v_coupe
            rang = []
            for i in range(nx + 1):
                u = i / nx
                x = (u - 0.5) * W * (1 - 0.05 * (1 - v))
                y = sgn * profondeur(u, v, sgn)
                vert = bm.verts.new((x, y, v * H))
                uvs[vert] = (u if sgn == -1 else 1 - u, v)
                rang.append(vert)
            g.append(rang)
        grilles[sgn] = g
    for sgn in (-1, 1):
        g = grilles[sgn]
        for j in range(ny):
            for i in range(nx):
                q = [g[j][i], g[j][i + 1], g[j + 1][i + 1], g[j + 1][i]]
                if sgn == 1:
                    q = q[::-1]
                f = bm.faces.new(q)
                f.smooth = True
                for lp in f.loops:
                    lp[uvl].uv = uvs[lp.vert]
    for i in range(nx):   # soufflet du fond
        f = bm.faces.new([grilles[-1][0][i + 1], grilles[-1][0][i], grilles[1][0][i], grilles[1][0][i + 1]])
        for lp in f.loops:
            lp[uvl].uv = (0.5, 0.01)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    me = R.mesh_bm(nom, bm)
    ob = R.lier(sc, bpy.data.objects.new(nom, me))
    me.materials.append(mat_film(img))
    so = ob.modifiers.new('film', 'SOLIDIFY')
    so.thickness = 0.004
    so.offset = -1
    return ob


def construire_heros(anime=False):
    sc = R.construire_heros('sachet', anime=anime, produit=lambda s: sachet(s), cles_gummies=MELANGE,
                            nom='heros_sachet_le', rim='#ff7ad0', echelle=1.06)
    sc.objects['produit'].rotation_euler = (0, 0, math.radians(-16))
    return sc


def construire_boum():
    sc = R.nouvelle_scene('signature_boum_sachet_le')
    R.monde(sc, None, 0.6, degrade=('#1aa8a6', '#052f35'))
    s = sachet(sc, ouvert=True)
    s.rotation_euler = (math.radians(24), math.radians(5), math.radians(-10))
    sc.view_layers[0].update()
    mw = s.matrix_world
    bouche = mw @ Vector((0, 0, HAUTEUR * 0.9))
    axe = (mw.to_3x3() @ Vector((0, 0, 1))).normalized()
    rnd = random.Random(2027)
    poses, essais = [], 0
    while len(poses) < 60 and essais < 20000:
        essais += 1
        d = 0.35 + 7.0 * rnd.random() ** 1.25
        ouv = math.radians(10 + 34 * min(1, d / 4.5))
        a, b = rnd.uniform(0, 2 * math.pi), ouv * math.sqrt(rnd.random())
        q = Matrix.Rotation(b, 3, axe.orthogonal().normalized()) @ axe
        q = Matrix.Rotation(a, 3, axe) @ q
        p = bouche + q * d
        p.y -= 1.6 * (d / 7.0) * rnd.random()
        if any((p - o).length < 0.42 for o in poses):
            continue
        poses.append(p)
    for k, p in enumerate(poses):
        cle = MELANGE[k % 3]
        R.gummy(sc, R.FORMULES[cle], cle, p, (rnd.uniform(0, 6.3), rnd.uniform(0, 6.3), rnd.uniform(0, 6.3)),
                R.TAILLE_GUMMY * rnd.uniform(0.95, 1.08), sucre=380, graine=k, nom=f'gummy_boum_{k}')
    c = (0, 0, 3.4)
    R.lumiere(sc, 'cle', 'AREA', (4.5, -6, 9), c, 2400, '#fff4e8', (1.6, 1.6))
    R.lumiere(sc, 'debouchage', 'AREA', (-7, -6, 2), c, 300, '#ffffff', (6, 6), ombre=False)
    R.lumiere(sc, 'rim_rose', 'AREA', (-5.5, 5, 6), c, 4200, '#ff5fa2', (1.5, 9), ombre=False)
    R.lumiere(sc, 'rim_turquoise', 'AREA', (5.5, 5, 4), c, 3800, R.MARQUE_TURQUOISE, (1.5, 9), ombre=False)
    R.lumiere(sc, 'contre', 'AREA', (0, 7, 3), c, 2200, '#ffffff', (5, 3), ombre=False)
    R.camera(sc, (0.5, -11.4, 3.2), (0, 0, 5.0), lens=40, dof=11.2, fstop=7.0)
    return sc


def construire_scene():
    """Scène festive et lumineuse : sachet posé, gummies mélangés, confettis aux couleurs sobres."""
    sc = R.nouvelle_scene('scene_sachet_le')
    R.monde(sc, '#fbf6ff', 0.7, fond_vu_par_transmission=False)
    cy = R.cyclo(sc, R.mat_plastique('fond_clair', '#f6eefc', 0.7, 0.0), rayon=5, fond=7)
    cy.location.z = -0.32
    R.boite(sc, 'table', (12, 6, 0.3), (0, 0.6, -0.15), R.mat_plastique('table_claire', '#fffaf5', 0.62, 0.0), biseau=0.04)
    s = sachet(sc)
    s.location, s.rotation_euler = (0.2, 0.8, 0), (0, 0, math.radians(-14))
    # petit tas de gummies mélangés
    rnd = random.Random(21)
    pts, essais = [], 0
    while len(pts) < 9 and essais < 5000:
        essais += 1
        a, r = rnd.uniform(0, 6.28), 1.3 * math.sqrt(rnd.random())
        p = (-2.0 + math.cos(a) * r, -0.5 + math.sin(a) * r * 0.7)
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > (R.TAILLE_GUMMY * 1.85) ** 2 for q, _ in pts):
            pts.append((p, 0))
    for k, (p, _) in enumerate(pts):
        cle = MELANGE[k % 3]
        R.gummy(sc, R.FORMULES[cle], cle, (p[0], p[1], 0.36 * R.TAILLE_GUMMY), (math.radians(-90 + rnd.uniform(-8, 8)), 0, rnd.uniform(0, 6.28)),
                sucre=420, graine=90 + k, nom=f'gummy_tas_{k}')
    for k, (x, y, z) in enumerate([(-0.2, -1.2, 0.45), (1.9, -0.7, 0.75), (-1.1, -1.6, 1.6)]):
        cle = MELANGE[k % 3]
        R.gummy(sc, R.FORMULES[cle], cle, (x, y, z if z < 0.5 else z), (rnd.uniform(0, 6), rnd.uniform(0, 6), rnd.uniform(0, 6)),
                sucre=420, graine=120 + k, nom=f'gummy_air_{k}')
    # confettis : tons sobres (rose poudré, sauge, beurre, lilas, turquoise pâle)
    tons = ['#f2b8c6', '#b9d8b0', '#f6dc8f', '#cdb8ef', '#a8e8df', '#ffffff']
    mats = [R.mat_plastique('confetti_' + t, t, 0.45, 0.2) for t in tons]
    for k in range(260):
        sur_table = k < 170
        x = rnd.uniform(-5.2, 5.2)
        y = rnd.uniform(-2.2, 3.0) if sur_table else rnd.uniform(-2.6, 2.4)
        z = 0.004 if sur_table else rnd.uniform(0.6, 5.8)
        if sur_table and abs(x - 0.2) < 1.3 and abs(y - 0.8) < 0.6:
            continue
        rond = rnd.random() < 0.4
        bm = bmesh.new()
        if rond:
            bmesh.ops.create_circle(bm, cap_ends=True, segments=16, radius=0.055)
        else:
            bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.05)
            for v in bm.verts:
                v.co.x *= 1.8
        co = R.lier(sc, bpy.data.objects.new('confetti', R.mesh_bm('confetti', bm)))
        co.data.materials.append(rnd.choice(mats))
        co.location = (x, y, z)
        co.rotation_euler = (0, 0, rnd.uniform(0, 6.3)) if sur_table else (rnd.uniform(0, 6.3), rnd.uniform(0, 6.3), rnd.uniform(0, 6.3))
        so = co.modifiers.new('ep', 'SOLIDIFY')
        so.thickness = 0.006
    R.lumiere(sc, 'fenetre', 'AREA', (-6, -5, 7), (0, 0.6, 1.5), 650, '#fffaf2', (7, 7))
    R.lumiere(sc, 'debouchage', 'AREA', (6, -6, 3), (0, 0.6, 1.5), 200, '#ffffff', (8, 6), ombre=False)
    R.lumiere(sc, 'rim', 'AREA', (3.5, 4, 4), (0.2, 0.8, 1.6), 150, '#ff7ad0', (0.8, 4), ombre=False)
    R.lumiere(sc, 'dessus', 'AREA', (0, 1, 9), (0, 0.6, 0), 220, '#ffffff', (5, 5))
    R.camera(sc, (0.3, -8.6, 2.9), (-0.3, 0.6, 1.7), lens=46, dof=8.3, fstop=4.0)
    return sc


def main():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser()
    ap.add_argument('--visuel', required=True)
    ap.add_argument('--res', default='2160x3840')
    ap.add_argument('--samples', type=int, default=0)
    ap.add_argument('--frames', default='1-144')
    ap.add_argument('--sortie', default=os.path.join(ICI, 'rendus'))
    a = ap.parse_args(argv)
    os.makedirs(a.sortie, exist_ok=True)
    if not bpy.data.filepath:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    res = tuple(int(x) for x in a.res.lower().split('x'))
    if a.visuel == 'etiquette':
        etiquette_sachet()
        return
    if a.visuel == 'blend':
        scenes = [construire_heros(anime=True), construire_boum(), construire_scene()]
        for sc in scenes:
            R.reglages(sc, (2160, 3840), 64, transparent=sc.name.startswith('heros'))
        for im in bpy.data.images:
            if im.source == 'FILE' and not im.packed_file:
                im.pack()
        bpy.context.scene.name = 'atelier'
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(a.sortie, 'gumboum-sachet-le.blend'), compress=True)
        return
    if a.visuel == 'levitation':
        sc = construire_heros(anime=True)
        d, fin = (int(x) for x in a.frames.split('-'))
        sc.frame_start, sc.frame_end = d, fin
        R.rendre_levitation(sc, os.path.join(a.sortie, 'levitation-sachet-le'),
                            res if a.res != '2160x3840' else (1080, 1350), a.samples or 24)
        return
    sc = {'heros': construire_heros, 'boum': construire_boum, 'scene': construire_scene}[a.visuel]()
    defaut = {'heros': 32, 'boum': 40, 'scene': 32}[a.visuel]
    R.reglages(sc, res, a.samples or defaut, transparent=(a.visuel == 'heros'))
    R.rendre(sc, os.path.join(a.sortie, f'maitre-sachet-le-{a.visuel}.png'), sc.frame_start)


if __name__ == '__main__':
    main()
