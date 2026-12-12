---
version: alpha
name: GUMBOUM
description: Boutique pop de gummies compléments alimentaires — turquoise de marque, trois teintes de formules, look « jouet » à contours encre et ombres décalées, signature BOUM.
colors:
  brand-teal: "#5eebdb"
  brand-teal-light: "#b4f7ef"
  ink: "#0d4a44"
  ink-deep: "#062c28"
  ink-muted: "#285f5a"
  white: "#ffffff"
  purple: "#8a3ae0"
  lilac: "#9b5cf0"
  orange: "#e0560a"
  orange-card: "#c2480a"
  orange-card-shadow: "#8f3300"
  red: "#e3232c"
  yellow: "#ffd21f"
  boum-light: "#1aa8a6"
  boum-dark: "#052f35"
  formula:
    beaute: "#ff4f7a"
    beaute-deep: "#c8284f"
    sommeil: "#6a24e0"
    sommeil-deep: "#1b0750"
    energie: "#ff8a00"
    energie-deep: "#c85000"
  glass:
    fill: "rgba(255, 255, 255, 0.72)"
    edge: "rgba(255, 255, 255, 0.85)"
    shadow: "rgba(13, 74, 68, 0.16)"
typography:
  display-hero:
    fontFamily: Fredoka
    fontSize: 290px
    fontWeight: 700
    lineHeight: 0.86
    letterSpacing: -0.01em
  display-boum:
    fontFamily: Fredoka
    fontSize: 104px
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: 0.01em
  headline-xl:
    fontFamily: Anton
    fontSize: 64px
    fontWeight: 400
    lineHeight: 1.02
  headline-lg:
    fontFamily: Anton
    fontSize: 58px
    fontWeight: 400
    lineHeight: 1.02
  headline-md:
    fontFamily: Anton
    fontSize: 40px
    fontWeight: 400
    lineHeight: 1.02
  headline-sm:
    fontFamily: Anton
    fontSize: 21px
    fontWeight: 400
    lineHeight: 1.05
  label-rounded:
    fontFamily: Fredoka
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1
  body-lg:
    fontFamily: Outfit
    fontSize: 17px
    fontWeight: 400
    lineHeight: 1.5
  body-md:
    fontFamily: Outfit
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  body-sm:
    fontFamily: Outfit
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
  label-caps:
    fontFamily: Outfit
    fontSize: 12px
    fontWeight: 800
    lineHeight: 1
    letterSpacing: 0.08em
rounded:
  sm: 8px
  icon: 12px
  md: 14px
  lg: 18px
  xl: 24px
  card: 26px
  full: 999px
spacing:
  unit: 4px
  gutter: 18px
  gap-sm: 8px
  gap-md: 12px
  gap-lg: 18px
  section-sm: 56px
  section-lg: 100px
  container-max: 1180px
  tap-target: 44px
motion:
  press:
    duration: 150ms
    timingFunction: ease
  pop:
    duration: 380ms
    timingFunction: cubic-bezier(.3, 1.6, .5, 1)
  formula-change:
    duration: 450ms
    timingFunction: ease
  gallery-fade:
    duration: 200ms
    timingFunction: ease
  reveal:
    duration: 900ms
    timingFunction: ease
  word-in:
    duration: 700ms
    timingFunction: cubic-bezier(.2, .8, .2, 1)
  float:
    duration: 5000ms
    timingFunction: ease-in-out
components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
    typography: "{typography.headline-sm}"
    rounded: "{rounded.full}"
    height: 56px
    padding: 0 30px
    shadow: 0 5px 0 {colors.ink-deep}
  button-light:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    height: 56px
  icon-button:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.icon}"
    size: 46px
    border: 2.5px solid {colors.ink}
    shadow: 0 3px 0 {colors.ink}
  formula-chip:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    typography: "{typography.label-rounded}"
    rounded: "{rounded.full}"
    height: 44px
  formula-chip-selected:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
  pack-card:
    backgroundColor: "{colors.brand-teal-light}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    border: 2.5px solid {colors.ink}
    shadow: 0 4px 0 {colors.ink}
  pack-card-selected:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
  sticker-formula:
    backgroundColor: "{colors.formula.beaute-deep}"
    textColor: "{colors.white}"
    typography: "{typography.headline-sm}"
  badge-glass:
    backgroundColor: "{colors.glass.fill}"
    textColor: "{colors.ink}"
    typography: "{typography.label-caps}"
    rounded: "{rounded.full}"
    border: 1px solid {colors.glass.edge}
    backdropFilter: blur(14px) saturate(1.4)
  formula-card:
    backgroundColor: "linear-gradient(170deg, {colors.formula.beaute} 0%, {colors.formula.beaute-deep} 48%)"
    textColor: "{colors.white}"
    rounded: "{rounded.card}"
    border: 3px solid {colors.ink}
    shadow: 0 6px 0 {colors.ink}
  why-card:
    backgroundColor: "{colors.orange-card}"
    textColor: "{colors.white}"
    rounded: "{rounded.lg}"
    shadow: 0 6px 0 {colors.orange-card-shadow}
  pourquoi-card:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    border: 3px solid {colors.ink}
    shadow: 0 6px 0 {colors.ink}
  pourquoi-header:
    backgroundColor: "{colors.formula.beaute-deep}"
    textColor: "{colors.white}"
  ticker:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.white}"
    typography: "{typography.label-rounded}"
  boum-stage:
    backgroundColor: "radial-gradient({colors.boum-light}, {colors.boum-dark})"
    textColor: "{colors.white}"
    rounded: "{rounded.xl}"
    border: 3px solid rgba(255, 255, 255, 0.85)
---

# GUMBOUM — fiche de marque

Fiche extraite le 12/12/2026 des pages `index.html` et `produit.html`, au format DESIGN.md de Google
(`google-labs-code/design.md`). C'est la référence : toute modification du site doit s'y conformer.
Les valeurs sont celles du code ; celles qui ont été corrigées pour le contraste (contrôle A3) sont signalées.

## Overview

GUMBOUM vend des gummies compléments alimentaires en pot de 60, en trois formules : Beauté, Sommeil, Énergie.
Le site doit donner envie comme une boutique de bonbons haut de gamme : **pop, joyeux, tactile**, jamais médical.

- **Look « jouet »** : contours encre épais (2,5 à 3 px), ombres pleines décalées vers le bas (`0 4px 0` encre),
  boutons qui s'enfoncent au toucher. C'est la signature de tous les éléments cliquables.
- **Couleur par formule** : chaque formule a sa teinte vive et sa teinte profonde ; la page produit se recolore
  avec la formule choisie.
- **Le BOUM** : le pot qui saute et les gummies qui explosent. C'est le moment signature de la marque
  (vidéo, « BOUM ! » jaune contouré d'encre).
- **Rendus 3D Blender** pour tous les produits ; aucun visuel générique ni photo de banque d'images.
- Public : 20–40 ans, mobile d'abord, France puis Europe et États-Unis.

## Colors

- **Turquoise de marque** (`brand-teal` #5eebdb) : fond de toutes les pages. `brand-teal-light` (#b4f7ef) pour les
  surfaces claires (cartes de quantité, dégradés du héros).
- **Encre** (`ink` #0d4a44) : texte, contours, boutons principaux, bandeaux. `ink-deep` (#062c28) pour l'ombre
  des boutons pleins. `ink-muted` (#285f5a) pour les textes secondaires — **assombri** depuis #2f6c66 pour
  atteindre 5:1 sur le turquoise.
- **Teintes de formules** : Beauté corail #ff4f7a / profond #c8284f ; Sommeil violet #6a24e0 / nuit #1b0750 ;
  Énergie orange #ff8a00 / brûlé #c85000. La teinte vive sert aux aplats décoratifs (pastilles, débuts de
  dégradé) ; **tout texte blanc se pose sur la teinte profonde** (contraste 4,5:1 minimum : 5,4 / 17,6 / 4,6).
  Le texte blanc sur la teinte vive est interdit (3,2:1 en Beauté, 2,4:1 en Énergie).
- **Accents** : violet `purple` #8a3ae0 (section « Pourquoi on craque », pastilles de paiement — le lilas #9b5cf0
  ne porte plus de texte blanc), orange des cartes `orange-card` #c2480a (**assombri** depuis #e0560a pour 5:1),
  jaune `yellow` #ffd21f (BOUM, étoiles, sticker), rouge `red` #e3232c (compteur du panier).
- **BOUM** : dégradé radial `boum-light` #1aa8a6 → `boum-dark` #052f35.
- **Verre dépoli** : blanc à 72 % + flou 14 px, bord blanc à 85 %. Réservé aux badges et à la future barre
  d'achat fixe.

## Typography

Trois familles chargées depuis Google Fonts, pas une de plus :

- **Anton** (titres h1–h3, prix, labels forts) : toujours en MAJUSCULES, graisse 400, interligne 1,02.
  Tailles fluides : h1 produit `clamp(46px, 11vw, 64px)`, h2 `clamp(34px, 5vw, 58px)`.
- **Fredoka 700** (logo en arc, « GUMBOUM » géant du héros `clamp(60px, 16.5vw, 290px)`, « Ça fait BOUM »,
  puces de formules, bandeau défilant) : la voix ronde et gourmande.
- **Outfit** 400 à 800 (texte courant 16–17 px, labels en capitales 12–13 px à 800 et lettrage 0,08 em).

Pas de police monospace : chiffres en Outfit ou Anton.

## Layout

- Conteneur `.w` : 1180 px maximum, marges latérales 18 px.
- Mobile d'abord. Ruptures : 700 px (rangée 3D), 820 px (héros, cartes en 3 colonnes), 900 px (page produit en
  deux colonnes, galerie collante).
- Sections : 56 à 100 px de marge verticale (`clamp`). Écarts de 8 / 12 / 18 px.
- **Zones tactiles d'au moins 44 × 44 px** pour tout ce qui se touche (puces, points de galerie, boutons du panier,
  menu de fréquence).
- Aucun défilement horizontal de la page à 360, 768 et 1366 px.

## Elevation & Depth

- **Ombres pleines décalées** (sans flou) : 3 px pour les boutons-icônes, 4 px pour les cartes de quantité,
  5 px pour les boutons principaux, 6 px pour les grandes cartes. Au toucher, l'élément descend de la hauteur
  de son ombre et l'ombre disparaît.
- **Ombres douces** uniquement sous les rendus 3D (`drop-shadow`) et autour de la vidéo BOUM.
- **Verre dépoli** (inspiré d'Atmospheric Glass) : niveau unique, flou 14 px + saturation 1,4, bord 1 px blanc.
  Sans `backdrop-filter`, le badge redevient blanc plein.

## Shapes

- Rayons : 8 px (petits boutons), 12 px (boutons-icônes), 14 px (cartes de quantité et d'achat), 18 px (cartes),
  24 px (galerie, vidéos, cartes « Pourquoi »), 26 px (cartes formules), pilule 999 px (boutons, puces, badges).
- Festons (bords en vagues) en haut et en bas des sections colorées pleine largeur.

## Motion & Micro-interaction

- **Appui** : 150 ms, l'élément s'enfonce (boutons, puces, cartes, bouton panier).
- **Survol** (souris uniquement, `@media (hover: hover)`) : l'élément se soulève de 2 px, l'ombre grandit.
- **Sélection** d'une carte de quantité : petit rebond de 380 ms (`cubic-bezier(.3, 1.6, .5, 1)`).
- **Ajout au panier** : le gummy vole vers le panier, le bouton panier se balance, le compteur rebondit.
- **Changement de formule** : la teinte (`--f`, `--fd`, propriétés CSS enregistrées) passe en fondu de 450 ms ;
  la galerie du pot fait un fondu court de 200 ms ; le titre réapparaît mot par mot.
- **Apparition au défilement** : fondu + montée de 28 px en 900 ms, une fois par section. Rien de plus spectaculaire.
- **Flottement** des pots et gummies : 4 à 9 s, aller-retour doux.
- `prefers-reduced-motion` : toutes les animations et transitions sont coupées, la vidéo ne démarre pas seule.

## Voice & Content Strategy

- Français, phrases courtes, ton complice et gourmand. Le site vouvoie (« Choisissez », « Goûtez ») ; les textes
  « Pourquoi GUMBOUM » fournis par Wilco tutoient (« ta routine ») : à harmoniser avant la mise en ligne.
- **Allégations santé** : uniquement les allégations européennes autorisées, mot pour mot, et seulement si la
  composition définitive les couvre. Jamais de promesse thérapeutique, de perte de poids, de chiffre inventé,
  d'avis ou de témoignage créé, de photo avant / après.
- La mention « Prix et textes de démonstration, à valider avant la mise en ligne » reste affichée tant que
  les prix, la composition et les allégations ne sont pas validés.

## Components

- **Bouton principal** (`.cta`) : pilule encre, texte blanc Anton ou Outfit 800, ombre `ink-deep` 5 px.
  Variante claire blanche.
- **Bouton-icône** (`.ib`) : carré 46 px, rayon 12 px, menu et panier.
- **Puce de formule** (`.fm`) : pilule blanche avec pastille de couleur ; sélectionnée = fond encre.
- **Carte de quantité / bundle** (`.pk`) : 1, 2 ou 3 pots, prix par pot ; sélectionnée = fond encre + rebond.
- **Carte d'achat** (`.opt`) : abonnement (bandeau « Le plus choisi ») ou achat unique, bouton radio maison.
- **Sticker** (`.stk`) : « 60 gummies » sur la teinte profonde de la formule, « GUMBOUM » sur jaune, inclinés.
- **Badge verre** (`.glass`) : « En lévitation » sur la galerie, « Édition limitée », « Découvrir → » des cartes
  formules, badge « Formule » de la section « Pourquoi ». La future barre d'achat fixe prendra la même classe.
- **Héros d'accueil**, **collection 3D**, **bandeau défilant** : code repris du site Cute Beauty, à ne pas refondre.
- **Carte formule** (`.fc`) : dégradé de la teinte vive vers la teinte profonde (profonde dès 48 % pour le texte).
- **Scène BOUM** (`.bstage`) : vidéo en boucle, « BOUM ! » à chaque tour, bouton « Voir le BOUM » si la lecture
  automatique est bloquée.
- **Zone d'achat de la page produit** (temporaire, 12/12/2026) : copie du modèle THRIVE demandée par Wilco —
  cartes blanches à bord fin, fonds teintés, accent `--ac` par formule, titres en Lora. Voir REPRISE, section 8.
- **Pied de page** (`.ft2`) : structure Cute Beauty — grand titre Fredoka + bouton blanc, colonnes à titres jaunes,
  nom GUMBOUM géant animé avec trois gummies, dégradé encre #062c28 → #0f5a53.
- **Section « Pourquoi GUMBOUM »** (`.pq`) : carte blanche à en-tête de la teinte profonde, trois étapes
  numérotées (le problème → la réponse GUMBOUM → les bienfaits), cartes réduites pour les deux autres formules,
  bloc « Pourquoi des gummies plutôt que des gélules ? ».

## Do's and Don'ts

- **Do** garder les contours encre et les ombres pleines sur tout élément cliquable.
- **Do** poser le texte blanc sur la teinte profonde de la formule, jamais sur la teinte vive.
- **Do** vérifier 360 px, 768 px et bureau, et des zones tactiles de 44 px.
- **Do** utiliser les rendus Blender du dossier `assets/`.
- **Don't** ajouter de librairie JavaScript ou CSS : tout est en CSS et JS natifs.
- **Don't** mettre du verre dépoli ailleurs que sur les badges et la barre d'achat fixe.
- **Don't** refondre le héros, la collection 3D ni le bandeau repris de Cute Beauty.
- **Don't** écrire une allégation santé qui ne figure pas dans la liste validée.
