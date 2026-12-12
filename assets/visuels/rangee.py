"""Rendus « rangée » GUMBOUM pour la page d'accueil (collection 3D qui défile).

Même pipeline que les autres visuels : les scènes héros de regenerer.py / regenerer-sachet-le.py
(mêmes pots, mêmes étiquettes officielles, même éclairage studio), sans les gummies en orbite
ni l'ombre au sol, fond transparent. Le cadre est recadré sur le produit (bordure de rendu).

    python3 rangee.py -- --qui beaute,sommeil,energie,sachet-le --samples 64
Sortie : rendus/rangee-<qui>.png (RGBA)
"""
import os, sys, argparse
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
import regenerer as R


def descendants(ob):
    out = [ob]
    for c in ob.children:
        out += descendants(c)
    return out


def cadre_produit(sc, objets, marge=0.04):
    """Bordure de rendu (coordonnées normalisées) qui englobe le produit vu par la caméra."""
    xs, ys = [], []
    deps = bpy.context.evaluated_depsgraph_get()
    for o in objets:
        if o.type != 'MESH':
            continue
        oe = o.evaluated_get(deps)
        for c in oe.bound_box:
            p = world_to_camera_view(sc, sc.camera, oe.matrix_world @ Vector(c))
            xs.append(p.x)
            ys.append(p.y)
    x0, x1 = max(0, min(xs) - marge), min(1, max(xs) + marge)
    y0, y1 = max(0, min(ys) - marge), min(1, max(ys) + marge)
    return x0, x1, y0, y1


def rendre_rangee(qui, samples, res, sortie):
    if qui == 'sachet-le':
        import importlib
        S = importlib.import_module('regenerer-sachet-le')
        sc = S.construire_heros(anime=False)
    else:
        sc = R.construire_heros(qui, anime=False)
    R.reglages(sc, res, samples, transparent=True)
    for o in sc.objects:
        if o.name.startswith('gummy_') or o.name == 'sol_ombre':
            o.hide_render = True
    bpy.context.window_manager  # noqa (contexte)
    sc.view_layers[0].update()
    x0, x1, y0, y1 = cadre_produit(sc, descendants(sc.objects['produit']))
    r = sc.render
    r.use_border, r.use_crop_to_border = True, True
    r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0, x1, y0, y1
    R.rendre(sc, os.path.join(sortie, f'rangee-{qui}.png'), 1)


def main():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser()
    ap.add_argument('--qui', default='beaute,sommeil,energie,sachet-le')
    ap.add_argument('--samples', type=int, default=64)
    ap.add_argument('--res', default='2160x2700')
    ap.add_argument('--sortie', default=os.path.join(ICI, 'rendus'))
    a = ap.parse_args(argv)
    res = tuple(int(x) for x in a.res.split('x'))
    qui = a.qui.split(',')
    if len(qui) > 1:                  # un processus par produit (noms d'objets et caches propres)
        import subprocess
        for q in qui:
            subprocess.run([sys.executable, os.path.abspath(__file__), '--', '--qui', q, '--samples', str(a.samples),
                            '--res', a.res, '--sortie', a.sortie], check=True)
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    rendre_rangee(qui[0], a.samples, res, a.sortie)


if __name__ == '__main__':
    main()
