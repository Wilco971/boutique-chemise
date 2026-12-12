# Ajout — GUMBOUM : design Google (DESIGN.md + polish) et section « Pourquoi GUMBOUM »

## Mission

Deux chantiers sur la boutique GUMBOUM de ce dépôt, sans toucher aux prix, au design d'étiquette, au sélecteur de formules ni au fonctionnement du panier :

- **Chantier A** : appliquer les ressources design officielles de Google (déjà choisies par Wilco, dépôt de référence : `Wilco971/ressources-design-google`) pour créer la fiche de marque du site et améliorer le niveau de finition des pages.
- **Chantier B** : ajouter une section « Pourquoi GUMBOUM » qui explique, formule par formule, **le problème du quotidien → la réponse GUMBOUM → les bienfaits autorisés**, pour que le visiteur comprenne en dix secondes pourquoi acheter.

## Chantier A — Design Google

### A1. Créer le `DESIGN.md` de GUMBOUM à la racine du dépôt

Format du dépôt Google `design.md` (voir le dépôt de référence ci-dessus, notamment l'exemple `examples/atmospheric-glass/DESIGN.md`). Extraire la fiche **depuis le site existant** (esprit de l'outil `extract-design-md` des stitch-skills Google) :

- Couleurs : turquoise de marque ; corail/rose (Beauté), violet profond (Sommeil), orange/jaune vif (Énergie) ; fonds et textes tels qu'utilisés dans les pages actuelles.
- Typographies : celles des pages actuelles (titres et texte), avec tailles et graisses.
- Espacements, rayons d'angle, ombres, styles des boutons, cartes et badges tels qu'implémentés.
- Composants récurrents : héros, collection 3D, ticker, cartes bundles, tuiles bénéfices.

Le `DESIGN.md` devient la référence : toute modification de ce chantier et des suivants doit s'y conformer.

### A2. Améliorations de finition (sans changer la structure ni le code modèle de l'accueil)

En s'appuyant sur `modern-web-guidance` (Google Chrome) et en évitant le look générique (principes de `gemini-frontend-design`) :

- Transitions douces lors du changement de formule (la teinte de la page et du pot changent sans à-coup, fondu court).
- Apparition des sections au défilement, sobres et déjà dans l'esprit du site (pas d'effets nouveaux spectaculaires : la page d'accueil garde le code repris de Cute Beauty).
- Effet « verre dépoli » (Atmospheric Glass) **uniquement** sur les badges et la barre d'achat fixe, si le rendu reste lisible sur mobile.
- Micro-interactions : retour visuel au toucher/clic sur les cartes bundles et le bouton panier.

### A3. Contrôle qualité avant de rendre

- Accessibilité (esprit `a11y-debugging`, Chrome DevTools) : contrastes texte/fond suffisants sur les trois teintes de formules, zones tactiles d'au moins 44 px, textes lisibles sur mobile.
- Responsive (cours web.dev « Learn Responsive Design ») : vérifier 360 px, 768 px et bureau ; aucun débordement horizontal.
- Performance : ne pas alourdir la page (aucune nouvelle librairie lourde ; CSS/JS vanilla comme l'existant).

## Chantier B — Section « Pourquoi GUMBOUM »

### Emplacement

- **Page produit** : section complète, après la zone d'achat (et le chantier « modèle Flow » s'il est appliqué) et avant la composition. Elle se met à jour avec le sélecteur de formules : le bloc de la formule choisie est mis en avant, les deux autres restent visibles en cartes réduites.
- **Page d'accueil** : version courte — un bandeau de 3 cartes (une par formule) reprenant problème → réponse en une phrase chacune, avec lien vers la page produit.

### Structure de chaque bloc formule

1. **Le problème** — un moment de vie du quotidien, jamais un symptôme ni une maladie.
2. **La réponse GUMBOUM** — le rituel : 2 gummies par jour (ou le rituel propre à la formule), le goût, la simplicité.
3. **Les bienfaits** — uniquement les allégations européennes autorisées listées ci-dessous, formulées exactement comme le règlement les écrit.

### Textes à placer (à recopier tels quels)

**Beauté**
- Problème : « Cheveux ternes, peau fatiguée, ongles qui cassent : le miroir du matin le montre avant tout le monde. »
- Réponse : « La beauté vient aussi de l'intérieur. Deux gummies fruités par jour, un rituel plaisir qui s'ajoute à ta routine — sans gélule, sans contrainte. »
- Bienfaits : « La biotine contribue au maintien de cheveux normaux et d'une peau normale. Le zinc contribue au maintien d'une peau normale et d'ongles normaux. »

**Sommeil**
- Problème : « La journée est finie, mais la tête continue de tourner — et le sommeil tarde à venir. »
- Réponse : « Un gummy dans ta routine du soir, au moment où tu décroches des écrans : un rituel simple qui marque la fin de la journée. »
- Bienfait : « La mélatonine contribue à réduire le temps d'endormement. »

**Énergie**
- Problème : « Le coup de barre de 15 h, les matins où la machine met du temps à démarrer. »
- Réponse : « Le gummy du matin (ou de l'après-midi) : un coup de pouce fruité, facile à tenir jour après jour. »
- Bienfaits : « Les vitamines B contribuent à réduire la fatigue et à un métabolisme énergétique normal. »

**Bloc transversal — « Pourquoi des gummies plutôt que des gélules ? »**
« Parce qu'un rituel qu'on aime est un rituel qu'on tient. Goût fruité, texture fondante, aucun verre d'eau, aucune contrainte : le complément qui ressemble à un bonbon a bien plus de chances d'être pris tous les jours — et c'est la régularité qui compte. »

### Règles non négociables (conformité UE)

- **Aucune allégation autre que celles listées ci-dessus.** Interdits : toute promesse thérapeutique (« fini l'insomnie », « anti-anxiété », « fait pousser les cheveux »…), toute référence à la perte de poids, tout chiffre inventé, tout avis ou témoignage créé.
- Chaque allégation n'est valable que si la composition définitive de la formule la couvre (biotine + zinc pour Beauté ; mélatonine dosée pour Sommeil — l'effet est lié à 1 mg avant le coucher ; vitamines B pour Énergie). **Le signaler dans REPRISE comme « allégations à revalider sur la composition définitive ZOOMSHEAL et après déclaration Compl'Alim »** — la mention « prix et textes de démonstration, à valider avant la mise en ligne » reste affichée tant que ce n'est pas fait.
- Aucun texte légal inventé, aucune étiquette modifiée (voir `prompts/ajout-design-etiquette.md`).

## Ce qui ne change pas

- Les prix (grille 21,16 / 19,08 / 16,97 € par pot, abonnement 21,16 €/4 semaines, unique 24,90 €, sachet 19,90 €) et la mention de démonstration.
- La structure et le code de la page d'accueil repris de Cute Beauty (collection 3D, ticker, flottement) : le chantier A2 n'y ajoute que des transitions et des contrôles, pas de refonte.
- Les visuels de `assets/`.

## Livrables

- `DESIGN.md` créé à la racine du dépôt.
- Pages accueil et produit améliorées selon A2, section « Pourquoi GUMBOUM » ajoutée selon le chantier B.
- Fichier **REPRISE** mis à jour : fiche DESIGN.md créée, liste des améliorations appliquées, allégations utilisées avec le signalement de revalidation (composition définitive + Compl'Alim), résultats des contrôles accessibilité/responsive.
