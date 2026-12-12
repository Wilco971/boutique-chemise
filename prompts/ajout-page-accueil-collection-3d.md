# Ajout — Page d'accueil GUMBOUM : la rangée 3D qui défile (code Cute Beauty, à l'identique)

## Mission

Créer la **page d'accueil** de la boutique GUMBOUM (une nouvelle page principale, séparée de la page produit qui existe déjà dans ce dépôt et qu'il ne faut **pas** modifier). Cette page d'accueil présente les gummies : une grande page où **les pots défilent en rangée, avec des rendus 3D**, comme la page d'accueil du site Cute Beauty.

## La règle n° 1 — le même code que Cute Beauty, pas une réinterprétation

L'animation à reprendre est celle du site **Cute Beauty**, dépôt GitHub public `Wilco971/cutebeauty-vitrine`, fichier `index.html` :

- la section **« collection 3D »** (`#collection3d`, classes `.coll`, `.coll-row`, `.coll-it`) : les produits en rendus 3D alignés en rangée, défilement horizontal (scroll-snap), **entrée en cascade** (les produits montent un par un, `translateY(60px)` → 0, transitions .8 s / .9 s), décalage alterné des produits impairs (`translateY(14px)`), **survol qui soulève le produit** (`translateY(-22px) scale(1.06)`), ombres portées `drop-shadow` ;
- le **flottement doux** des produits (keyframes `bob` et `fl` de la scène produit du même fichier) pour les pots du héros ;
- le **bandeau défilant** (`.ticker`, keyframes `tick`, 36 s linéaire infini).

**Copie ce code tel quel** : mêmes CSS, mêmes keyframes, mêmes durées, mêmes mécaniques JavaScript. Ne réécris pas l'animation dans un autre style, ne la « modernise » pas, ne la simplifie pas. **Seuls le produit, les couleurs et les textes changent.**

## Ce qui remplace quoi

- Les 10 tubes / duos de gloss Cute Beauty → **les pots GUMBOUM** : Beauté (corail), Sommeil (violet), Énergie (orange), plus le **sachet édition limitée Arc-en-ciel**. Pour garder l'effet de rangée qui défile, la rangée peut répéter les pots en alternant les formules (ex. Beauté, Sommeil, Énergie, sachet, puis on recommence).
- Chaque produit de la rangée porte son nom et sa formule en dessous, comme les duos Cute Beauty portent leur nom de teinte.
- Toucher / cliquer un pot mène à la page produit existante de ce dépôt (ne pas recréer de panier sur la page d'accueil).
- Couleurs : la palette GUMBOUM déjà utilisée dans ce dépôt (turquoise de marque ; corail Beauté, violet Sommeil, orange Énergie). Pas les couleurs Cute Beauty.

## Structure de la page d'accueil

1. **Héros** : le nom GUMBOUM en très grand, les 3 pots flottants (code de flottement Cute Beauty), un bouton vers la page produit.
2. **La grande rangée 3D qui défile** : c'est le morceau central de la page — la copie de la section « collection 3D » décrite plus haut, avec les pots et le sachet.
3. **Bandeau défilant** (même code `.ticker`) : « 60 GUMMIES PAR POT ✦ 3 FORMULES ✦ PECTINE VEGAN ✦ LIVRAISON OFFERTE ».
4. **Les 3 formules en trois blocs** (une phrase chacune, reprise des textes de la page produit) avec lien vers la page produit.
5. **Pied de page** : reprendre celui de la boutique existante de ce dépôt, à l'identique.

## Visuels

- Utilise les visuels des pots déjà présents dans ce dépôt (`assets/`) : packshots avec le **design d'étiquette officiel** (voir `prompts/ajout-design-etiquette.md` : dégradé de la formule, bandeau turquoise, éclat BOUM, pastille de formule, frise de gummies, « 60 GUMMIES » / « COMPLÉMENT ALIMENTAIRE », bouchon assorti avec GUMBOUM en blanc).
- S'il manque un rendu pour la rangée (ex. le sachet en version « rangée »), produis-le avec le même pipeline que les autres visuels du dépôt. **Jamais d'étiquette inventée, jamais de texte légal inventé.**

## Textes et prix

- Reprendre les textes et prix de la boutique actuelle de ce dépôt (abonnement 21,16 €, achat unique 24,90 €, sachet Arc-en-ciel 19,90 €) et garder la mention « prix et textes de démonstration, à valider avant la mise en ligne ».
- Aucune allégation santé nouvelle : rester sur les textes déjà présents dans la boutique.

## Livrables

- Le fichier de la page d'accueil à la racine du dépôt, les visuels nouveaux éventuels dans `assets/`.
- Mettre à jour le fichier **REPRISE** du dépôt : structure de la page d'accueil, code repris de Cute Beauty (quelles sections, quelles classes), état, et ce qui reste à faire.
- Ne pas toucher à la page produit existante.
