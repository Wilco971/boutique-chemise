"""Animation « BOUM » GUMBOUM : le bouchon est projeté et les gummies jaillissent du pot.

Même scène que le visuel signature (regenerer.construire_boum : pot GUMBOUM turquoise ouvert,
60 gummies des trois formules, nuage de sucre, éclairage dramatique, même caméra).
La dernière image reprend la composition du visuel signature.

Déroulé (24 i/s, 100 images = 4,2 s) :
  1-25   plan serré sur le pot fermé : il tremble de plus en plus, le bouchon se soulève (pression)
  26     BOUM : flash dans le pot, secousse de la caméra, le bouchon est projeté, les gummies jaillissent
  28-50  la caméra recule d'un coup et révèle l'explosion ; quelques gummies foncent vers l'objectif
  50-FIN dérive lente, composition finale = visuel signature

Chaque image est posée en Python (transformations calculées, pas d'images clés) puis rendue avec
Cycles en données persistantes (le BVH de la scène est réutilisé d'une image à l'autre).

    python3 boum_anime.py -- --sortie rendus/boum-anime --samples 20 [--images 1-84] [--res 1080x1350]

Encodage (lecture unique sur le site, pas de boucle) :
    ffmpeg -framerate 24 -i rendus/boum-anime/f%03d.png -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -movflags +faststart gumboum-boum-anime.mp4
    ffmpeg -framerate 24 -i rendus/boum-anime/f%03d.png -c:v libvpx-vp9 -crf 38 -b:v 0 -row-mt 1 gumboum-boum-anime.webm
Affiche : dernière image (f100) en WebP -> assets/web/boum-anime-fin.webp
"""
import os, sys, math, random, argparse
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import bpy
from mathutils import Vector, Matrix, Euler
import regenerer as R

FPS = 24
FIN = 100           # 4,2 s
POP = 26            # image du BOUM
H_POT = 2.2


def ease_out(u, p=4):
    u = min(1.0, max(0.0, u))
    return 1 - (1 - u) ** p


def construire():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = R.construire_boum()
    racine = sc.objects['pot_marque']
    bouchon = sc.objects['pot_marque_bouchon']
    nuage = sc.objects['nuage_sucre']
    gummies = sorted([o for o in sc.objects if o.name.startswith('gummy_boum_')], key=lambda o: int(o.name.split('_')[-1]))
    base_rot = racine.rotation_euler.copy()
    base_loc = racine.location.copy()
    sc.view_layers[0].update()
    mw = racine.matrix_world.copy()
    bouche = mw @ Vector((0, 0, 2.48))
    axe = (mw.to_3x3() @ Vector((0, 0, 1))).normalized()
    lid_final = bouchon.matrix_world.copy()
    cam = sc.camera
    cam_final = cam.matrix_world.copy()
    lens_final = cam.data.lens
    cible_finale = Vector((0, 0, 4.6))
    centre_pot = mw @ Vector((0, 0, 1.15))
    # flash du BOUM : lumière ponctuelle dans la bouche du pot
    fl = bpy.data.lights.new('flash_boum', 'POINT')
    fl.energy = 0.0
    fl.color = (1.0, 0.93, 0.8)
    fl.shadow_soft_size = 0.4
    flash = bpy.data.objects.new('flash_boum', fl)
    sc.collection.objects.link(flash)
    flash.location = bouche + axe * 0.45
    nuage_final = nuage.matrix_world.copy()
    rnd = random.Random(424242)
    perp1 = axe.orthogonal().normalized()
    perp2 = axe.cross(perp1).normalized()
    plan = []
    for g in gummies:
        p = g.location.copy()
        s = (p - bouche).length
        r0 = rnd.uniform(0, 0.42)
        a0 = rnd.uniform(0, 2 * math.pi)
        depart = bouche - axe * 0.35 + perp1 * (r0 * math.cos(a0)) + perp2 * (r0 * math.sin(a0))
        lancement = POP + (1 - min(1, s / 7.4)) * 3 + rnd.uniform(0, 2.5)
        duree = 8 + s * 2.6 + rnd.uniform(-1.5, 2)
        direction = (p - bouche).normalized()
        plan.append(dict(obj=g, p=p, rot=Vector(g.rotation_euler[:]), taille=g.scale[0], depart=depart,
                         t0=lancement, T=duree, dir=direction,
                         spin=Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))) * rnd.uniform(5, 10),
                         arc=perp1 * rnd.uniform(-0.5, 0.5) + perp2 * rnd.uniform(-0.5, 0.5),
                         derive=rnd.uniform(0.006, 0.014)))
    # quelques gummies foncent vers l'objectif et sortent du cadre (copies des gummies de la scène)
    cl = cam_final.to_3x3()
    droite, haut, avant = cl @ Vector((1, 0, 0)), cl @ Vector((0, 1, 0)), cl @ Vector((0, 0, -1))
    oeil = cam_final.to_translation()
    for k in range(9):
        src = gummies[k * 6 % len(gummies)]
        g = src.copy()
        sc.collection.objects.link(g)
        cote = -1 if k % 2 else 1
        fin = oeil + avant * rnd.uniform(0.6, 2.2) + droite * cote * rnd.uniform(1.6, 3.2) + haut * rnd.uniform(-1.4, 2.4)
        plan.append(dict(obj=g, p=fin, rot=Vector(src.rotation_euler[:]), taille=src.scale[0] * rnd.uniform(1.0, 1.3),
                         depart=bouche - axe * 0.3, t0=POP + rnd.uniform(0.5, 4), T=rnd.uniform(13, 19), dir=(fin - bouche).normalized(),
                         spin=Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))) * rnd.uniform(6, 12),
                         arc=Vector((0, 0, 0)), derive=0.25, rapide=True))
    return sc, dict(racine=racine, bouchon=bouchon, nuage=nuage, base_rot=base_rot, base_loc=base_loc,
                    lid_final=lid_final, nuage_final=nuage_final, plan=plan, axe=axe, bouche=bouche,
                    cam=cam, cam_final=cam_final, lens_final=lens_final, cible_finale=cible_finale,
                    centre_pot=centre_pot, flash=flash)


def matrice_pot(E, f):
    """Pot : frémissement croissant avant le BOUM, petit recul juste après."""
    rx = ry = rz = 0.0
    sz = 1.0
    if 6 <= f < POP:
        a = ((f - 6) / (POP - 6)) ** 1.6
        sgn = 1 if (f // 2) % 2 == 0 else -1
        rx = math.radians(4.0 * a) * sgn
        ry = math.radians(2.6 * a) * -sgn
        rz = math.radians(2.0 * a) * math.sin(f * 1.7)
        if f >= POP - 4:
            sz = 1 - 0.035 * (f - (POP - 5)) / 4           # se tasse avant d'exploser
    elif POP <= f < POP + 10:
        u = (f - POP) / 10
        sz = 1 + 0.045 * math.sin(math.pi * u) * (1 - u)  # rebond
        rx = math.radians(-1.8) * (1 - u) * math.cos(u * 9)
    rot = Euler((E['base_rot'].x + rx, E['base_rot'].y + ry, E['base_rot'].z + rz))
    m = Matrix.Translation(E['base_loc']) @ rot.to_matrix().to_4x4()
    return m @ Matrix.Diagonal((1, 1, sz, 1))


def poser(sc, E, f):
    m_pot = matrice_pot(E, f)
    E['racine'].matrix_world = m_pot
    # bouchon
    b = E['bouchon']
    ferme = m_pot @ Matrix.Translation((0, 0, H_POT - 0.02))
    lf = E['lid_final']
    if f < POP:
        soul = 0.0 if f < POP - 8 else 0.06 * ((f - (POP - 8)) / 8) * (1 + 0.6 * math.sin(f * 3.1))
        b.matrix_world = ferme @ Matrix.Translation((0, 0, soul))
    else:
        ferme0 = matrice_pot(E, POP - 1) @ Matrix.Translation((0, 0, H_POT - 0.02))
        u = (f - POP) / 16
        e = ease_out(u, 4)
        l0, q0, _ = ferme0.decompose()
        l1, q1, s1 = lf.decompose()
        loc = l0.lerp(l1, e) + Vector((0, 0, 1.4)) * math.sin(math.pi * min(1, u)) * 0.6
        if u > 1:   # dérive après l'arrivée
            loc = l1 + (l1 - l0).normalized() * 0.018 * (f - POP - 16)
        q = q0.slerp(q1, e)
        spin = Matrix.Rotation(-4 * math.pi * (1 - e), 4, 'X') if u < 1 else Matrix.Rotation(-0.006 * (f - POP - 16), 4, 'X')
        b.matrix_world = Matrix.Translation(loc) @ q.to_matrix().to_4x4() @ spin @ Matrix.Diagonal((*s1, 1))
    # gummies
    for g in E['plan']:
        o = g['obj']
        if f < g['t0']:
            o.hide_render = True
            o.location = g['depart']
            continue
        o.hide_render = False
        u = (f - g['t0']) / g['T']
        e = u if g.get('rapide') else ease_out(u, 5)
        if u <= 1:
            pos = g['depart'].lerp(g['p'], e) + g['arc'] * math.sin(math.pi * u) * 0.5
            rot = g['rot'] + g['spin'] * (1 - e)
        else:
            dt = f - g['t0'] - g['T']
            pos = g['p'] + g['dir'] * g['derive'] * dt
            rot = g['rot'] + g['spin'] * 0.004 * dt
        o.location = pos
        o.rotation_euler = Euler(rot[:])
        o.scale = (g['taille'] * (0.45 + 0.55 * min(1, u * 3.5)),) * 3
    # flash : pic au BOUM puis décroissance rapide
    t = f - POP
    E['flash'].data.energy = 0.0 if t < 1 else 26000.0 * math.exp(-(t - 1) / 2.6)
    # caméra : plan serré qui avance doucement, secousse au BOUM, puis recul rapide jusqu'au cadre du visuel signature
    cf, lf = E['cam_final'], E['lens_final']
    oeil_f, cible_f, centre = cf.to_translation(), E['cible_finale'], E['centre_pot']
    dir_f = (oeil_f - centre).normalized()
    if f < POP + 2:
        e = 0.0
        dist = 6.4 - 1.0 * ease_out(f / (POP + 2), 2)
    else:
        e = ease_out((f - POP - 2) / 22, 3)
        dist = 5.4
    oeil0 = centre + dir_f * dist
    oeil = oeil0.lerp(oeil_f, e)
    cible = centre.lerp(cible_f, e)
    lens = 50 + (lf - 50) * e
    if 0 <= t < 14:
        amp = 0.16 * math.exp(-t / 4.0)
        oeil = oeil + Vector((math.sin(t * 7.3), 0.3 * math.sin(t * 5.1), math.cos(t * 6.7))) * amp
        cible = cible + Vector((math.sin(t * 4.9), 0, math.cos(t * 8.3))) * amp * 0.6
    cam = E['cam']
    cam.matrix_world = Matrix.Translation(oeil) @ (cible - oeil).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
    cam.data.lens = lens
    if cam.data.dof.use_dof:
        cam.data.dof.focus_distance = (oeil - centre.lerp(cible_f, e * 0.9)).length
    # nuage de sucre : se déploie depuis la bouche du pot
    n = E['nuage']
    if f < POP + 1:
        n.hide_render = True
    else:
        n.hide_render = False
        e = ease_out((f - POP - 1) / 22, 4)
        k = 0.22 + 0.78 * e
        lf_, qf, sf = E['nuage_final'].decompose()
        n.matrix_world = Matrix.Translation(lf_) @ qf.to_matrix().to_4x4() @ Matrix.Diagonal((k, k, k, 1))


def main():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser()
    ap.add_argument('--sortie', default=os.path.join(ICI, 'rendus', 'boum-anime'))
    ap.add_argument('--samples', type=int, default=24)
    ap.add_argument('--res', default='1080x1350')
    ap.add_argument('--images', default=f'1-{FIN}')
    a = ap.parse_args(argv)
    os.makedirs(a.sortie, exist_ok=True)
    i0, i1 = (int(x) for x in a.images.split('-')) if '-' in a.images else (int(a.images),) * 2
    sc, E = construire()
    R.reglages(sc, tuple(int(x) for x in a.res.split('x')), a.samples, transparent=False)
    sc.render.use_persistent_data = True
    sc.render.image_settings.file_format = 'PNG'
    for f in range(i0, i1 + 1):
        chemin = os.path.join(a.sortie, f'f{f:03d}.png')
        if os.path.exists(chemin):
            continue
        poser(sc, E, f)
        sc.view_layers[0].update()
        R.rendre(sc, chemin)
        print('IMAGE', f, flush=True)


if __name__ == '__main__':
    main()
