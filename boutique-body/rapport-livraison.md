# CurveSonnet · rapport de livraison

**Statut au 16 décembre 2026 à Paris** — Vitrine fonctionnelle en prévisualisation privée sur `site-body-astra`. Aucun site public, aucune fusion avec `main`, aucun paiement et aucune commande. Le dossier servi est exclusivement `boutique-body/public/`.

## Parcours vérifiable

[![Accueil de CurveSonnet sur ordinateur](controle/desktop.jpg)](controle/desktop.jpg)

[Tenue de soirée](controle/soiree.jpg) · [Tenue de jour](controle/jour.jpg) · [Fiche du dos nu](controle/dos-nu.jpg) · [Archive de la vitrine](controle/CurveSonnet.zip)

| Accueil mobile | Lot et mensurations 2XL en cm | Panier |
|---|---|---|
| ![Accueil](controle/accueil.jpg) | ![Choix des teintes et de la taille](controle/mensurations.jpg) | ![Panier et livraison gratuite](controle/panier.jpg) |

Suivre le [mode d’emploi](README.md) pour prévisualiser le site depuis le dépôt. Ouvrir la fiche dos nu, sélectionner le lot et deux teintes, puis toucher 2XL. Les plages affichées en pouces sont 44.5–47.5 pour la poitrine, 37.5–41 pour la taille et 47.5–50.5 pour les hanches. En cm, les deux présentations affichent 113–120.7, 95.3–104.1 et 120.7–128.3. Ajouter le lot au panier donne $69.99 et la livraison standard US offerte. Les mêmes fonctions existent sur la fiche dos haut.

## Ce qui est livré

- Onze pages statiques en anglais US. Accueil, deux fiches, guide de tailles, présentation de la marque, créatrices, contact, expédition et retours, confidentialité, conditions et cookies. Aucune dépendance externe à charger dans le navigateur.
- Nom de travail CurveSonnet, logotype, monogramme CS et recherche locale. Sur l’accueil, trois scènes à parcourir au doigt, au clavier ou avec les flèches. Deux vues permettent de comparer les coupes seules et sous une tenue. La cliente peut obtenir un conseil de taille, prévisualiser une couleur ou composer son lot avant de choisir entre achat rapide et fiche détaillée.
- Galerie par teinte avec miniatures, navigation tactile, détails numérotés, choix de l’offre, guide dynamique synchronisé en pouces et cm, conseil taille par deux mesures, favoris et panier local. XL à 4XL sont sélectionnables. L figure au tableau pour comparaison. Le lancement reprend les trois teintes du brief.
- Six bénéfices présentés comme objectifs de conception à tester. Garantie d’échange gratuit de taille ou de remboursement sous 60 jours, six questions fréquentes, recommandation de l’autre coupe, pied de page demandé et appel à composer un duo.
- Structure pour alimenter les photos portées, avant/après, vidéos sous-titrées et avis avec médias, filtre par taille et pourcentage de réponses « true to size ». Aucun avis, score de fit ni volume de ventes fabriqué.
- Métadonnées propres à chaque produit, Open Graph, données structurées Product et Offer. État de disponibilité `OutOfStock` et indexation désactivée pendant la prévisualisation.
- [Douze dossiers de noms](nom-boutique-verifications.md), [charte et logos de travail](branding/charte-marque.md), [offres et quatre modèles de courriels](commercial/offres-et-emails.md), [plan de lancement et quatre scripts vidéo](marketing/plan-marketing.md). Leur usage commercial reste à valider.

## Mesures et contrôles

Dernière version du code contrôlée, `fe32d74`. [Résultats extraits de Lighthouse 13.8.0](controle/lighthouse-mobile.json). Chromium 156, émulation mobile et ralentissement simulé sur serveur local. Ces résultats de laboratoire peuvent varier selon le serveur et les futurs contenus.

| Page | Performance | Accessibilité automatisée | Bonnes pratiques | LCP | CLS |
|---|---:|---:|---:|---:|---:|
| Accueil | 97 | 100 | 100 | 2,5 s | 0,001 |
| Dos nu | 97 | 100 | 100 | 2,5 s | 0 |
| Dos haut | 99 | 100 | 100 | 2,1 s | 0 |

Le score SEO est de 63/100 sur les trois pages. Le seul contrôle SEO en échec est l’indexation, bloquée volontairement. Les tests automatisés d’accessibilité ne couvrent pas tous les usages avec aides techniques.

Les [tests Playwright](tests/store.cjs) passent sur les 11 pages en 320, 390, 820 et 1 440 px. Ils contrôlent les liens, l’absence de débordement horizontal, les principaux boutons, toutes les lignes du tableau et chaque taille achetable, la bascule des unités, le conseil à la borne commune, les galeries, le filtre d’avis vide, les favoris, le seuil de port, le panier, les quantités et la persistance. Sur cinq formats de 320 à 1 440 px, le parcours de la campagne au panier couvre aussi la recherche, la taille proposée, l’affichage sous une tenue, l’achat rapide et le passage du lot à la fiche produit. Contrôle séparé des fichiers publics pour les références internes, les noms de fournisseurs et les métadonnées des WebP.

Les 37 fichiers de l’archive ont été comparés octet par octet au site. Les tests ont été rejoués sur la version extraite, servie localement. Le navigateur de contrôle bloque l’ouverture directe des fichiers locaux. Le mode par double-clic reste à vérifier sur un navigateur qui l’autorise.

## Ce qui attend une décision, un échantillon ou un service

1. **Identité.** La vitrine reprend CurveSonnet à la suite de la préférence exprimée par le fondateur. Les deux autres finalistes sont ArcDrape et DrapeVow. Aucun enregistrement de domaine trouvé lors des contrôles RDAP pour ces trois pistes. Compléter l’examen juridique US, les vérifications européennes si nécessaires et le contrôle de réservation des comptes. Aucun domaine ou identifiant réservé.
2. **Photos et produit.** Les portraits et la campagne sont des illustrations IA signalées. La première source portait une autre marque et concernait un produit proche. Elle est exclue. La seconde sert de référence secondaire du dos haut. Confirmer les droits, la coupe et les teintes exactes. Fournir des prises de vue authentiques autorisées, les mensurations des modèles et les comparaisons réelles. La fermeture reste à documenter. Aucun « Model wears size 2XL » attribué sans preuve.
3. **Guide et promesses.** Mesurer les échantillons, confirmer les équivalences de robe US, le niveau de compression de chaque coupe, le confort, le lavage et les six objectifs avant publicité. Les jauges restent sans position inventée et la grille provisoire est signalée. L’emplacement vidéo et les avis attendent du contenu réel.
4. **Offre.** Le lot affiche « Our pick » en attendant des données qui justifieraient « Most Popular ». « Save $10* » est accompagné de la différence exacte de $9.99. Valider le prix de référence barré de $54.99 et les conditions du lot avant vente.
5. **Exploitation US.** Confirmer vendeur, adresse, fiscalité, support, port sous le seuil, délais, hygiène, remboursement et traitement des retours. Faire relire les politiques provisoires. Relier le stock, le calcul côté serveur, le paiement et les courriels. Stripe figure comme solution prévue, sans intégration active. La page créatrices permet de copier une introduction, elle ne transmet rien. Aucun courriel envoyé, compte marchand ouvert ou partenariat engagé.
6. **Ouverture.** Remplacer les contenus provisoires, vérifier les liens absolus sur le domaine choisi, tester une commande, un échange et un remboursement, puis refaire les contrôles mobiles. N’autoriser l’indexation et la mise en ligne qu’après validation explicite du fondateur.
