# CurveSonnet · Préparation Shopify

**Adresse `*.myshopify.com` en attente.** La création de la boutique reste à effectuer après connexion du titulaire. Aucun forfait souscrit, aucun paiement engagé, aucune publication. La durée de l’essai et les tarifs promotionnels restent à vérifier sur l’offre présentée au compte.

[Thème prêt à importer](shopify/CurveSonnet-1.0.0.zip) · [Catalogue de lancement](shopify/catalogue/launch-shopify.csv) · [Notice technique](shopify/README.md) · [Réglages prévus](shopify/preparation.json)

## Avancement

| Élément | Travail enregistré | Contrôle restant dans Shopify |
|---|---|---|
| Boutique | Nom CurveSonnet, marché américain, USD, anglais, fuseau Europe/Paris et forfait Basic consignés dans le fichier de préparation | Créer la boutique, vérifier l’offre et les paramètres, puis relever l’adresse définitive. Les renseignements du vendeur restent hors de ce rapport public. |
| Thème | Le ZIP de 99 fichiers reprend les onze pages de la vitrine. Logo, lettrage, héros, animations, deux modèles 3D, commande au doigt et au clavier, rotation à 360° et 24 vues fixes. | Ajouter le thème à la bibliothèque privée et vérifier la protection par mot de passe. Contrôler chaque page dans l’aperçu hébergé. |
| Produits | Dos nu et dos haut. Deux brouillons CSV, 54 variantes, stock zéro et vente en rupture interdite. Neuf tailles de XS à 5XL, teintes Black, Espresso et Cappuccino. [Treize futures coupes](shopify/catalogue/upcoming.json) séparées, sans prix ni stock inventés. | Importer et vérifier chaque variante, chaque emplacement et le statut des canaux. Attendre les photos HD, prix et grilles des prochaines coupes. |
| Tailles | Les mesures poitrine, taille et hanches s’affichent au clic. Les 18 combinaisons coupe et taille ont été vérifiées en pouces et en centimètres contre le guide. | Valider les mensurations avec les échantillons. |
| Vente | 39,99 $ à l’unité et prix de comparaison de 54,99 $ selon le brief. Deux pièces du même modèle reviennent à 69,99 $, soit 9,99 $ d’économie sur 79,98 $. Garantie de 60 jours et échange de taille gratuit près du bouton. | Confirmer la base du prix barré, paramétrer la remise dans Shopify et tester le montant effectivement encaissé. |
| Panier | Le mode de prévisualisation conserve le panier local. Le module de vente utilise les identifiants de variantes, le contrôle du stock et le panier Shopify. Les requêtes d’ajout ont été testées avec des données simulées. | Essai réel du thème privé avec le mode de paiement test. Contrôler le duo, les teintes identiques et différentes, le modèle supplémentaire et le refus d’une rupture. |
| Livraison | Standard US à 4,99 $ en dessous de 69,99 $, gratuite à partir de 69,99 $. Préparation de 1 à 2 jours et transport de 3 à 6 jours prévus. | Définir les tarifs, l’adresse de départ, le transporteur, les poids et les colis. Tester une étiquette sans achat. Configurer les taxes selon les obligations et inscriptions fiscales confirmées. |
| Notifications | Deux modèles Liquid préparés pour la [commande](shopify/notifications/order-confirmation.liquid) et l’[expédition](shopify/notifications/shipping-confirmation.liquid). Test local des variables et d’un envoi partiel. | Appliquer les couleurs et le logo, vérifier les aperçus Shopify et le destinataire des réponses. Aucun e-mail envoyé. |

## Fidélité visuelle

Les [22 mesures](shopify/controle/comparison.json) portent sur la vitrine statique et le thème rendu localement avec LiquidJS dans Chromium. Sur les onze pages, **zéro pixel différent** à 390 et 1 440 px de largeur dans les états testés, avant compression des images. Les captures montrent la vitrine d’origine à gauche et le rendu Liquid local à droite. Les animations sont réduites pour stabiliser la prise de vue, avec la scène 3D initialisée.

**La validation sur Shopify reste ouverte.** Il faudra répéter les captures sur la boutique protégée. L’hébergement, les composants injectés par Shopify et le paiement ne sont pas couverts par la comparaison locale.

| Page | Mobile | Ordinateur |
|---|---|---|
| Accueil | [390 px](shopify/controle/index-390.webp) | [1 440 px](shopify/controle/index-1440.webp) |
| Body dos nu | [390 px](shopify/controle/backless-390.webp) | [1 440 px](shopify/controle/backless-1440.webp) |
| Body dos haut | [390 px](shopify/controle/highback-390.webp) | [1 440 px](shopify/controle/highback-1440.webp) |
| Guide des tailles | [390 px](shopify/controle/size-guide-390.webp) | [1 440 px](shopify/controle/size-guide-1440.webp) |
| Notre histoire | [390 px](shopify/controle/story-390.webp) | [1 440 px](shopify/controle/story-1440.webp) |
| Créatrices | [390 px](shopify/controle/creators-390.webp) | [1 440 px](shopify/controle/creators-1440.webp) |
| Contact | [390 px](shopify/controle/contact-390.webp) | [1 440 px](shopify/controle/contact-1440.webp) |
| Confidentialité | [390 px](shopify/controle/privacy-390.webp) | [1 440 px](shopify/controle/privacy-1440.webp) |
| Conditions | [390 px](shopify/controle/terms-390.webp) | [1 440 px](shopify/controle/terms-1440.webp) |
| Livraison et retours | [390 px](shopify/controle/shipping-390.webp) | [1 440 px](shopify/controle/shipping-1440.webp) |
| Cookies | [390 px](shopify/controle/cookies-390.webp) | [1 440 px](shopify/controle/cookies-1440.webp) |

Le thème reprend les maillages et les matériaux de la vitrine dans Three.js. Le rendu WebGL 1 et les images de secours restent disponibles. Les volumes sont des illustrations. La coupe exacte du dos haut doit être contrôlée sur échantillon.

Les ajouts qui modifieraient la maquette restent optionnels. Le paramètre `show_offer` présente le détail chiffré du duo et une case pour ajouter l’autre coupe à 39,99 $. Le réglage `tints` modifie le décor selon la teinte. La mention « Most Popular » attend des ventes qui la justifient. « Our pick » est conservé par défaut. Le pied de page de prévisualisation indique que le paiement Stripe est prévu et fermé. Le mode de vente doit refléter les moyens réellement activés.

## Textes juridiques

Le dossier `curvesonnet-legal/` n’a pas été retrouvé dans les versions consultées de `main` et de `site-body-astra`. La prévisualisation conserve les quatre textes provisoires de la vitrine et prévoit une page de mentions légales. Aucune politique définitive n’a été déclarée intégrée.

À réception, insérer les cinq textes approuvés dans les pages `terms-of-service`, `shipping-and-returns`, `privacy-policy`, `cookie-policy` et `legal-notice`. Le thème donne priorité au contenu des pages juridiques de Shopify. Vérifier les coordonnées, le régime réel des cookies, les délais de livraison, les conditions d’échange et le traitement des remboursements.

## Domaine curvesonnet.com et DNS IONOS

**Aucun changement DNS à effectuer à ce stade.** L’administration demande une connexion avant d’accéder à **Paramètres → Domaines → Connect existing domain**. Les valeurs propres à la boutique ne sont pas disponibles. Le domaine reste non confirmé.

| Enregistrement | Valeur à transmettre à Jean |
|---|---|
| A du domaine racine | Attendre la cible exacte fournie par Shopify. |
| CNAME de www | Attendre le nom et la cible affichés dans l’administration. |
| TXT de vérification | Relever le nom et la valeur uniquement si Shopify le demande. |
| Autres enregistrements éventuels | Recopier les exigences de la boutique, y compris IPv6 si demandé. |

Après activation du domaine chez IONOS, conserver les enregistrements de messagerie. Confirmer la résolution du domaine racine et de www, la vérification Shopify et le certificat HTTPS avant de déclarer le raccordement terminé.

## Actions du fondateur

1. Terminer l’authentification Shopify dans la fenêtre sécurisée. Aucun mot de passe, code ni numéro de carte n’est à envoyer dans le chat.
2. Fournir l’emplacement des cinq textes juridiques et confirmer l’adresse d’expédition, les renseignements fiscaux et les produits sur échantillons.
3. Vérifier les conditions du forfait Basic et saisir personnellement le moyen de paiement si nécessaire. Effectuer les validations d’identité et bancaires pour les paiements.
4. Valider le rendu hébergé, les coûts du panier, les commandes de test et le stock. Donner un accord explicite avant ouverture. Conserver la protection Shopify et la consigne de non-indexation jusque-là.

## Contrôles et historique

[Shopify Theme Check](shopify/controle/theme-check.json) a rendu zéro erreur et zéro avertissement sur l’archive extraite. Les fichiers de la [version ZIP](shopify/CurveSonnet-1.0.0.zip) ont été comparés octet par octet aux sources, puis le fichier téléchargé depuis GitHub a été vérifié avec la même [empreinte SHA-256](shopify/controle/theme.sha256).

La branche de livraison est `site-body-astra`. Le site statique de départ reste à la révision `1eb6ee6`. La consigne de fidélité visuelle figure dans la [révision du brief](https://github.com/Wilco971/boutique-chemise/blob/c8b32e5/boutique-body/prompt-creation-shopify-curvesonnet.md). Aucune fusion vers `main`.

- [5e72096](https://github.com/Wilco971/boutique-chemise/commit/5e720968571df7f38d90da60d432d39872aae93f) Préparer les 54 variantes Shopify en brouillon et les 13 futures coupes hors import
- [90b99dd](https://github.com/Wilco971/boutique-chemise/commit/90b99dd5b729c56965f6699fa8b96b5a3601afcb) Transposer les onze pages dans un thème Liquid, réutiliser les maillages avec Three.js et isoler le panier Shopify
- [6c3ed8b](https://github.com/Wilco971/boutique-chemise/commit/6c3ed8b23a2b21411a743903e427c675009856bd) Comparer les 11 pages en Liquid local avec la vitrine à 390 et 1440 pixels
- [38a4af0](https://github.com/Wilco971/boutique-chemise/commit/38a4af06ac29a3dd7e13abb4f65ebfe2eb5ed75b) Livrer le ZIP Shopify CLI vérifié et les tests de stock, panier, tailles et repli 3D
- [c1ea2df](https://github.com/Wilco971/boutique-chemise/commit/c1ea2dfeed0e7149b315bc3da51109cdc8e442b4) Préparer les notifications Shopify de commande et d’expédition aux couleurs CurveSonnet
- [9069ffd](https://github.com/Wilco971/boutique-chemise/commit/9069ffdaa02c57248d68a7156ab1c4e99b58a9fd) Documenter les réglages Shopify, la validation des offres et les étapes avant ouverture
