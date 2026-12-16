# Intégration des produits du fournisseur dans la boutique CurveSonnet

Tu travailles dans le dépôt GitHub `Wilco971/boutique-chemise`. La boutique
CurveSonnet (bodys gainants, marché US, site en anglais, prix en USD) existe
déjà : le design créé par Astra est sur la branche `site-body-astra`, et le
back-office Shopify contient déjà la collection CurveSonnet et deux produits
(Backless Sculpt Bodysuit, High-Back Sculpt Bodysuit).

## Ta mission

Intégrer les 3 nouveaux produits dont les photos fournisseur viennent
d'arriver dans ce même dépôt, dossier `fournisseur-nanbin/` :

1. **Sculpt Seamless Mid-Thigh Bodysuit** — dossier `fournisseur-nanbin/MT000459-mid-thigh/`
2. **Sculpt Seamless Brief Bodysuit** — dossier `fournisseur-nanbin/MT000460-brief/`
3. **Sculpt Seamless Thong Bodysuit** — dossier `fournisseur-nanbin/MT000494-thong/`

Le dépôt des photos est progressif : travaille avec les fichiers présents
dans chaque dossier au moment où tu passes ; la structure est la suivante :
par couleur (`black`, `cocoa`, `jasperlight-brown`, `khaki`, plus `rednew`
pour le MT000460), sous-dossiers `details/`, `model-photos/` (parfois
`model-photos-fat-model/` et `model-photos-slim-model/` séparés),
`promotional-images/`, et vidéos. Le fichier `fournisseur-nanbin/mapping.csv`
donne la correspondance avec les noms de fichiers d'origine du fournisseur,
et `fournisseur-nanbin/README.md` décrit le contenu.

## Règles produit (CurveSonnet)

- Couleurs vendues : celles des dossiers photos, nommées en anglais
  (Black, Cocoa, Jasper, Khaki, et Red pour le MT000460).
- Tailles : XS à 5XL, avec le tableau de mensurations dynamique déjà utilisé
  sur le site Astra (les mensurations s'affichent au clic sur la taille).
- Prix : 39,99 $ l'unité, prix barré 54,99 $ ; lot de 2 à 69,99 $.
- Garantie mise en avant : échange gratuit sous 60 jours.
- Arguments de vente : utilise ceux du fichier `fournisseur-nanbin/argumentaires-produits.md` du dépôt (arguments vérifiés sur les visuels officiels du fournisseur ; composition 77 % polyamide / 23 % élasthanne confirmée pour le Mid-Thigh).
- Photos portées : utiliser à la fois les photos modèle mince et modèle
  grande taille (la marque s'adresse à toutes les silhouettes).
- Pied de page : le pied de page standard de la marque, identique aux autres
  pages du site.

## Interdictions

- Ne jamais afficher le nom du fournisseur (ni « Nanbin », ni « Sandra »,
  ni aucune référence fournisseur) nulle part sur le site ou dans les
  métadonnées visibles par les clientes.
- Aucun faux avis, aucune fausse certification, aucun chiffre inventé.
- Ne pas inventer de prix d'achat, de composition matière chiffrée ou de
  caractéristique absente des fichiers reçus.

## Méthode de travail

- Pars de la branche `site-body-astra` et crée une branche
  `integration-produits-fournisseur` ; ouvre une pull request vers
  `site-body-astra`, **sans fusionner et sans rien publier** : la validation
  se fera après relecture.
- Commence par le MT000459 (Mid-Thigh), couleur Black, dont les photos sont
  complètes en premier, puis applique la même structure aux autres produits
  et couleurs au fur et à mesure que leurs photos sont présentes.
- Pour chaque produit : page produit complète au même niveau de finition que
  le reste du site (galerie par couleur, sélecteur de taille avec
  mensurations, lot de 2, garantie 60 jours, vidéos quand elles existent),
  plus les données produit structurées (titre, description, variantes
  couleur × taille, prix) prêtes à être reportées dans Shopify.
- Termine par un rapport dans la pull request : ce qui est intégré, produit
  par produit et couleur par couleur, ce qui manque encore (photos absentes),
  et les points qui demandent une décision.
