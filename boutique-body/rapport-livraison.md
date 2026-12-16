# CurveSonnet · rapport de livraison

**Statut au 16 décembre 2026 à Paris** — Vitrine fonctionnelle en prévisualisation privée sur `site-body-astra`. Aucun site public, aucune fusion avec `main`, aucun paiement et aucune commande. Le dossier servi est exclusivement `boutique-body/public/`.

## Corrections demandées par le fondateur

- **Sauvegarde.** Le contrôle porte sur `site-body-astra` dans [boutique-body/public](https://github.com/Wilco971/boutique-chemise/tree/site-body-astra/boutique-body/public). Le code source et les supports de reprise sont sur la même branche. Le dépôt est public. La version 3 de la vitrine hébergée sur Sites est réservée au propriétaire. Seuls les fichiers de `public/` sont servis. Aucun changement de visibilité, de droit de partage ou de la branche `main`.
- **Neuf tailles.** Les deux coupes et l’achat rapide acceptent XS, S, M, L, XL, 2XL, 3XL, 4XL et 5XL. Les trois plages au clic lisent les mêmes cellules que le tableau. La grille de départ est testée contre les neuf lignes du brief. Le guide, le conseiller, les filtres d’avis, les liens, le panier et les données structurées suivent cette gamme. Les [54 variantes](commercial/variantes.csv) attendent leurs quantités physiques. Les essais vont jusqu’au panier sans encaisser.
- **Identité.** Le [monogramme CS](public/assets/mark.svg) accompagne les [lettres dessinées en courbes vectorielles](src/lettering.mjs) dans l’en-tête et le pied. Déclinaisons [claire](branding/logo-light.svg), [sombre](branding/logo-dark.svg), [sociale](branding/social.svg) et [courriel](branding/logo-email.png). Les [quatre modèles HTML](commercial/emails) référencent le PNG en pièce jointe intégrée.
- **Composition et mouvement.** La silhouette au centre, le nom géant en arrière-plan, les plans de profondeur et les transitions au défilement reprennent les principes décrits dans la [référence MUTO ONE du fondateur](modeles/references-3d-animations.md). Les médias, lettres et volumes sont propres à CurveSonnet. Le défilement reste libre. Le réglage de réduction des animations est respecté.
- **Studio 3D.** Le [dos nu à coupe string](controle/studio.jpg) et le [dos haut à jambes courtes](controle/studio-dos-haut.jpg) disposent de deux maillages distincts. La photo du deuxième produit montre l’ouverture sous la poitrine, les lignes de maille et les jambes courtes. La forme de son dos reste indicative en attendant une vue de dos ou l’échantillon. Aucune simulation de pression ou d’ajustement individuel.
- **Rotation et sélection.** Les deux coupes sont accessibles depuis l’accueil, les cartes de la collection et les deux fiches. « Play 360° » lance un tour complet. Le glissement horizontal, les flèches du clavier et les quatre vues par coupe donnent le contrôle de l’angle. Le sélecteur conserve l’orientation et la teinte en 3D. La fiche de destination reprend le choix de teinte et de taille. Le moteur ne charge le maillage suivant qu’au premier changement de coupe. Les 24 vues de secours sont produites avec les mêmes volumes et les mêmes caméras.
- **Comparaison et retours visuels.** Le [curseur](controle/comparer.jpg) montre les illustrations du body et d’une tenue. Les tailles, les teintes, la sélection du lot, les mesures et la progression vers le port offert réagissent au choix. Le niveau de compression et les vrais avant/après attendent les tests sur échantillons.

## Parcours vérifiable

[![Accueil de CurveSonnet sur ordinateur](controle/desktop.jpg)](controle/desktop.jpg)

[Film des deux coupes à 360°](controle/CurveSonnet-360.mp4) · [Studio mobile](controle/studio-mobile.jpg) · [Tenue de soirée](controle/soiree.jpg) · [Tenue de jour](controle/jour.jpg) · [Fiche du dos nu](controle/dos-nu.jpg) · [Archive de la vitrine](controle/CurveSonnet.zip)

| Accueil mobile | Lot et mensurations 2XL en cm | Panier |
|---|---|---|
| ![Accueil](controle/accueil.jpg) | ![Choix des teintes et de la taille](controle/mensurations.jpg) | ![Panier et livraison gratuite](controle/panier.jpg) |

Suivre le [mode d’emploi](README.md) pour prévisualiser le site depuis le dépôt. Ouvrir la fiche dos nu, sélectionner le lot et deux teintes, puis toucher 2XL. Les plages affichées en pouces sont 44.5–47.5 pour la poitrine, 37.5–41 pour la taille et 47.5–50.5 pour les hanches. En cm, les deux présentations affichent 113–120.7, 95.3–104.1 et 120.7–128.3. Ajouter le lot au panier donne $69.99 et la livraison standard US offerte. Les mêmes fonctions existent sur la fiche dos haut.

## Ce qui est livré

- Onze pages statiques en anglais US. Accueil, deux fiches, guide de tailles, présentation de la marque, créatrices, contact, expédition et retours, confidentialité, conditions et cookies. Aucune dépendance externe à charger dans le navigateur.
- Nom de travail CurveSonnet, logotype, monogramme CS et recherche locale. Sur l’accueil, trois scènes à parcourir au doigt, au clavier ou avec les flèches. Deux vues permettent de comparer les coupes seules et sous une tenue. La cliente peut obtenir un conseil de taille, prévisualiser une couleur ou composer son lot avant de choisir entre achat rapide et fiche détaillée.
- Galerie par teinte avec miniatures, navigation tactile, détails numérotés, choix de l’offre, guide dynamique synchronisé en pouces et cm, conseil taille par deux mesures, favoris et panier local. Les neuf tailles du XS au 5XL sont sélectionnables. Le lancement reprend les trois teintes du brief.
- Six bénéfices présentés comme objectifs de conception à tester. Garantie d’échange gratuit de taille ou de remboursement sous 60 jours, six questions fréquentes, recommandation de l’autre coupe, pied de page demandé et appel à composer un duo.
- Structure pour alimenter les photos portées, avant/après, vidéos sous-titrées et avis avec médias, filtre par taille et pourcentage de réponses « true to size ». Aucun avis, score de fit ni volume de ventes fabriqué.
- Métadonnées propres à chaque produit, Open Graph, données structurées Product et Offer. État de disponibilité `OutOfStock` et indexation désactivée pendant la prévisualisation.
- [Douze dossiers de noms](nom-boutique-verifications.md), [charte et logos de travail](branding/charte-marque.md), [offres et quatre modèles de courriels](commercial/offres-et-emails.md), [plan de lancement et quatre scripts vidéo](marketing/plan-marketing.md). Leur usage commercial reste à valider.

## Mesures et contrôles

Dernière version du code contrôlée, `1eb6ee6`. [Résultats extraits de Lighthouse 13.8.0](controle/lighthouse-mobile.json). Chromium 156, émulation mobile et ralentissement simulé sur serveur local. Ces résultats de laboratoire peuvent varier selon le serveur et les futurs contenus.

| Page | Performance | Accessibilité automatisée | Bonnes pratiques | LCP | CLS |
|---|---:|---:|---:|---:|---:|
| Accueil | 96 | 100 | 100 | 2,5 s | 0,001 |
| Dos nu | 95 | 100 | 100 | 2,4 s | 0 |
| Dos haut | 98 | 100 | 100 | 2,3 s | 0 |

Le score SEO est de 63/100 sur les trois pages. Le seul contrôle SEO en échec est l’indexation, bloquée volontairement. Les tests automatisés d’accessibilité ne couvrent pas tous les usages avec aides techniques.

Les [tests Playwright](tests/store.cjs) passent sur les 11 pages en 320, 390, 820 et 1 440 px. Ils contrôlent les liens, l’absence de débordement horizontal, les principaux boutons, toutes les lignes du tableau et chaque taille achetable, la bascule des unités, le conseil à la borne commune, les galeries, le filtre d’avis vide, les favoris, le seuil de port, le panier, les quantités et la persistance. Sur cinq formats de 320 à 1 440 px, le parcours de la campagne au panier couvre aussi la recherche, la taille proposée, l’affichage sous une tenue, l’achat rapide et le passage du lot à la fiche produit. Contrôle séparé des fichiers publics pour les références internes, les noms de fournisseurs et les métadonnées des WebP.

Les [tests du studio](tests/immersive.cjs) contrôlent la composition de l’accueil sur vingt formats de 320 × 568 à 2 560 × 1 440 px. Les scénarios avec et sans WebGL couvrent les deux coupes, les trois couleurs, les quatre angles, les deux calques du comparateur, la sélection d’un lot et le passage au panier en 5XL et 2XL. Sur tablette simulée en 1 180 × 820 px, le test ouvre directement le dos haut, lance la rotation et change de coupe en mouvement. Tests sur Chromium, sans essai physique sur iPad.

Les [68 fichiers de l’archive](controle/SHA256SUMS) ont été comparés octet par octet au site. Les tests ont été rejoués sur la version extraite, servie localement. Le navigateur de contrôle bloque l’ouverture directe des fichiers locaux. Le mode par double-clic reste à vérifier sur un navigateur qui l’autorise.

## Ce qui attend une décision, un échantillon ou un service

1. **Identité.** La vitrine reprend CurveSonnet à la suite de la préférence exprimée par le fondateur. Les deux autres finalistes sont ArcDrape et DrapeVow. Aucun enregistrement de domaine trouvé lors des contrôles RDAP pour ces trois pistes. Compléter l’examen juridique US, les vérifications européennes si nécessaires et le contrôle de réservation des comptes. Aucun domaine ou identifiant réservé.
2. **Photos et produit.** Les portraits et la campagne sont des illustrations IA signalées. La première source portait une autre marque et concernait un produit proche. Elle est exclue. La seconde sert de référence secondaire du dos haut. Confirmer les droits, la coupe et les teintes exactes. Fournir des prises de vue authentiques autorisées, les mensurations des modèles et les comparaisons réelles. La fermeture reste à documenter. Aucun « Model wears size 2XL » attribué sans preuve.
3. **Guide et promesses.** Mesurer les échantillons, confirmer les équivalences de robe US, le niveau de compression de chaque coupe, le confort, le lavage et les six objectifs avant publicité. Les jauges restent sans position inventée et la grille provisoire est signalée. L’emplacement vidéo et les avis attendent du contenu réel.
4. **Offre.** Le lot affiche « Our pick » en attendant des données qui justifieraient « Most Popular ». « Save $10* » est accompagné de la différence exacte de $9.99. Valider le prix de référence barré de $54.99 et les conditions du lot avant vente.
5. **Exploitation US.** Confirmer vendeur, adresse, fiscalité, support, port sous le seuil, délais, hygiène, remboursement et traitement des retours. Faire relire les politiques provisoires. Relier le stock, le calcul côté serveur, le paiement et les courriels. Stripe figure comme solution prévue, sans intégration active. La page créatrices permet de copier une introduction, elle ne transmet rien. Aucun courriel envoyé, compte marchand ouvert ou partenariat engagé.
6. **Ouverture.** Remplacer les contenus provisoires, vérifier les liens absolus sur le domaine choisi, tester une commande, un échange et un remboursement, puis refaire les contrôles mobiles. N’autoriser l’indexation et la mise en ligne qu’après validation explicite du fondateur.

## Journal des livraisons

Chaque lien ouvre les modifications fichier par fichier du commit envoyé à GitHub. Les livraisons suivent la branche `site-body-astra` du premier catalogue jusqu’aux contrôles de la version 3. Le commit de ce rapport et les évolutions ultérieures sont visibles dans [l’historique de la branche](https://github.com/Wilco971/boutique-chemise/commits/site-body-astra/boutique-body/).

| Commit | Étape |
|---|---|
| [`7782092`](https://github.com/Wilco971/boutique-chemise/commit/7782092455e8ad0e2d5f2c61ac99f0289612ad22) | Définir le catalogue US, les offres et la grille de tailles commune |
| [`eb7b9f0`](https://github.com/Wilco971/boutique-chemise/commit/eb7b9f03cc6cb363b5baf1960e0093a72d3b07b3) | Composer l’accueil, la navigation et les visuels de maquette en WebP avec polices locales |
| [`a6386b0`](https://github.com/Wilco971/boutique-chemise/commit/a6386b0e2e08946bbabaaa3277d9070e1205f22e) | Construire les fiches, le guide interactif, le panier local et les pages d’aide et de politique US |
| [`314d1fe`](https://github.com/Wilco971/boutique-chemise/commit/314d1fedb39a07e09209532a36de558cf6d82be5) | Adapter le cadrage au mobile et finaliser les styles accessibles du parcours |
| [`88619b1`](https://github.com/Wilco971/boutique-chemise/commit/88619b1d25966d0ca8a061e09693b6123ee19ab7) | Préparer l’identité provisoire régénérable et les tests de navigation sur quatre écrans |
| [`1d4e68a`](https://github.com/Wilco971/boutique-chemise/commit/1d4e68a9afedc1b28f5f908eaf7220186dac3cb6) | Documenter les offres, les quatre e-mails et le lancement avec les créatrices US |
| [`790ed1c`](https://github.com/Wilco971/boutique-chemise/commit/790ed1ce3b3ba314377c0ff8d80009dab2b6f340) | Tracer les recherches de domaines, marques et commerces pour douze noms et classer les trois finalistes |
| [`dd1be84`](https://github.com/Wilco971/boutique-chemise/commit/dd1be84b153d6d83f8b64e3854132f7601ef3143) | Refléter les deux teintes dans le panier et prévoir les photos de fit et les noms longs |
| [`ab66fc4`](https://github.com/Wilco971/boutique-chemise/commit/ab66fc45e042bed6b495ee82124425da58ab59a5) | Livrer le guide de reprise, les captures mobiles, les mesures et la liste des validations en attente |
| [`7807a50`](https://github.com/Wilco971/boutique-chemise/commit/7807a50278f1f2d2616326e635ff0e4bb4555311) | Habiller la vitrine CurveSonnet du monogramme CS et ajouter la recherche locale |
| [`a268a7c`](https://github.com/Wilco971/boutique-chemise/commit/a268a7c8631dc1b1b52c7f7678114259d0aed6a6) | Créer les trois scènes de campagne, la comparaison des coupes et l’achat rapide avec guide de taille partagé |
| [`1584d2e`](https://github.com/Wilco971/boutique-chemise/commit/1584d2ed496e8e5ca6badc5962d073452b6c4cc1) | Illustrer la galerie et les tenues sur les deux fiches, indiquer le seuil de port dans le panier |
| [`fe32d74`](https://github.com/Wilco971/boutique-chemise/commit/fe32d74f658bf393b216ff26b0c6ee6519160b75) | Rendre les mesures immédiatement accessibles et tester le parcours de la campagne au panier sur cinq formats |
| [`09726b9`](https://github.com/Wilco971/boutique-chemise/commit/09726b9dcf7c74222f91f5bfe0b7c343b8b6ac33) | Décliner CurveSonnet dans la charte, les e-mails et les quatre scripts de lancement |
| [`8e8ea3b`](https://github.com/Wilco971/boutique-chemise/commit/8e8ea3b1a93e2a458f5355f6b91cb57bb7506fb2) | Livrer la visite CurveSonnet sur GitHub avec captures, archive vérifiée et audits mobiles |
| [`f449971`](https://github.com/Wilco971/boutique-chemise/commit/f4499713dd9a8bb9dcb6c3b4ec3ca757748aaccc) | Intégrer les correctifs du fondateur, la grille XS–5XL et les références immersives |
| [`2d5ab5a`](https://github.com/Wilco971/boutique-chemise/commit/2d5ab5ab1b7954234d55bd7271ad7ffd5674fa9f) | Ouvrir les neuf tailles XS–5XL sur les deux coupes et contrôler chaque mesure et variante |
| [`f71e9ce`](https://github.com/Wilco971/boutique-chemise/commit/f71e9ce5c96ac69db6e408c08fcdabb5c0e8ac37) | Dessiner les capitales de CurveSonnet et signer l’en-tête, le pied de page et les e-mails du monogramme CS |
| [`3b3dc4e`](https://github.com/Wilco971/boutique-chemise/commit/3b3dc4ef0948e435aad11e6efca17476d6d97f15) | Sauvegarder la campagne en profondeur, le body WebGL manipulable et ses douze vues sans GPU |
| [`3f04a95`](https://github.com/Wilco971/boutique-chemise/commit/3f04a95069aed2bd84209fabb8f4e6a144249d05) | Intégrer les dernières consignes de finition et de contrôle des sauvegardes |
| [`b8454e6`](https://github.com/Wilco971/boutique-chemise/commit/b8454e6dbaa630b33f2851a93218e47a757fccc1) | Accorder le défilement aux plans du visuel, ajouter le comparateur tactile et affiner les transitions |
| [`818d06d`](https://github.com/Wilco971/boutique-chemise/commit/818d06d0158bd7745148196dc95540a175e71446) | Charger la scène à son approche, alléger le maillage et tester les quatre vues avec et sans WebGL |
| [`d54d7ba`](https://github.com/Wilco971/boutique-chemise/commit/d54d7ba6110b327a3a4f428111c8b5b6d4b6adfa) | Recentrer chaque silhouette de part et d’autre du curseur et vérifier les deux photos sur chaque coupe |
| [`16d5072`](https://github.com/Wilco971/boutique-chemise/commit/16d50729eb32f88ff4266c72d1b73369bf01413f) | Livrer les captures du studio, les mesures mobiles et les empreintes des 56 fichiers de la vitrine |
| [`e76b3f4`](https://github.com/Wilco971/boutique-chemise/commit/e76b3f4169e67cf73e38fda105dfd1941d28289a) | Documenter les corrections et lister les commits vérifiables pour le coordinateur |
| [`2f7c4bd`](https://github.com/Wilco971/boutique-chemise/commit/2f7c4bd2691ef0cca0e2fd8420746f2b578b1640) | Modéliser le body dos haut à jambes courtes et générer ses douze vues sans WebGL |
| [`fd6b2a0`](https://github.com/Wilco971/boutique-chemise/commit/fd6b2a0d8f2ac7d6288c769e3525495948cf07c5) | Comparer les deux coupes en 3D et lancer un tour complet depuis l’accueil et les deux fiches |
| [`1eb6ee6`](https://github.com/Wilco971/boutique-chemise/commit/1eb6ee6b5472f4be35acb6644fb8ae38a4026c8c) | Reprendre le texte visible du lien 3D pour la commande vocale des deux modèles |
| [`1be7350`](https://github.com/Wilco971/boutique-chemise/commit/1be7350c536ac9d4f7a2cc7021756e55045306f6) | Présenter les deux maillages côte à côte dans un film de huit secondes |
| [`29c9bba`](https://github.com/Wilco971/boutique-chemise/commit/29c9bbae6843598d0608212c995acfcea125d4f0) | Contrôler la rotation sur tablette et livrer l’archive vérifiée des 68 fichiers, les vues et les audits |
