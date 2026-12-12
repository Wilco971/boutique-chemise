# Prompt n°8 — Packaging : prendre en main les fichiers vectoriels des étiquettes GUMBOUM

## Contexte

GUMBOUM = marque de gummies, 3 formules (Beauté, Sommeil, Énergie) + un sachet
Édition Limitée Arc-en-ciel. La boutique est ce dépôt (`Wilco971/boutique-chemise`).
Les visuels officiels des pots sont dans `assets/visuels/` ; les textures
d'étiquettes officielles (4096 × 2048) sont dans `assets/visuels/etiquettes/`
(`gumboum-etiquette-beaute.png`, `-sommeil`, `-energie`, `-sachet-le`) et les
dessus de bouchons dans le même dossier (`gumboum-bouchon-*.png`).

Lancement prioritaire : États-Unis (boutique en anglais, prix USD, cadre
FDA/FTC). Fournisseur : ZOOMSHEAL (Guangzhou) — devis et composition définitive
encore en attente.

## Travail déjà fait (par Jean, l'assistant de Wilco) — à récupérer, pas à refaire

Dossier `packaging/` de ce dépôt :

- `generer-vectoriels.py` : générateur Python des fichiers d'étiquettes.
  Il produit, pour chaque formule : l'étiquette complète (SVG + aperçu PNG +
  PDF propre), un aperçu du dos seul, le logo vectoriel et les dessus de
  bouchons. Dépendances : Python 3, `cairosvg`, police **Baloo 2 ExtraBold**
  (à installer pour que les aperçus soient fidèles).
- Principe de construction des étiquettes, à conserver :
  - **Face avant = la texture officielle du site intégrée telle quelle** en
    haute résolution dans le fichier. Ce n'est PAS un dessin vectoriel.
  - **Dos = panneau « Supplement Facts » vectoriel** (format US), dessiné
    centré sur le raccord arrière : dans le fichier complet, il apparaît donc
    coupé en deux moitiés sur les bords gauche et droit — c'est normal pour
    une étiquette qui s'enroule autour du pot.
- Le générateur de Jean lisait les textures depuis un dossier local
  `refs-site/` : adapter le chemin vers `assets/visuels/etiquettes/` de ce
  dépôt (correspondance : `etiquette-beaute-source.png` →
  `gumboum-etiquette-beaute.png`, idem sommeil/énergie).
- Gabarit actuel **provisoire : 200 × 100 mm** (standard pot 60 gummies), en
  attendant les dimensions réelles du pot ZOOMSHEAL.
- Toutes les valeurs du Supplement Facts sont en **« TBD »** : aucun chiffre
  n'a été inventé.

## RÈGLE ABSOLUE (leçon du 12/12/2026, exigée par Wilco)

**Ne jamais redessiner les nounours ni la face avant.** Les nounours du site
sont des rendus 3D translucides : toute tentative de les redessiner en
vectoriel donne un résultat différent, et Wilco l'a déjà refusé deux fois.
La face avant reste l'illustration d'origine, à l'identique. Même règle pour
toute copie d'un modèle fourni : copier la forme à l'identique, n'ajouter que
les éléments propres au produit.

## Tâches

1. **Prise en main** : installer les dépendances, adapter le chemin des
   textures, régénérer les 3 étiquettes + logo + bouchons, et vérifier que les
   sorties correspondent au design actuel du site (comparer avec
   `assets/visuels/gumboum-*-heros.png`).
2. **Étiquette du sachet Édition Limitée Arc-en-ciel** : créer le fichier sur
   le même principe (avant = texture officielle
   `gumboum-etiquette-sachet-le.png` intégrée telle quelle ; dos US structuré
   en TBD). Format doypack : gabarit provisoire à documenter comme tel.
3. **Version US des faces avant** (à préparer en parallèle, sans écraser la
   version actuelle) : textes « BEAUTY » / « SLEEP » / « ENERGY » et
   « 60 GUMMIES • DIETARY SUPPLEMENT », composition et design strictement
   identiques. Méthode libre (réédition de la texture ou calque), mais le
   rendu final doit rester visuellement identique à la version actuelle,
   textes mis à part.
4. **Bouchons** : aligner les dessus de bouchons vectoriels sur les textures
   officielles `gumboum-bouchon-*.png` (même règle : ne pas redessiner ce qui
   existe en illustration d'origine si le rendu diffère).
5. **Préparation impression** — uniquement quand les dimensions réelles du
   pot ZOOMSHEAL seront connues : ajuster le gabarit, ajouter le fond perdu
   de 3 mm, convertir les textes en contours, exporter un PDF prêt à imprimer
   par formule.

## Interdits

- **Ne rien inventer** : valeurs nutritionnelles, code-barres, adresse de
  distributeur US, allégations. Laisser « TBD » tant que la source officielle
  (composition/CoA ZOOMSHEAL, code GS1 US) n'est pas reçue.
- Ne pas modifier le design de la face avant (voir règle absolue).
- Aucune dépense, aucun envoi à des tiers.

## Points en attente (à signaler, pas à trancher)

- Dimensions réelles du pot et composition définitive : en attente de
  l'expert commercial ZOOMSHEAL (décision de Wilco : aucune relance).
- Code-barres GS1 US et adresse du distributeur US : non créés.
- Grille de prix USD de la boutique : provisoire, à valider par Wilco.

## Compte rendu

Consigner dans `REPRISE.md` : ce qui a été régénéré ou modifié, les écarts
constatés par rapport au design du site, et les points restés en attente.
