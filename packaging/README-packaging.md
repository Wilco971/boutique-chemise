# Packaging GUMBOUM — vectoriels d'impression (v1, gabarit provisoire)

Produits par Jean le 2026-12-12, à la demande de Wilco. Marché visé : **États-Unis** (décision du 2026-12-12).

## Fichiers

| Fichier | Contenu |
|---|---|
| `etiquette-gumboum-beaute.svg` | Étiquette pot Beauté (face avant + face arrière, développé à plat) |
| `etiquette-gumboum-sommeil.svg` | Étiquette pot Sommeil |
| `etiquette-gumboum-energie.svg` | Étiquette pot Énergie |
| `gumboum-logo.svg` | Logotype GUMBOUM (version turquoise + version blanche sur fond turquoise) |
| `gumboum-bouchons.svg` | Dessus de bouchon des 3 formules (GUMBOUM blanc sur couleur de formule) |
| `apercus/*.png` | Aperçus avec filigrane « DRAFT — VALUES TBD » (ne pas imprimer) |
| `apercus/*.pdf` | PDF vectoriels propres, sans filigrane |
| `generer-vectoriels.py` | Script générateur : toute correction se fait là, puis régénération |

## Spécifications

- **Gabarit provisoire : étiquette 200 × 100 mm**, développé à plat (face arrière à gauche, face avant à droite). C'est un format standard de pot de 60 gummies — **à ajuster dès que ZOOMSHEAL confirme les dimensions réelles du pot** (le script change de taille en deux constantes).
- Avant impression définitive : ajouter **3 mm de fond perdu** tout autour et convertir les textes en contours (l'imprimeur le fait, ou Claude dans Illustrator).
- Police du logotype et des titres : **Baloo 2 ExtraBold** (Google Fonts, libre). Corps de texte : sans-serif neutre (DejaVu Sans dans cette v1, remplaçable par Helvetica/Arial à la production).
- Couleurs : turquoise de marque `#0FB5AE` ; Beauté dégradé `#FFC4B2 → #F0567A`, pastille `#C2335C` ; Sommeil dégradé `#8A6FC0 → #3A2568`, pastille `#241647` ; Énergie dégradé `#FFD93B → #FF8A1E`, pastille `#C25E00`.
- Design conforme à la fiche imposée (`prompts/ajout-design-etiquette.md`) : dégradé par formule, bandeau turquoise en arc, GUMBOUM en très grosses lettres blanches avec ombre douce, éclat « BOUM » ton sur ton, pastille de formule, frise de **nounours (gummy bears)** en bas — forme précisée par Wilco le 2026-12-12 —, mentions avant limitées à « 60 GUMMIES » et « DIETARY SUPPLEMENT ».

## À compléter avant impression (rien n'a été inventé)

1. **Valeurs du Supplement Facts** : tous les montants sont en « TBD ». Ils viendront du certificat d'analyse (CoA) et de la composition définitive ZOOMSHEAL (biotine/zinc, mélatonine, vitamines B, calories, sucres).
2. **Dimensions réelles du pot** ZOOMSHEAL (diamètre, hauteur d'étiquette) → ajustement du gabarit.
3. **Code-barres** définitif (GS1 US) → remplacement de l'emplacement « BARCODE TBD ».
4. **Adresse du distributeur** aux États-Unis (la ligne actuelle ne montre que « Distributed by GUMBOUM — gumboum.com »).
5. **Arôme** de chaque formule (non affiché en v1) si Wilco veut le mentionner en face avant.
6. Revalidation des allégations US sur la composition définitive (voir prompt n°7).

## Reste à produire ensuite

- Étiquette du **sachet Édition Limitée Arc-en-ciel** (doypack) sur le même principe.
- Déclinaison des vectoriels en gabarit **étiquette UE** si un lancement européen est décidé plus tard.

## Mise à jour 2026-12-12 (soir) — face avant = illustration du site

À la demande de Wilco, la face avant des étiquettes n'est plus redessinée :
c'est l'illustration d'origine du site (texture officielle de la boutique,
`refs-site/etiquette-<formule>-source.png`, 4096×2048) intégrée telle quelle
dans le fichier — les nounours sont donc strictement identiques à ceux du site
(ce sont des rendus 3D, pas des dessins vectoriels : les redessiner donnait un
résultat différent). Le panneau Supplement Facts (dos, US) reste vectoriel,
centré sur le raccord arrière : dans le fichier complet il apparaît coupé en
deux moitiés sur les bords gauche et droit, c'est normal pour une étiquette
qui s'enroule ; l'aperçu `apercus/dos-<formule>.png` le montre en entier.

## Correction 2026-12-12 (soir, après relecture)

- Dos corrigé : l'emplacement code-barres ne recouvre plus le texte
  « SUGGESTED USE » et les textes du dos ont une vraie marge gauche
  (ils démarraient au bord du panneau). Les 3 étiquettes (SVG + PDF + PNG)
  ont été régénérées et vérifiées visuellement.
- Nouveaux aperçus `apercus/lecture-<formule>.png` : même étiquette pivotée
  pour lire la face avant (gauche, illustration du site inchangée, nounours
  identiques) et le dos entier (droite) sans la coupure du raccord.
  **Aperçus de lecture uniquement, ne pas imprimer** — le fichier
  d'impression garde le raccord au centre du dos.
