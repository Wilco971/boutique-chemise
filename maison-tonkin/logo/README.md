# Maison Tonkin — logo

Le logo associe un **monogramme « MT »** (le T or, dont la barre flotte au-dessus du M et dont le
fût le traverse, dans un double anneau, sur une mèche de cheveux effilée) et le **logotype
« MAISON TONKIN »** en Cormorant Garamond, capitales espacées. Les lettres sont vectorisées :
les fichiers s'affichent à l'identique partout, sans police installée.

## Fichiers

| Usage | Sur fond clair | Sur fond sombre |
|---|---|---|
| Logo horizontal (en-tête, documents) | `maison-tonkin-horizontal.svg` | `maison-tonkin-horizontal-clair.svg` |
| Logo vertical (réseaux, packaging, étiquettes) | `maison-tonkin-vertical.svg` | `maison-tonkin-vertical-clair.svg` |
| Monogramme seul (avatar, tampon, sceau) | `maison-tonkin-monogramme.svg` | `maison-tonkin-monogramme-clair.svg` |
| Logotype seul (texte) | `maison-tonkin-logotype.svg` | `maison-tonkin-logotype-clair.svg` |

Chaque SVG existe aussi en PNG haute définition : `-transparent.png` (fond transparent) et
`-fond-creme.png` / `-fond-brun.png` (fond plein).

Favicon : `favicon.svg`, `favicon.ico` (16, 32, 48 px), `favicon-32.png`, `favicon-180.png`
(icône iPhone), `favicon-192.png` et `favicon-512.png` (Android, réseaux).

## Version 3D animée (Blender)

Dossier `3d/` : l'emblème MT en métal doré (M champagne, T or), avec ses anneaux et sa mèche.
Il oscille doucement pendant qu'une bande de lumière glisse sur les lettres.

- `embleme-mt-or.webm` et `embleme-mt-or.mp4` : boucle de 4 s, 640×640, sur le fond `#171310`
- `embleme-mt-or-poster.webp` : image de repli (première image de la boucle)
- `embleme-mt-or-3d-transparent.png` : l'emblème 3D en pleine lumière, fond transparent
- `embleme-mt-or.blend` : la scène Blender (police intégrée), à ouvrir dans Blender 4.2 ou plus

Dans la vitrine, l'emblème 3D apparaît sur l'écran d'ouverture et comme sceau posé sur la
mèche du pied de page. Pour refaire le rendu : `sources/generer-embleme-3d.py` (Cycles), puis
`sources/assembler-video.sh` pour les vidéos.

## Palette

| Couleur | Code | Rôle |
|---|---|---|
| Brun profond | `#2a1d14` | lettres sur fond clair |
| Or | `#a97c50` | T, anneaux, mèche sur fond clair |
| Crème | `#f6eee2` | lettres sur fond sombre |
| Or clair | `#d9ab74` | T, anneaux, mèche sur fond sombre |
| Noir chaud | `#171310` | fond sombre |
| Crème clair | `#faf6f0` | fond clair |

Typographie : Cormorant Garamond (titres, logo), Jost (textes) — polices libres (licence SIL OFL).

## Règles

- Garder une marge libre autour du logo au moins égale à la hauteur du « M » du logotype.
- Ne pas déformer, recolorer hors palette, ni ajouter d'ombre ou de contour.
- Monogramme seul en dessous de 24 px : utiliser le favicon (sans anneau ni mèche).

`sources/generer-logo.py` régénère tous les fichiers à partir des polices.
