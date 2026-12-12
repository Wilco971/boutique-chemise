# Prompt n°10 — Intégrer l'audit SEO à la construction de la version US

## Origine

Audit SEO complet de la boutique actuelle, réalisé le 12/12/2026 selon la
méthode de Paul Vengeons (crawl mesuré des 2 pages, constats prouvés
uniquement). Conclusion de l'audit : ne pas corriger la démo française page
par page — **intégrer les corrections ci-dessous comme exigences de
construction de la version US** (voir
`prompts/version-usa-design-et-pourquoi.md`). Chaque exigence correspond à
un constat mesuré de l'audit, rappelé en une ligne.

## Exigences

### 1. Tout écrire dans le HTML (constat n°1 de l'audit)

Aujourd'hui, dans le HTML brut de la fiche produit, il n'y a **ni prix, ni
les formules Sommeil et Énergie** : tout est injecté par JavaScript. Google
indexe ce contenu en seconde vague ; les robots IA (ChatGPT, Perplexity,
Claude) ne l'exécutent pas et ne voient donc ni les prix ni 2 formules sur 3.

- La version US est **générée en HTML statique complet** : les 3 formules,
  tous les packs et tous les prix sont écrits dans le HTML servi.
- Le JavaScript ne sert qu'au panier et aux interactions, jamais à afficher
  un contenu qui compte (texte, prix, titres).
- Chaque formule a sa section avec un `id` (`#beauty`, `#sleep`, `#energy`)
  et les liens de l'accueil pointent dessus — les ancres actuelles
  (#beaute/#sommeil/#energie) sont cassées faute d'`id` correspondants.

### 2. Fondations d'indexation (constat n°2)

Aujourd'hui : ni `sitemap.xml`, ni `robots.txt`, ni canonical, et `/` et
`/index.html` servent le même contenu en double.

- Ajouter `sitemap.xml` : toutes les pages de la boutique, `lastmod` exacts.
- Ajouter `robots.txt` : tout autoriser (Googlebot, Bingbot et robots IA),
  avec la ligne `Sitemap:`.
- Déclarer un `<link rel="canonical">` sur chaque page.
- Ajouter un `404.html` aux couleurs GUMBOUM, avec des liens vers l'accueil
  et la fiche produit (aujourd'hui, la 404 est celle de GitHub Pages, sans
  aucun lien).

### 3. Vitesse : la vidéo BOUM (constat n°3)

Aujourd'hui, la vidéo BOUM pèse **4,4 Mo** en `preload="auto"` sur les deux
pages, soit ~93 % du poids total mesuré (sans elle : ~315 à 445 Ko par page,
la base statique est propre).

- Recompresser la vidéo **sous 1 Mo** et la passer en `preload="metadata"`,
  démarrage à l'affichage ou au clic, avec un poster en WebP hébergé dans le
  dépôt.
- Rapatrier dans le dépôt, en WebP, l'image aujourd'hui hébergée sur
  CloudFront (149 Ko, domaine tiers, sans cache) et l'utiliser comme poster.
- Garder les autres vidéos en `preload="metadata"` ou `"none"`, comme
  aujourd'hui.

### 4. Pages confiance (constat n°4)

Aujourd'hui, aucune page À propos/Contact/légale n'existe, aucune identité
de vendeur n'apparaît, et les liens « Mentions légales / CGV / Contact » du
pied de page mènent à la fiche produit ou en haut de page. Pour un complément
alimentaire, c'est bloquant dès la première vente.

Créer, en anglais, dès la construction :
- **About** : la marque et son histoire, sans rien inventer.
- **Contact** : l'identité du distributeur US et un moyen de contact réel —
  **laisser en « TBD » ce qui n'est pas encore connu, ne rien inventer**.
- **Terms of Service** et **Privacy Policy**.
- Le **disclaimer FDA** (déjà prévu au prompt n°7) sur la fiche produit.
- Brancher tous les liens du pied de page sur ces vraies pages.

Conserver la section avis **honnête** de la version actuelle (« vos avis
arrivent bientôt », aucun avis, aucune note) tant qu'il n'y a pas de vrais
avis clients. **Interdit : tout avis, témoignage, note ou compteur inventé.**

### 5. Données structurées (constat n°5)

Aujourd'hui : **zéro JSON-LD** sur les 2 pages, alors que les prix affichés
sont justes et conformes à la grille validée.

- Fiche produit : un bloc `Product`/`Offer` par formule, prix en USD selon la
  grille provisoire du prompt n°7 (à valider par Wilco), `priceCurrency:
  "USD"`, disponibilité `InStock`. Modèle (à adapter par formule) :

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "GUMBOUM Beauty — 60 gummies jar",
  "description": "Pectin-based gummies with biotin and zinc. Jar of 60 gummies.",
  "brand": { "@type": "Brand", "name": "GUMBOUM" },
  "offers": {
    "@type": "Offer",
    "priceCurrency": "USD",
    "price": "24.90",
    "availability": "https://schema.org/InStock"
  }
}
</script>
```

- Accueil : un bloc `Organization` (nom, logo ; `sameAs` seulement quand les
  comptes officiels existent).
- **Jamais d'`aggregateRating`** tant qu'il n'y a pas de vrais avis vérifiés.

### 6. Titles, descriptions et partages sociaux

Aujourd'hui : les titles de l'accueil et de la fiche sont quasi identiques
(même intention, même angle — ils se concurrencent), la fiche produit n'a
**pas de meta description**, et il n'y a aucune balise Open Graph.

- Accueil = la marque et la promesse ; fiche = le produit et l'achat
  (ex. fiche : « GUMBOUM Beauty Gummies — 60 Count Jar »).
- Une meta description rédigée pour chaque page (~150 caractères, bénéfice
  + format + livraison).
- `og:title`, `og:description`, `og:image` (le visuel officiel du pot) et
  l'équivalent Twitter Card sur toutes les pages : les partages TikTok,
  Instagram et WhatsApp sont les canaux d'acquisition du projet.
- `lang="en"` sur toutes les pages.

### 7. Images

- `alt` rédigés sur toutes les images produits (aujourd'hui 6 images sur 12
  ont un `alt` vide, dont le sachet héros et les gummies des formules) ;
  `alt` vide uniquement pour le purement décoratif.
- Continuer en WebP pour toutes les images locales (déjà le cas, 20 à 48 Ko
  pièce : ne pas régresser).

## Vérification finale (obligatoire avant de conclure)

1. Relire le **HTML brut servi** (sans exécuter le JavaScript) : les 3
   formules et tous les prix doivent y être lisibles.
2. Vérifier la présence et la validité de `sitemap.xml`, `robots.txt`,
   canonical, `404.html`, JSON-LD et balises Open Graph.
3. Mesurer le poids total de chaque page : la vidéo ne doit plus dominer.
4. Consigner le tout dans `REPRISE.md` : ce qui a été appliqué exigence par
   exigence, ce qui reste en « TBD » (identité du distributeur US, grille
   USD à valider par Wilco), et les écarts éventuels.

## Interdits

- Inventer un avis, une note, un chiffre, une certification ou une identité
  de vendeur.
- Publier un prix différent de la grille du prompt n°7.
- Redessiner les nounours ou la face avant des étiquettes (illustrations
  d'origine du site uniquement, voir `prompts/vectoriels-packaging.md`).
