"""Assemble les livrables à partir des rendus maîtres (recadrages 4:5 / 1:1 / 9:16, fonds, vidéos).

  python3 assembler.py --rendus ./rendus --livraison ../        (dossier assets/visuels)

Les rendus maîtres sont en 9:16 (2160×3840). Le cadre 4:5 (2160×2700) en est le centre : c'est
aussi la zone sûre des stories (15 % libres en haut et en bas). Le 1:1 est le carré central.
"""
import os, sys, json, argparse, subprocess
import numpy as np
from PIL import Image

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import etiquettes_design as E

W, H = 2160, 3840


def cadre_45(im):
    y0 = (im.height - im.width * 5 // 4) // 2
    return im.crop((0, y0, im.width, y0 + im.width * 5 // 4))


def cadre_11(im):
    y0 = (im.height - im.width) // 2
    return im.crop((0, y0, im.width, y0 + im.width))


def sur_fond(im, fond):
    f = fond.convert('RGBA').resize(im.size)
    f.alpha_composite(im.convert('RGBA'))
    return f.convert('RGB')


def png(im, chemin):
    im.save(chemin, compress_level=6)
    print('  ', os.path.basename(chemin), im.size)


def declinaisons(maitre, base, dest, fond=None, carre_plein=False, suff=('-1x1', '-9x16'), transparent_45=None):
    im = Image.open(maitre)
    im.load()
    plein = sur_fond(im, fond) if fond is not None else im.convert('RGB')
    png(cadre_45(plein), os.path.join(dest, base + '.png'))
    if transparent_45:
        png(cadre_45(im.convert('RGBA')), os.path.join(dest, transparent_45))
    if carre_plein:
        png(cadre_11(plein), os.path.join(dest, base + '-carre.png'))
    if suff[0]:
        png(cadre_11(plein).resize((1080, 1080), Image.LANCZOS), os.path.join(dest, base + suff[0] + '.png'))
    if suff[1]:
        png(plein.resize((1080, 1920), Image.LANCZOS), os.path.join(dest, base + suff[1] + '.png'))


def video(dossier, fond, sortie_base, ips=24):
    """Assemble la boucle : fond + ombre (modulée par la hauteur) + produit (décalé) + gummies."""
    dec = json.load(open(os.path.join(dossier, 'decalages.json')))
    produit = Image.open(os.path.join(dossier, 'produit.png')).convert('RGBA')
    ombre = Image.open(os.path.join(dossier, 'ombre.png')).convert('RGBA')
    fond = fond.convert('RGBA').resize(produit.size)
    a = np.asarray(ombre.getchannel('A'), np.float32)
    ys, xs = np.nonzero(a > 8)
    cx, cy = (xs.mean(), ys.mean()) if len(xs) else (produit.width / 2, produit.height * 0.85)
    zs = [v[1] for v in dec.values()]
    zm, za = (max(zs) + min(zs)) / 2, max(1e-6, (max(zs) - min(zs)) / 2)
    tmp = os.path.join(dossier, 'compo')
    os.makedirs(tmp, exist_ok=True)
    trames = sorted(int(k) for k in dec)
    b0 = float(np.percentile(a, 40))                     # voile léger du sol (constant)
    noyau = np.clip(a - b0, 0, None)                      # ombre portée proprement dite
    socle = np.minimum(a, b0)
    for i, fr in enumerate(trames):
        dy, z = dec[str(fr)]
        h = (z - zm) / za                                # -1 (bas) .. +1 (haut)
        op = 1 - 0.22 * h                                # plus haut = ombre plus légère
        o = ombre.copy()
        o.putalpha(Image.fromarray(np.clip(socle + noyau * op, 0, 255).astype(np.uint8)))
        img = fond.copy()
        img.alpha_composite(o)
        p = produit.transform(produit.size, Image.AFFINE, (1, 0, 0, 0, 1, -dy), Image.BICUBIC)
        img.alpha_composite(p)
        g = Image.open(os.path.join(dossier, f'g_{fr:04d}.png')).convert('RGBA')
        img.alpha_composite(g)
        img.convert('RGB').save(os.path.join(tmp, f'c_{i:04d}.png'), compress_level=1)
    entree = ['-framerate', str(ips), '-i', os.path.join(tmp, 'c_%04d.png')]
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *entree, '-c:v', 'libx264', '-preset', 'slow', '-crf', '17',
                    '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sortie_base + '.mp4'], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *entree, '-c:v', 'libvpx-vp9', '-b:v', '0', '-crf', '30',
                    '-row-mt', '1', '-deadline', 'good', '-cpu-used', '2', '-pix_fmt', 'yuv420p', sortie_base + '.webm'],
                   check=True)
    print('  ', os.path.basename(sortie_base), '.mp4 / .webm')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rendus', default=os.path.join(ICI, 'rendus'))
    ap.add_argument('--livraison', required=True)
    ap.add_argument('--quoi', default='tout')
    a = ap.parse_args()
    R, D = a.rendus, a.livraison
    os.makedirs(D, exist_ok=True)
    E.fond_turquoise(os.path.join(R, 'fond-turquoise.png'), W, H)
    E.fond_arc_en_ciel(os.path.join(R, 'fond-arc-en-ciel.png'), W, H)
    turq = Image.open(os.path.join(R, 'fond-turquoise.png'))
    arc = Image.open(os.path.join(R, 'fond-arc-en-ciel.png'))
    q = a.quoi
    ok = lambda nom: os.path.exists(os.path.join(R, nom)) and (q == 'tout' or q in nom)
    for f in ('beaute', 'sommeil', 'energie'):
        if ok(f'maitre-{f}-heros.png'):
            declinaisons(os.path.join(R, f'maitre-{f}-heros.png'), f'gumboum-{f}-heros', D, fond=turq,
                         transparent_45=f'gumboum-{f}-heros-transparent.png')
        if ok(f'maitre-{f}-macro.png'):
            declinaisons(os.path.join(R, f'maitre-{f}-macro.png'), f'gumboum-{f}-macro', D, suff=(None, '-9x16'))
        if ok(f'maitre-{f}-macro-1x1.png'):
            im = Image.open(os.path.join(R, f'maitre-{f}-macro-1x1.png')).convert('RGB')
            png(im.resize((1080, 1080), Image.LANCZOS), os.path.join(D, f'gumboum-{f}-macro-1x1.png'))
        if ok(f'maitre-{f}-scene.png'):
            declinaisons(os.path.join(R, f'maitre-{f}-scene.png'), f'gumboum-{f}-scene', D)
        lv = os.path.join(R, f'levitation-{f}')
        if os.path.exists(os.path.join(lv, 'decalages.json')) and (q in ('tout', 'video', f)):
            video(lv, cadre_45(turq).resize((1080, 1350)), os.path.join(D, f'gumboum-{f}-levitation'))
    if ok('maitre-signature-boum.png'):
        declinaisons(os.path.join(R, 'maitre-signature-boum.png'), 'gumboum-signature-boum', D, carre_plein=True)
    # sachet édition limitée (suffixes -carre / -story)
    if ok('maitre-sachet-le-heros.png'):
        im = Image.open(os.path.join(R, 'maitre-sachet-le-heros.png'))
        png(cadre_45(im.convert('RGBA')), os.path.join(D, 'gumboum-sachet-le-heros.png'))
        plein = sur_fond(im, arc)
        png(cadre_45(plein), os.path.join(D, 'gumboum-sachet-le-heros-fond.png'))
        png(cadre_11(plein).resize((1080, 1080), Image.LANCZOS), os.path.join(D, 'gumboum-sachet-le-heros-carre.png'))
        png(plein.resize((1080, 1920), Image.LANCZOS), os.path.join(D, 'gumboum-sachet-le-heros-story.png'))
    for v in ('boum', 'scene'):
        if ok(f'maitre-sachet-le-{v}.png'):
            declinaisons(os.path.join(R, f'maitre-sachet-le-{v}.png'), f'gumboum-sachet-le-{v}', D, suff=('-carre', '-story'))
    lv = os.path.join(R, 'levitation-sachet-le')
    if os.path.exists(os.path.join(lv, 'decalages.json')) and q in ('tout', 'video', 'sachet'):
        video(lv, cadre_45(arc).resize((1080, 1350)), os.path.join(D, 'gumboum-sachet-le-levitation'))


if __name__ == '__main__':
    main()
