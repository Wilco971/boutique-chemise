"""Fond paillettes animé (prompt n°14) — construit la scène Blender et rend la boucle.

    python3 scene_paillettes.py build                 -> crée fond-paillettes.blend (image empaquetée)
    python3 scene_paillettes.py render DEBUT FIN       -> rend les images DEBUT..FIN-1 dans rendus/

Principe : l'image source sur un plan (émission pure, caméra orthographique fixe, gestion des couleurs
« Standard » pour garder les couleurs exactes), puis des effets ajoutés dans le shader, tous périodiques
sur 240 images (8 s à 30 i/s) pour une boucle parfaite :
  1. scintillement des paillettes déjà présentes (les points clairs de l'image s'allument et s'éteignent,
     chaque grain avec sa phase et une fréquence entière 1, 2 ou 3 tours par boucle) ;
  2. petites étoiles à 4 branches qui flashent brièvement, couleur prise dans l'image ;
  3. deux couches de reflets bokeh très doux qui dérivent sur un petit cercle (retour au point de départ) ;
  4. un balayage lumineux diagonal léger, hors champ au début et à la fin de la boucle.
"""
import math, os, sys
import bpy

ICI = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(ICI, "fond-hero-paillettes-sephora.webp")
BLEND = os.path.join(ICI, "fond-paillettes.blend")
N = 240                      # images par boucle (8 s × 30 i/s)
W, H = 1080, 1432            # même ratio que la source 1376 × 1824 (0,754)
ASP = 1376 / 1824


def construire():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = 8
    sc.cycles.use_adaptive_sampling = False
    sc.cycles.use_denoising = False
    sc.cycles.max_bounces = 0
    sc.cycles.filter_width = 1.2
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100
    sc.render.fps = 30
    sc.frame_start, sc.frame_end = 0, N - 1
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.view_settings.exposure = 0
    sc.view_settings.gamma = 1
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.render.image_settings.color_depth = "8"
    sc.render.use_persistent_data = True
    world = bpy.data.worlds.new("Monde"); world.color = (0, 0, 0); sc.world = world

    # plan au ratio de l'image, caméra orthographique qui le cadre exactement
    bpy.ops.mesh.primitive_plane_add(size=1)
    plan = bpy.context.active_object; plan.name = "FondPaillettes"
    plan.scale = (ASP, 1, 1)
    cam_d = bpy.data.cameras.new("Camera"); cam_d.type = "ORTHO"; cam_d.ortho_scale = 1.0
    cam = bpy.data.objects.new("Camera", cam_d); sc.collection.objects.link(cam)
    cam.location = (0, 0, 2); cam.rotation_euler = (0, 0, 0); sc.camera = cam

    img = bpy.data.images.load(SOURCE); img.pack()
    mat = bpy.data.materials.new("Paillettes"); mat.use_nodes = True
    plan.data.materials.append(mat)
    nt = mat.node_tree; nt.nodes.clear()
    nd, ln = nt.nodes, nt.links
    X = [0]
    def node(t, **kw):
        n = nd.new(t); n.location = (X[0], 0); X[0] += 40
        for k, v in kw.items():
            setattr(n, k, v)
        return n
    def math_(op, a=None, b=None, c=None, clamp=False):
        n = node("ShaderNodeMath", operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: ln.new(v, n.inputs[i])
        return n.outputs[0]
    def vmath(op, a, b=None, scale=None):
        n = node("ShaderNodeVectorMath", operation=op)
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (tuple, list)): n.inputs[i].default_value = v
            else: ln.new(v, n.inputs[i])
        if scale is not None: n.inputs[3].default_value = scale
        return n.outputs["Value"] if op in ("LENGTH", "DOT_PRODUCT", "DISTANCE") else n.outputs["Vector"]
    def sep(v):
        n = node("ShaderNodeSeparateXYZ"); ln.new(v, n.inputs[0]); return n.outputs
    def comb(x, y, z=0.0):
        n = node("ShaderNodeCombineXYZ")
        for i, v in enumerate((x, y, z)):
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: ln.new(v, n.inputs[i])
        return n.outputs[0]
    def rgb_sep(c):
        n = node("ShaderNodeSeparateColor"); ln.new(c, n.inputs[0]); return n.outputs
    def mixc(a, b, f, blend="MIX"):
        n = node("ShaderNodeMix", data_type="RGBA", blend_type=blend)
        for sock, v in ((n.inputs[0], f), (n.inputs[6], a), (n.inputs[7], b)):
            if isinstance(v, (int, float)): sock.default_value = v
            elif isinstance(v, tuple): sock.default_value = v
            else: ln.new(v, sock)
        return n.outputs[2]
    def cscale(c, f):   # couleur × facteur
        return mixc(c, (0, 0, 0, 1), 0.0) if f == 1 else vmath("SCALE", c, scale=f) if isinstance(f, (int, float)) else _cscale(c, f)
    def _cscale(c, f):
        n = node("ShaderNodeVectorMath", operation="SCALE"); ln.new(c, n.inputs[0]); ln.new(f, n.inputs[3]); return n.outputs["Vector"]
    def vadd(a, b):
        return vmath("ADD", a, b)
    TAU = 2 * math.pi

    tc = node("ShaderNodeTexCoord")
    uv = tc.outputs["UV"]
    phase_n = node("ShaderNodeValue"); phase_n.name = "Phase"; phase_n.label = "Phase (image / 240)"
    phase = phase_n.outputs[0]
    # image source
    tex = node("ShaderNodeTexImage"); tex.image = img; tex.interpolation = "Cubic"; tex.extension = "EXTEND"
    ln.new(uv, tex.inputs[0])
    C = tex.outputs["Color"]
    bw = node("ShaderNodeRGBToBW"); ln.new(C, bw.inputs[0]); L = bw.outputs[0]
    # espace carré : x × ratio, y
    P = vmath("MULTIPLY", uv, (ASP, 1.0, 0.0))

    def cellules(Pv, echelle, jitter=0.6):
        """cellules carrées : renvoie (dx, dy, r1, r2, r3) en unités de cellule, point centré + décalage aléatoire."""
        Q = vmath("SCALE", Pv, scale=echelle)
        cell = vmath("FLOOR", Q)
        wn = node("ShaderNodeTexWhiteNoise", noise_dimensions="3D"); ln.new(cell, wn.inputs[0])
        wn2 = node("ShaderNodeTexWhiteNoise", noise_dimensions="3D")
        cell2 = vmath("ADD", cell, (17.3, 41.7, 5.1)); ln.new(cell2, wn2.inputs[0])
        r = rgb_sep(wn.outputs["Color"]); r2 = rgb_sep(wn2.outputs["Color"])
        f = vmath("SUBTRACT", Q, cell)
        jit = vmath("SCALE", vmath("SUBTRACT", comb(r2[0], r2[1]), (0.5, 0.5, 0.0)), scale=jitter)
        d = vmath("SUBTRACT", vmath("SUBTRACT", f, (0.5, 0.5, 0.0)), jit)
        dx, dy, _ = sep(d)
        return dx, dy, r[0], r[1], r[2]

    def onde(rphase, rk, puissance, kmax=3):
        """(0,5 + 0,5 sin(2π(k·phase + r)))^p, k entier 1..kmax : périodique sur la boucle."""
        k = math_("ADD", math_("FLOOR", math_("MULTIPLY", rk, kmax * 0.999)), 1)
        a = math_("ADD", math_("MULTIPLY", k, phase), rphase)
        s = math_("SINE", math_("MULTIPLY", a, TAU))
        return math_("POWER", math_("ADD", math_("MULTIPLY", s, 0.5), 0.5), puissance)

    # 1. scintillement des paillettes existantes
    hl = node("ShaderNodeMapRange", interpolation_type="SMOOTHSTEP", clamp=True)
    ln.new(L, hl.inputs["Value"]); hl.inputs["From Min"].default_value = 0.70; hl.inputs["From Max"].default_value = 0.95
    dx1, dy1, a1, b1, c1 = cellules(P, 230.0, jitter=0.0)
    tw = onde(a1, b1, 4.0)
    f1 = math_("MULTIPLY", math_("MULTIPLY", hl.outputs[0], math_("SUBTRACT", math_("MULTIPLY", tw, 1.6), 0.44)), 0.65)
    out = vadd(C, _cscale(C, f1))

    # 2. étoiles à 4 branches qui flashent
    dx, dy, sr, sp, sk = cellules(P, 13.0, jitter=0.55)
    ax_, ay_ = math_("ABSOLUTE", dx), math_("ABSOLUTE", dy)
    def ex(v, k): return math_("EXPONENT", math_("MULTIPLY", v, -k))
    bras_h = math_("MULTIPLY", ex(ay_, 95.0), ex(ax_, 13.0))
    bras_v = math_("MULTIPLY", ex(ax_, 95.0), ex(ay_, 13.0))
    r2_ = math_("ADD", math_("MULTIPLY", dx, dx), math_("MULTIPLY", dy, dy))
    coeur = ex(r2_, 1400.0)
    halo = ex(r2_, 160.0)
    etoile = math_("ADD", math_("ADD", math_("MULTIPLY", math_("MAXIMUM", bras_h, bras_v), 0.85), coeur), math_("MULTIPLY", halo, 0.25))
    garde = math_("LESS_THAN", sr, 0.13)
    flash = onde(sp, sk, 14.0)
    f2 = math_("MULTIPLY", math_("MULTIPLY", math_("MULTIPLY", etoile, garde), flash), 1.25)
    col_etoile = mixc(C, (1, 1, 1, 1), 0.65)
    out = vadd(out, _cscale(col_etoile, f2))

    # 3. reflets bokeh qui dérivent sur un petit cercle (deux couches en sens contraires)
    def bokeh(echelle, rayon_derive, sens, densite, force, decal):
        cx = math_("MULTIPLY", math_("COSINE", math_("MULTIPLY", phase, TAU * sens)), rayon_derive)
        cy = math_("MULTIPLY", math_("SINE", math_("MULTIPLY", phase, TAU * sens)), rayon_derive)
        Pd = vadd(vadd(P, comb(cx, cy)), (decal, decal * 0.7, 0.0))
        bx, by, br, bp, bk = cellules(Pd, echelle, jitter=0.5)
        dist = vmath("LENGTH", comb(bx, by))
        rayon = math_("ADD", math_("MULTIPLY", bp, 0.16), 0.14)
        disque = node("ShaderNodeMapRange", interpolation_type="SMOOTHSTEP", clamp=True)
        ln.new(dist, disque.inputs["Value"])
        ln.new(rayon, disque.inputs["From Min"])
        ln.new(math_("MULTIPLY", rayon, 0.45), disque.inputs["From Max"])
        g = math_("LESS_THAN", br, densite)
        respire = math_("ADD", math_("MULTIPLY", onde(bk, bp, 1.0, kmax=1), 0.6), 0.4)
        f = math_("MULTIPLY", math_("MULTIPLY", math_("MULTIPLY", disque.outputs[0], g), respire), force)
        return _cscale(mixc(C, (1, 1, 1, 1), 0.35), f)
    out = vadd(out, bokeh(6.0, 0.010, 1.0, 0.30, 0.16, 0.0))
    out = vadd(out, bokeh(10.0, 0.007, -1.0, 0.22, 0.11, 3.7))

    # 4. balayage lumineux diagonal (hors champ au début et à la fin de la boucle)
    ux, vy, _ = sep(P)
    s = math_("ADD", math_("MULTIPLY", ux, 0.6), math_("MULTIPLY", vy, 0.8))
    prog = math_("DIVIDE", math_("SUBTRACT", phase, 0.18), 0.5, clamp=True)
    centre = math_("ADD", math_("MULTIPLY", prog, 2.1), -0.42)
    bande = ex(math_("POWER", math_("DIVIDE", math_("SUBTRACT", s, centre), 0.13), 2.0), 1.0)
    out = vadd(_cscale(out, math_("ADD", math_("MULTIPLY", bande, 0.10), 1.0)), _cscale(comb(1.0, 1.0, 1.0), math_("MULTIPLY", bande, 0.035)))

    em = node("ShaderNodeEmission"); ln.new(out, em.inputs["Color"]); em.inputs["Strength"].default_value = 1.0
    mo = node("ShaderNodeOutputMaterial"); ln.new(em.outputs[0], mo.inputs["Surface"])

    # animation de la phase dans le .blend (0 à l'image 0, 1 à l'image 240, linéaire)
    phase_n.outputs[0].default_value = 0.0
    phase_n.outputs[0].keyframe_insert("default_value", frame=0)
    phase_n.outputs[0].default_value = 1.0
    phase_n.outputs[0].keyframe_insert("default_value", frame=N)
    for fc in (mat.node_tree.animation_data.action.fcurves if hasattr(mat.node_tree.animation_data.action, "fcurves") else []):
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    phase_n.outputs[0].default_value = 0.0
    bpy.ops.wm.save_as_mainfile(filepath=BLEND, compress=True)
    print("blend enregistré :", BLEND)


def rendre(debut, fin):
    bpy.ops.wm.open_mainfile(filepath=BLEND)
    sc = bpy.context.scene
    mat = bpy.data.materials["Paillettes"]
    if mat.node_tree.animation_data:          # on règle la phase à la main, image par image
        mat.node_tree.animation_data_clear()
    ph = mat.node_tree.nodes["Phase"].outputs[0]
    os.makedirs(os.path.join(ICI, "rendus"), exist_ok=True)
    for f in range(debut, fin):
        ph.default_value = f / N
        sc.render.filepath = os.path.join(ICI, "rendus", f"f{f:03d}.png")
        bpy.ops.render.render(write_still=True)
        print("image", f, flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "build":
        construire()
    else:
        rendre(int(sys.argv[2]), int(sys.argv[3]))
