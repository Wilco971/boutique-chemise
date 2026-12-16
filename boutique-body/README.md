# CurveSonnet · vitrine XS–5XL

[**Télécharger la vitrine**](controle/CurveSonnet.zip) · [Comparer les deux coupes en vidéo](controle/CurveSonnet-360.mp4) · [Voir le studio sur mobile](controle/studio-mobile.jpg) · [Voir la fiche produit](controle/dos-nu.jpg) · [Voir le panier](controle/panier.jpg)

![Affiche de lancement de CurveSonnet sur ordinateur](controle/desktop.jpg)

| Collection sur mobile | Robe de soirée | Denim |
|---|---|---|
| ![Collection](controle/accueil.jpg) | ![Dos nu](controle/soiree.jpg) | ![Dos haut](controle/jour.jpg) |

| Dos nu · Espresso | Dos haut et short · Cappuccino |
|---|---|
| [![Vue de dos](controle/studio.jpg)](controle/studio.jpg) | [![Vue de face](controle/studio-dos-haut.jpg)](controle/studio-dos-haut.jpg) |

**Contrôle du dépôt** — La branche de travail est [site-body-astra](https://github.com/Wilco971/boutique-chemise/tree/site-body-astra/boutique-body). Les onze pages construites se trouvent dans [public](public), dont [l’accueil](public/index.html). Les fichiers sources se trouvent dans [src](src). Voir le [journal des commits](rapport-livraison.md#journal-des-livraisons) et les [empreintes SHA-256](controle/SHA256SUMS).

**Pour la parcourir sans installation**, ouvrir la [fiche de l’archive ZIP](controle/CurveSonnet.zip), cliquer sur le bouton de téléchargement de GitHub, extraire tout le dossier puis ouvrir `index.html` dans un navigateur. Les captures ci-dessus montrent le site, avec des illustrations IA de travail. Le stockage du panier entre pages peut varier selon le navigateur en ouverture locale. Utiliser le serveur ci-dessous pour vérifier la persistance.

**À essayer** — Sur l’accueil, toucher « Find my size », saisir 39 et 49 en pouces et choisir « See both styles in 2XL ». Comparer les coupes avec « Styled », puis déplacer le curseur de la vue [« Compare »](controle/comparer.jpg). Toucher une teinte, puis « Quick shop ». Choisir deux pièces et vérifier la livraison US offerte à 69,99 $. [Voir les mensurations en cm](controle/mensurations.jpg).

**Pour découvrir le studio**, toucher « Explore in 3D » sur l’accueil ou sur l’une des deux fiches. Le lien « 3D » de chaque carte ouvre aussi la bonne coupe. Sélectionner « Espresso », puis « Play 360° » pour lancer un tour complet. Passer de « Backless » à « High back » pendant la rotation ou après avoir fait glisser le body. La teinte et l’orientation sont conservées en 3D. Choisir un détail pour arrêter le mouvement ou utiliser les touches fléchées du clavier.

Chaque fiche s’ouvre sur sa propre coupe. Si la cliente examine une autre coupe dans le studio, le bouton la dirige vers la fiche correspondante. Quatre vues par teinte et par coupe restent accessibles sans WebGL. Ces illustrations ne prédisent ni l’ajustement ni la compression sur une personne. La forme exacte du dos haut reste à vérifier sur l’échantillon.

## Dossier de travail

Branche **`site-body-astra`** du dépôt `Wilco971/boutique-chemise`. Aucun déploiement public ni paiement actif. La vitrine est en anglais américain, les montants en dollars US.

[Rapport de livraison](rapport-livraison.md) · [Vérifications des noms](nom-boutique-verifications.md) · [Charte](branding/charte-marque.md) · [Offres et e-mails](commercial/offres-et-emails.md) · [Marketing](marketing/plan-marketing.md)

## Lancer le serveur local

Les onze pages sont déjà construites dans `public/`. Depuis un nouveau dossier de travail, utiliser ces commandes.

```sh
git clone --branch site-body-astra --single-branch https://github.com/Wilco971/boutique-chemise.git
cd boutique-chemise/boutique-body
python3 -m http.server 3000 --bind 127.0.0.1 --directory public
```

Ouvrir [l’accueil local](http://127.0.0.1:3000/), [le dos nu](http://127.0.0.1:3000/backless.html), [le dos haut en lot](http://127.0.0.1:3000/highback.html?pack=2) ou [le guide](http://127.0.0.1:3000/size-guide.html). Arrêter avec Ctrl+C. Dans un dépôt déjà cloné, sauvegarder les modifications locales et passer sur `site-body-astra` avant d’entrer dans `boutique-body/`.

**Servir uniquement le répertoire `public/`.** Les études, le brief et les documents de gestion restent hors de la racine web. La balise `noindex` ne protège pas un répertoire exposé. La boutique doit rester en aperçu privé tant que le fondateur n’a pas autorisé sa diffusion.

## Où modifier quoi

| Élément | Emplacement |
|---|---|
| Nom de la vitrine | [src/catalog.mjs](src/catalog.mjs), variable `brand` unique. La reconstruction actualise les textes, titres et noms accessibles. En cas de changement, adapter aussi le [lettrage dessiné](src/lettering.mjs), le monogramme CS dans `src/brand.mjs`, les supports commerciaux et le nom de l’archive. |
| Prix | `prices` dans le même fichier, en cents. `single` pour la pièce, `compare` pour le prix de référence, `pair` pour le lot, `freeShipping` pour le seuil. Maintenir le seuil égal au lot si cette offre reste inchangée. Mettre aussi à jour les documents commerciaux hors site. |
| Mensurations | `sizes` dans le même fichier. Chaque paire indique les deux bornes en pouces. Le générateur calcule les cm à une décimale. Le sélecteur lit les cellules du tableau. Les bornes communes vont à la taille supérieure dans le conseil automatique. Neuf tailles sont proposées du XS au 5XL, L comprise. `dress` reste vide tant qu’une correspondance US n’a pas été vérifiée. |
| Produits et teintes | `products` et `shades` dans le même fichier. Conserver les identifiants `backless` et `highback` pour garder les liens et le panier. |
| Paramètres commerciaux | `shop.email`, `company`, `origin` (URL absolue avec barre finale quand le domaine sera validé), `popularPair` et `provisional`. Aucune activation automatique de vente ou de publication. |
| Textes | [Accueil](src/home.mjs), [fiches et FAQ](src/product.mjs), [guide et sélecteur](src/fit.mjs), [pages de service](src/pages.mjs), [navigation, pied de page et métadonnées](src/layout.mjs). |
| Logos et pictogrammes | [Générateur de marque](src/brand.mjs) et [icônes](src/icons.mjs). SVG clair, sombre et avatar dans `branding/`. Favicon dans `public/assets/`. |
| Styles et interactions | [public/store.css](public/store.css) et [public/store.js](public/store.js), éditables directement. Aucun composant tiers dans le navigateur. |
| Images et polices | `public/assets/`, fichiers WebP et WOFF2 locaux avec licences. Les études de `modeles/` sont hors de la racine du site. Le dépôt GitHub est public. |
| Studio et mouvement | [Contenu](src/studio.mjs), [déclenchement et interactions](public/studio.js), [maillage, matières et caméras](public/form.js). Chaque maillage génère ses propres vues statiques. Les angles et les teintes sont partagés avec le moteur de rendu. |
| Variantes et e-mails | [54 références](commercial/variantes.csv) générées sans quantités et [quatre gabarits](commercial/emails) issus du [document commercial](commercial/offres-et-emails.md). Le [générateur](src/mail.mjs) attend les quatre rubriques actuelles dans le même ordre. |
| Vérifications | [Parcours](tests/store.cjs), [vues et interaction 3D](tests/immersive.cjs), [extraits des recherches](verification-noms.json), [rapport](rapport-livraison.md). |

## Reconstruire sans dépendances

Depuis `boutique-body/`, avec Node.js 20 ou plus récent, lancer les commandes ci-dessous. Le générateur ne requiert aucun paquet npm, jeton ni accès réseau. Une modification manuelle des HTML générés sera écrasée.

```sh
node build.mjs
git diff --check
git status --short
```

Le lettrage et le monogramme sont tracés en SVG. Après modification graphique, reconvertir le logo destiné aux e-mails avec `inkscape branding/logo-light.svg --export-width=720 --export-filename=branding/logo-email.png`. Le joindre aux messages avec l’identifiant `curvesonnet-logo`. Aucun envoi automatique.

Contrôler le rendu. Versionner ensemble les sources et les fichiers générés sur la branche dédiée. Les nouveaux médias doivent être enregistrés dans le dépôt. Ne placer aucune donnée privée, liste de clientes ou autorisation signée dans `public/`.

## Ajouter les vrais contenus

- Pour chaque produit, renseigner `models.Black`, `models.Espresso` et `models.Cappuccino` après validation. Chaque entrée contient `file` (nom sous `public/assets/`), `alt` (anglais US), `size`, `height` (stature formatée) et `measurements` (trois valeurs formatées dans l’ordre poitrine / taille / hanches, sans unité). Utiliser un portrait 4:5 et conserver uniquement les informations autorisées. Les photos supplémentaires de la section fit vont dans `fitPhotos` avec la même structure.
- `comparison` reçoit le nom d’un montage 4:5 authentique. `closure` reçoit `file` et `alt`. `compression` doit correspondre à un niveau testé parmi `Light`, `Medium`, `Firm`, `Max`. Adapter en même temps les formulations FAQ, pictos et détails aux échantillons.
- Remplacer également les illustrations de campagne, robe, cartes et gros plans dans `src/home.mjs`, `src/pages.mjs` et `src/product.mjs`. Mettre à jour les mentions IA, dimensions et textes alternatifs après contrôle des fichiers réels et de leurs droits. Pour un visuel de partage définitif, modifier `img` dans `src/layout.mjs`.
- Chaque vidéo du tableau `videos` utilise `src`, `poster`, `captions` (WebVTT). Une entrée de `reviews` contient `size`, `stars` (entier 1–5), `text`, éventuellement `photo`, `video` et `fit` (chaîne `true`, `small` ou `large`). Publier uniquement des retours vérifiés, avec les droits nécessaires. Le pourcentage de taille conforme est calculé sur les réponses de fit renseignées dans le filtre actif.
- Les données du catalogue sont des sources éditoriales de confiance. Ne pas injecter directement un flux de contributions externes. Le panier et les favoris utilisent le stockage du navigateur. Les mensurations saisies n’y sont pas enregistrées.

## Contrôles de reprise

Laisser tourner le serveur de prévisualisation. Dans un autre terminal depuis `boutique-body/`, avec Playwright déjà installé, exécuter `node tests/store.cjs`. Les variables facultatives sont `STORE_URL` (terminée par /) et `CHROMIUM` (chemin de l’exécutable). Exemple d’installation isolée des outils de test dans un dossier temporaire sous macOS ou Linux avec Chromium déjà présent.

```sh
TOOLS=$(mktemp -d)
npm install --prefix "$TOOLS" playwright lighthouse@13.8.0
NODE_PATH="$TOOLS/node_modules" CHROMIUM=/usr/bin/chromium node tests/store.cjs
NODE_PATH="$TOOLS/node_modules" CHROMIUM=/usr/bin/chromium node tests/immersive.cjs
"$TOOLS/node_modules/.bin/lighthouse" http://127.0.0.1:3000/backless.html --chrome-flags="--headless" --output=html --output-path="$TOOLS/audit.html"
```

Après modification de la géométrie, des teintes ou des angles de caméra, lancer `NODE_PATH="$TOOLS/node_modules" CHROMIUM=/usr/bin/chromium node tests/render.cjs` avec WebGL disponible. Vérifier les 24 WebP obtenus. Sur une copie fraîche du dépôt, `sha256sum -c controle/SHA256SUMS` vérifie tous les fichiers livrés dans `public/`. Après une évolution validée, actualiser la liste avec `find public -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > controle/SHA256SUMS`.

Le [film comparatif](controle/CurveSonnet-360.mp4) utilise les deux maillages du site et la typographie de la marque. Il se régénère avec FFmpeg et la commande `NODE_PATH="$TOOLS/node_modules" CHROMIUM=/usr/bin/chromium node tests/film.cjs`. Cette vidéo reste dans le dossier de contrôle afin de préserver la légèreté du site.

Pour mettre à jour les [captures](tests/captures.cjs) et l’[archive](tests/archive.py), exécuter les deux commandes suivantes après reconstruction et contrôle du site. L’archive ne contient que les fichiers du répertoire `public/`.

```sh
NODE_PATH="$TOOLS/node_modules" CHROMIUM=/usr/bin/chromium node tests/captures.cjs
python3 tests/archive.py
```

Adapter le chemin de Chromium à l’installation locale. Répéter l’audit pour `index.html` et `highback.html`. Les tests sont calibrés sur l’offre et le lancement sans avis. Les maintenir à jour en cas de changement de catalogue.

Avant l’ouverture, relire la [liste des validations](rapport-livraison.md). L’indexation est désactivée, les offres sont marquées indisponibles et les pages indiquent le statut de prévisualisation. Changer ces mentions uniquement avec une offre réelle et l’autorisation du fondateur.
