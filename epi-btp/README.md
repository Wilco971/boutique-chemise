# Site EPI BTP — catalogue SAFETYBOY et demande de devis

Site statique (HTML, CSS, JavaScript, sans framework) : 238 produits du catalogue SAFETYBOY en 10 familles, une fiche par produit, un panier-devis et les pages légales. Pas de paiement en ligne : le visiteur compose sa sélection et envoie une demande de devis.

Le récapitulatif de l'extraction (produits par famille, informations à compléter, incohérences du catalogue) est dans **`RECAP.md`**.

## Où se trouve quoi

```
epi-btp/
├── index.html, catalogue/, devis/, a-propos/, contact/, mentions-legales/, cgv/, confidentialite/, 404.html
├── chaussures-de-securite/ … signalisation/   une page par famille, puis une page par produit (famille/référence/)
├── data/
│   ├── site.json        nom de la boutique, coordonnées, société, réglages du formulaire
│   └── products.json    familles et produits : textes, tailles, normes, photos, prix
├── assets/
│   ├── css/site.css     toute la mise en page
│   ├── js/site.js       menu, recherche, panier-devis, formulaire, prix
│   ├── fonts/           Barlow et Barlow Condensed (licence OFL), hébergées avec le site
│   └── img/             photos produits (WebP 400 et 900 px), visuels détourés, icônes, image de partage
└── outils/generer.py    génère toutes les pages à partir des deux fichiers JSON
```

## Modifier les prix

Dans `data/products.json`, chaque produit a un champ `"prix_ht": null`. Remplacer `null` par le prix de vente HT en euros, par exemple `"prix_ht": 24.9`. La fiche affiche alors « 24,90 € HT / paire » au lieu de « Prix sur demande ».

Le navigateur relit ce fichier à chaque visite : un prix modifié s'affiche **sans rien régénérer**. Régénérer reste conseillé pour que le prix soit aussi dans le code des pages (référencement).

## Modifier les textes et régénérer les pages

1. Modifier `data/products.json` (textes, tailles, normes…) ou `data/site.json` (nom, e-mail, téléphone, société).
2. Depuis ce dossier, lancer : `python3 outils/generer.py`

Ne jamais retoucher les pages HTML à la main : elles sont écrasées à chaque génération.

`python3 outils/generer.py --apercu` génère des liens vers `…/index.html`, pour ouvrir le site en double-cliquant sur les fichiers ou pour l'aperçu Claude. Pour la mise en ligne, utiliser la commande sans `--apercu` (adresses propres comme `/gants/`).

`python3 outils/generer.py --leger` fait la même chose que `--apercu`, mais avec les photos de 400 px seulement : utile pour un aperçu léger. Pour la mise en ligne, toujours la commande sans option.

`python3 outils/vitrine.py` crée `vitrine.html` : l'accueil et tout le catalogue (recherche et filtres compris) dans un seul fichier autonome, à ouvrir ou à envoyer tel quel. Les fiches détaillées, le panier-devis et les pages légales restent sur le site complet. À relancer après chaque modification des données.

## Recevoir les demandes de devis

Deux possibilités, dans `data/site.json` :

- **Par e-mail (le plus simple)** : renseigner `contact.email`. À l'envoi, la page de confirmation ouvre la messagerie du visiteur avec la demande déjà rédigée (il lui reste à cliquer sur Envoyer).
- **Sans messagerie** : créer un formulaire gratuit chez un service comme Formspree, puis coller son adresse dans `formulaire_devis.endpoint`. Les demandes arrivent alors directement par e-mail.

Puis régénérer.

## Mettre en ligne

Le site fonctionne dans n'importe quel dossier, à la racine d'un domaine ou dans un sous-dossier (liens relatifs).

- **GitHub Pages** : une fois la branche fusionnée dans `main`, le site est servi à l'adresse indiquée dans `url_site`.
- **Netlify, OVH, o2switch…** : envoyer le contenu du dossier tel quel.

Avec un nom de domaine propre, mettre à jour `url_site` dans `data/site.json` (balises canonical, partage, sitemap), puis régénérer.

## Avant la mise en ligne

- Remplir les champs « [À COMPLÉTER] » de `data/site.json` et faire valider les brouillons de mentions légales, CGV et confidentialité.
- Passer `"masquer_a_completer": true` pour cacher les lignes « À compléter » restantes sur les fiches.
- Vérifier les normes auprès du fournisseur (voir `RECAP.md`, partie « Avant de vendre »).
