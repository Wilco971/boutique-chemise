# Prompt pour ChatGPT Astra — monter le business « Débuter en bourse » (éducation financière)

Tu montes, dans ce dépôt, l'ensemble des actifs d'un business d'éducation financière pour débutants. Travaille en **branche `formation-bourse-debutants` + pull request, sans fusionner, sans rien publier**. À la fin, livre un rapport : fichiers créés, placeholders restants, points en attente de validation.

## Le business

Un entrepreneur français (Wilco) vend de l'**éducation** et de l'**accompagnement technique** aux débutants qui veulent commencer à investir : ouvrir un PEA ou un CTO, comprendre ce qu'est un ETF, passer un premier ordre. Trois étages : contenus gratuits (carrousels), un guide payant, un accompagnement individuel en visio.

## Cadre légal — NON NÉGOCIABLE, à appliquer dans chaque livrable

- Ce business n'est **pas** du conseil en investissement : aucune recommandation personnalisée (« achetez cet ETF »), aucune promesse de rendement, aucune performance inventée, aucun faux témoignage ni faux avis.
- Les avis sur les ETF sont des **avis généraux publiés pour tous**, exactement comme les fiches fournies : notes et commentaires repris **sans modification** des fiches sources.
- Chaque livrable public (page, guide, carrousel, e-mail) porte la mention : « Contenu éducatif. Ceci n'est pas un conseil en investissement. Investir comporte un risque de perte en capital. Les performances passées ne préjugent pas des performances futures. »
- Le **nom de marque n'existe pas encore** : utilise partout le placeholder `[NOM À DÉFINIR]`. N'invente aucun nom, aucun logo texte définitif, aucun domaine.

## Références dans ce dépôt (à lire avant de produire)

- Modèle de contenu : `modeles/debuter-bourse-manu-mk/README.md` (carrousel « Débuter en Bourse » de @manu__mk : 1 question par carte, 1 chiffre héros, 9 cartes, sources AMF / Service Public, charte bleu nuit → violet). S'en inspirer pour la forme ; **ne pas copier ses textes** : produire un contenu original.
- Fiches ETF sources (les notes et données à reprendre telles quelles) : `docs/formation-bourse-debutants/fiches-etf/fiche-ese.html`, `fiche-c50.html`, `fiche-cw8.html`, `fiche-plem.html`, `fiche-npea.html` — ESE (FR0011550185), C50 (FR0007054358), CW8 (LU1681043599), PLEM (FR0011440478), NPEA (IE0007W9DKR4). **L'ISIN est affiché dans chaque contenu qui parle d'un ETF.**
- Système d'e-mails : `modeles/emails-daniel-sobowale/README.md` (un e-mail = une seule offre ; le titre EST l'offre ; un seul bouton répété haut et bas ; le code promo répété sous chaque bouton ; micro-ligne de réassurance ; urgence réelle et datée uniquement — jamais de fausse date de fin ni de compte à rebours permanent).
- Structure du business : `docs/formation-bourse-debutants/structure-service.md`.

## Livrables (dossier `formation-bourse/`)

1. **Page de vente unique** (`index.html`, statique autonome, FR, niveau design premium, charte bleu nuit/violet du modèle) : promesse et pour qui c'est fait ; ce que l'accompagnement est et n'est pas (éducation, pas conseil — bloc franc et visible) ; sommaire du guide ; présentation de l'accompagnement individuel (visio 60–90 min : ouverture du compte en direct, lecture guidée d'une fiche ETF, premier ordre passé par le client lui-même) ; prix du guide en placeholder `[PRIX GUIDE]` (non encore fixé) et prix de l'accompagnement RÉELS et validés : **session 90 minutes à 99 €** et **pack accompagnement + suivi 30 jours à 149 €**, à afficher tels quels ; boutons d'achat en placeholders de liens Stripe `[LIEN PAIEMENT GUIDE]` / `[LIEN RÉSERVATION ACCOMPAGNEMENT]` ; FAQ (dont « Est-ce un conseil en investissement ? » → non, éducation) ; mentions légales complètes ; **pied de page standard** : bloc marque (nom placeholder + positionnement + badges de confiance génériques sans fausse certification), colonnes de liens, bloc d'appel à l'action, colonne Légal, ligne « Paiement sécurisé par Stripe » + cartes, barre © + ligne légale.
2. **Le guide payant** (`guide-debuter-en-bourse.md`, Markdown complet, prêt à convertir en PDF) : « Débuter en bourse : ouvrir son PEA et passer son premier ordre » — chapitres : PEA ou CTO ; la réserve de sécurité d'abord ; la règle des 5 ans et le plafond de 150 000 € ; vérifier son courtier (regafi.fr) ; ce qu'est un ETF et comment lire sa fiche (frais, diversification, réplication) ; passer son premier ordre pas à pas (exemple chiffré fictif étiqueté comme tel) ; le risque de baisse juste après l'achat ; les versements programmés et l'effet du temps ; les erreurs de débutant ; glossaire. Ton pédagogique, exemples fictifs toujours étiquetés, sources AMF / Service Public citées, mention légale en première et dernière page.
3. **Six carrousels** (`carrousels.md`, texte carte par carte, 9 cartes chacun, format X et Instagram) : un carrousel par ETF des fiches fournies (avis général, note reprise de la fiche, ISIN, forces/faiblesses, pour qui — jamais « achetez ») + un carrousel « Débuter en Bourse » original inspiré du modèle (enveloppes, réserve, 5 ans, premier ordre, baisse, temps). Disclaimer en dernière carte de chaque carrousel.
4. **Checklist lead magnet** (`checklist-ouvrir-son-pea.md`, une page) : « Ouvrir son PEA sans erreur » — les étapes et vérifications avant le premier ordre, avec la mention légale.
5. **Séquence de lancement du guide** (`emails-lancement.md`, 3 e-mails HTML simples 600 px au système Charmette) : annonce du guide, contenu/Preuves (sommaire détaillé, extrait réel du guide), dernière chance — sans date de fin inventée : laisser `[DATE DE FIN RÉELLE]` en placeholder.

## Garde-fous de production

- Aucun chiffre inventé : les seules données chiffrées sont celles des fiches fournies, des sources AMF / Service Public, ou des exemples fictifs étiquetés « fictif ».
- Aucune fusion, aucune publication, aucun envoi : tout reste en pull request pour validation.
- Rapport final : liste des fichiers, placeholders restants (`[NOM À DÉFINIR]`, prix, liens, date), et ce qu'il manque pour lancer.
