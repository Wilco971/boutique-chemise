# CurveSonnet sur Shopify

[Rapport et captures](../rapport-creation-shopify.md) · [Thème ZIP](CurveSonnet-1.0.0.zip) · [Catalogue CSV](catalogue/launch-shopify.csv) · [Réglages à appliquer](preparation.json)

Le dossier `theme/` contient le thème généré. Ses sources sont les onze pages de `../public/`, le générateur [build.mjs](build.mjs) et les adaptations dans [src/](src/). Le script lit les maillages et les shaders d’origine, les passe à Three.js et garde la version WebGL 1 et les 24 vues statiques en secours. L’ouverture du studio déclenche le chargement du moteur. La vidéo de démonstration reste hors de l’archive.

## Vérification reproductible

Depuis `boutique-body/shopify`, utiliser Node 24, npm, Chromium, Python 3 et ImageMagick avec la commande `convert`. La comparaison s’appuie sur LiquidJS et sur des données locales de test. L’adresse du serveur est limitée à la machine de test.

```sh
npm ci
npm run build
npm run check
export CHROMIUM=/usr/bin/chromium
node tests/verify.cjs
node tests/mail.cjs
npm test
```

Le test visuel mesure les écarts sur les captures brutes avant leur compression en WebP. Les pages sont rendues en anglais, avec les animations de mouvement réduites, les polices chargées et la scène 3D initialisée. Le dossier [controle](controle) contient les doubles captures et le [décompte des pixels](controle/comparison.json). La colonne gauche montre la page HTML, la droite le thème Liquid rendu localement. Un test de la prévisualisation hébergée reste nécessaire.

Pour reconstruire l’archive dans un dossier de travail propre, exécuter les commandes suivantes. Le nom de l’archive vient de la version de `settings_schema.json`. Le vérificateur compare chacun des fichiers à sa source et contrôle le mode de prévisualisation.

```sh
node_modules/.bin/shopify theme package --path theme --no-input
mv theme/CurveSonnet-1.0.0.zip .
python3 tests/package.py
sha256sum -c controle/theme.sha256
```

## Installation à effectuer après connexion

1. Vérifier la boutique cible dans l’administration. Activer et contrôler la protection par mot de passe avant d’y ajouter du contenu. L’option `prelaunch` du thème ne gère pas le mot de passe Shopify.
2. Choisir USD et l’anglais avant import. Importer le ZIP via la bibliothèque de thèmes de **Online Store → Themes**. Laisser le thème dans la bibliothèque, sans le publier. Ouvrir **Preview**.
3. Importer les [deux produits en brouillon](catalogue/README.md) et contrôler les 54 variantes, l’absence de stock et le refus des ventes en rupture. Les modèles de pages alternatifs `index.backless` et `index.highback` donnent un aperçu de travail quand les produits sont encore masqués. Les vrais produits nécessitent le canal Online Store et les bons identifiants d’URL pour la recette finale.
4. Créer les pages de [preparation.json](preparation.json) avec leurs identifiants exacts. La section `cs-page` fournit le guide, l’histoire, le programme créatrices et le contact. Les cinq pages juridiques utilisent le contenu HTML saisi dans l’administration dès qu’il existe. Conserver l’ancre `id="returns"` sur la garantie. Synchroniser les textes applicables dans **Settings → Policies**. La maquette du site statique ne remplace pas les politiques approuvées.
5. Pour les notifications, utiliser le [logo de courriel](../branding/logo-email.png), le brun `#311F19`, l’ivoire `#FFFDF9` et le sable `#F5EEE7`. Les fichiers [commande](notifications/order-confirmation.liquid) et [expédition](notifications/shipping-confirmation.liquid) sont distincts du thème. Comparer les modèles Shopify existants et préserver les cas spécifiques de paiement, taxes et livraison avant tout remplacement. Prévisualiser une commande, un paiement en attente et un envoi partiel. Aucun message n’est envoyé par les scripts.
6. Configurer une remise automatique de 9,99 $ sur le second article du même modèle, avec les trois couleurs admissibles, et contrôler le montant de 69,99 $ dans le paiement Shopify. Vérifier la répétition de la remise par paire et les cas mixtes. Le code du thème ne peut pas fixer lui-même le prix encaissé. Laisser `pair_ready` désactivé tant que la règle serveur ne donne pas les bons totaux.
7. Vérifier en mode test les frais à 69,98 $ et 69,99 $, puis les taxes, la disponibilité par lieu, les retours, la préparation, le suivi et les étiquettes. Aucune étiquette payante ne doit être achetée pendant la recette. Valider l’adresse d’expédition américaine indépendamment de l’adresse de l’entreprise française.

## Options du thème

| Réglage | Valeur livrée | Fonction |
|---|---|---|
| `prelaunch` | Activé | Panier de test local, aucune commande transmise. Les produits restent en brouillon, en rupture et hors index. |
| `pair_ready` | Désactivé | Autorise l’offre duo dans le panier réel après validation de la remise. |
| `show_offer` | Désactivé | Affiche le détail du lot et une case facultative pour l’autre coupe dans la même taille. Cette option en prévisualisation montre les montants et bloque l’envoi. |
| `pair_popular` | Désactivé | Remplace « Our pick » par « Most Popular » après justification par les ventes. |
| `tints` | Désactivé | Ajoute une nuance au décor selon la teinte choisie. |
| `use_three` | Activé | Utilise le moteur Three.js, puis WebGL 1 ou les vues fixes selon les capacités du navigateur. |

La protection Shopify, l’indexation, le stock et le passage en vente sont indépendants. Aucun de ces réglages ne doit être changé pour ouvrir sans accord du fondateur. Le code conserve volontairement `noindex,nofollow`. Le texte de prévisualisation et les mentions de paiement doivent être revus quand le prestataire et les règles réelles seront connus.
