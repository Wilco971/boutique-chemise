# Ajout à la vitrine Maison Tonkin — Collection perruques prêtes à porter

## Demande de Wilco (14 décembre 2026)

Ajouter au site une **nouvelle collection de perruques prêtes à porter**, fournie par un
**second fournisseur** (à ne JAMAIS nommer sur le site — même règle que pour l'atelier :
aucun nom, aucune coordonnée, aucun badge fournisseur, ni dans les textes, ni dans les
images, ni dans les métadonnées).

## Les images sources (dans ce dépôt)

Dossier `maison-tonkin/produits-fournisseur-2/` — les JPG sont stockés encodés en
base64 (fichiers `.jpg.b64`) : **décode-les d'abord** pour récupérer les images
(`base64 -d fichier.jpg.b64 > fichier.jpg`), puis supprime les `.b64` du dépôt.

- `bob-lisse-13x4-upgrade.jpg` — bob lisse lace front 13x4 « upgrade » (small knots,
  transparent lace, fuller lace, densité 180 %) — longueurs 10" à 16".
- `bob-water-wave-glueless-13x4.jpg` — bob Water Wave **glueless** 13x4, densité 180 %,
  4 couleurs : noir, brun #4, bordeaux 99J, méché P4/27 — longueurs 10" à 16".
- `perruque-26-13x4.jpg` — perruque longue 26" lace front 13x4, transparent lace, ~230 g,
  densité 180 %, 4 textures : lisse (ST), body wave (BW), water wave (WW), jerry curly (JC).

## Travail d'image exigé : découpe PROPRE

- **Détourer proprement chaque perruque** à partir de ces fiches promo : visuels produits
  nets, sur fond propre aux couleurs du site (crème / brun profond), au niveau visuel
  premium du reste de la vitrine.
- **Retirer TOUS les éléments des fiches promo** : prix en dollars, étoiles et badges
  promotionnels, bandeaux noirs, textes anglais (« Upgrade », « Promotion », « Original »…),
  balances, mains et éléments parasites. **Aucun prix fournisseur ne doit apparaître.**
- Ne garder que les photos produits exploitables (mannequins, vues de la lace, textures).

## Intégration au site

- Créer une **section distincte** « Perruques prêtes à porter » (ou équivalent), séparée
  de la ligne atelier sur mesure du configurateur : ces perruques sont des modèles prêts
  à porter, pas des pièces fabriquées à la commande.
- Fiches produits : bob lisse 13x4 (10"–16"), bob Water Wave glueless 13x4 (10"–16",
  4 couleurs), longue 26" 13x4 (4 textures). Caractéristiques affichables : cheveux
  humains, lace front 13x4, lace transparente, densité 180 %, pose glueless pour le bob WW.
- **Honnêteté des textes (non négociable)** : ne PAS attribuer ces perruques à l'atelier
  vietnamien partenaire et ne PAS revendiquer d'origine vietnamienne pour cette
  collection. Rester sur les caractéristiques produit, sans origine géographique
  inventée. Aucun faux avis, aucune fausse certification.
- **Prix affichés provisoires** (grille de pré-lancement, comme le reste du site, à
  confirmer) : bob lisse dès 79 €, bob Water Wave glueless dès 99 €, longue 26" dès 189 €.
- Garder le configurateur existant et ses données inchangés ; français partout ;
  paiement 3×/4× sans frais mis en avant comme sur le reste du site.
- Livraison : mettre à jour `maison-tonkin/index.html` dans ce dépôt, message de commit
  clair, et résumé des ajouts pour Wilco.
