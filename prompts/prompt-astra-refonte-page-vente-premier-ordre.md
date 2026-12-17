# Prompt ChatGPT Astra — Refonte de la page de vente Premier Ordre (copie d'un modèle qui marche)

## Mission

Refaire entièrement la page de vente du **Pack Fiches ETF — Premier Ordre** (premierordre.fr) en **recopiant fidèlement la structure et les mécanismes d'une page de vente de formation bourse française qui vend déjà**, puis en l'adaptant à Premier Ordre. La version actuelle, construite sans modèle, n'inspire pas confiance : elle est remplacée.

## Le modèle à copier (à étudier en premier, section par section)

La page du programme **« La Bourse Démocratisée » de S'investir (Matthieu Louvet)** et, en complément, les pages de vente d'**Épargnant 3.0** (livres/formations) :

- Hero : promesse claire en une phrase, sous-titre qui parle au débutant, visuel produit, prix et CTA visibles sans scroller, éléments de réassurance collés au bouton.
- Preuve d'autorité : qui parle, pourquoi l'écouter (parcours, chiffres vérifiables uniquement).
- Le problème du débutant raconté avant le produit (agitation du problème, coût de l'inaction).
- Présentation du produit comme un objet premium : couverture en valeur (AUCUNE page intérieure montrée, ni lisible ni floutée), sommaire détaillé, ce que chaque fiche contient.
- Empilement de l'offre (valeur perçue de chaque élément, prix barré quand il est réel).
- Garantie et réassurance près de chaque CTA.
- Témoignages : emplacements prévus mais **VIDES ou absents** — aucun avis inventé, aucun compteur, aucune note fabriquée.
- FAQ qui lève les objections une par une.
- Prix public dès le départ (c'est notre amélioration assumée face au prix caché des concurrents) : **19 €** le pack, paiement unique.

## Les faits Premier Ordre à intégrer (rien d'autre, rien d'inventé)

- Produit : **Pack Fiches ETF — 12 ETF passés au crible, PDF de 27 pages**, livré par e-mail après paiement. Prix **19 €**, lien de paiement : https://buy.stripe.com/28EfZi4zF3oB1Dm1ST8N203
- Les 12 fiches et leurs notes (grille publique, sources justETF et émetteurs) : ESE 15,8/20 (FR0011550185), C50 15,8/20 (FR0007054358), CW8 15,3/20 (LU1681043599), VHYL 18,5/20 (IE00B8GKDB10), PLEM 10,8/20 (FR0011440478), NPEA « à surveiller » (IE0007W9DKR4), PSP5 15,7/20 (FR0011871128), SPEA « à surveiller » (IE000DQLYVB9), PUST 14,0/20 (FR0011871110), ETZ 16,7/20 (FR0011550193), PTPXE 14,3/20 (FR0013411980), SEL 13,5/20 (LU1812092168).
- Chaque fiche contient : fiche d'identité, top 10 des positions, répartition géographique, répartition sectorielle, performances, note détaillée critère par critère, avis avec forces et limites.
- Accompagnement : session individuelle 90 min **99 €** ; pack accompagnement **149 €** (session + 30 jours de questions-réponses + appel de contrôle 30 min). Demande par e-mail : premierordre.france@gmail.com.
- Vendeur : entreprise individuelle Wilco François, SIRET 843 539 115 00033, 24 rue de Champagne, 29200 Brest.
- Mention obligatoire, visible dans le pied de page et la FAQ : « Contenu éducatif. Ceci n'est pas un conseil en investissement. Investir comporte un risque de perte en capital. Les performances passées ne préjugent pas des performances futures. »
- Charte visuelle : bleu nuit → violet (celle des carrousels Premier Ordre), typographie massive, icônes Lucide (jamais d'emoji en icône), niveau de finition premium, mobile d'abord.
- Pied de page : modèle standard de Wilco (bloc marque + confiance, colonnes de liens, CTA, colonne légal avec mentions complètes, « Paiement sécurisé par Stripe » + cartes, barre ©).

## Règles non négociables

- **Copier la forme du modèle, pas ses textes** : structure, ordre des sections, mécanismes de confiance et de vente = ceux du modèle ; les mots sont ceux de Premier Ordre.
- **Aucun élément inventé** : pas de faux avis, pas de faux chiffres de ventes, pas de fausse garantie (si une garantie est affichée, elle doit correspondre à une politique réelle : remboursement sous 14 jours conformément au droit de rétractation, formulée exactement), pas de compte à rebours permanent.
- **Le produit ne se montre que par sa couverture** : jamais de page intérieure du PDF.
- Page HTML statique unique, autonome, prête à remplacer l'index.html actuel du dépôt Wilco971/premier-ordre. Travail en branche + PR, **sans fusionner et sans rien publier** : Wilco valide l'aperçu avant mise en ligne.
- Livrable : le fichier HTML complet + une note courte listant, section par section, de quel élément du modèle chaque section est copiée.
