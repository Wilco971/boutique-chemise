# Prompt n°9 — Mettre en place les agents qui s'occupent de la boutique GUMBOUM

## Source et méthode

Ce prompt applique les **8 schémas d'agents du guide officiel d'Anthropic**
(résumés dans les cartes « Claude Agents — Agent Patterns » partagées par
Wilco le 12/12/2026 ; les 8 cartes sont archivées côté Jean) :

1. **Agent unique** — commencer ici ; la plupart des agents y restent.
2. **Chaîne de prompts** — pipeline fixe, un appel par étape, un contrôle
   entre les étapes ; si l'ordre est fixe, il va dans la procédure, pas dans
   une re-planification à chaque passage.
3. **Aiguillage** — un classeur peu coûteux envoie chaque cas vers la bonne
   procédure ; journaliser la classe pour ajuster la répartition.
4. **Parallélisation** — découper en sous-tâches indépendantes, les lancer
   ensemble, fusionner une fois ; plafonner le nombre d'agents parallèles
   pour maîtriser le budget de jetons.
5. **Orchestrateur** — un planificateur découpe un gros chantier en angles,
   un travailleur par angle dans son propre contexte, une synthèse unique ;
   les travailleurs rendent des résumés, jamais le contexte brut.
6. **Évaluateur-optimiseur** — générer, noter sur des critères explicites,
   corriger, recommencer ; condition d'arrêt et limite de tours obligatoires
   (3 tours maximum ici).
7. **Le harnais** — peu d'outils, un seul travail chacun ; contexte court
   chargé à la demande ; lectures libres, actions risquées seulement après
   accord ; crochets de sécurité avant/après chaque action.
8. **Évaluations** — un petit jeu fixe de tâches réelles avec résultats
   attendus ; journaliser chaque passage ; ne garder une modification des
   consignes que si le score monte.

**Règle d'or du guide, imposée ici : commencer par UN agent. N'ajouter un
schéma que lorsque l'agent unique ne suffit plus, et le justifier dans
REPRISE.md.**

## Contexte GUMBOUM

- Boutique statique de ce dépôt (`Wilco971/boutique-chemise`), en ligne via
  GitHub Pages : https://wilco971.github.io/boutique-chemise/
- 3 formules (Beauté, Sommeil, Énergie) + sachet Édition Limitée Arc-en-ciel.
- Grille de prix actuelle affichée (démonstration, en €) : 21,16 / 19,08 /
  16,97 € par pot selon le pack, abonnement 21,16 € / 4 semaines, achat
  unique 24,90 €, sachet 19,90 €.
- Décision de Wilco : **lancement prioritaire aux États-Unis** — version
  anglaise + prix USD en préparation (voir `prompts/version-usa-design-et-pourquoi.md`),
  grille USD provisoire à valider par Wilco.
- Packaging : voir `packaging/` et `prompts/vectoriels-packaging.md`.
- Fournisseur ZOOMSHEAL : devis et composition en attente, **aucune relance**.

## Règles de Wilco (le harnais — non négociables)

- **Gel des déploiements** : aucun agent ne pousse, ne fusionne ni ne
  déploie quoi que ce soit sans validation préalable de Wilco. Les agents
  préparent et rapportent ; Wilco décide.
- Aucune dépense, aucun envoi à des tiers, aucun compte créé.
- **Rien d'inventé** : pas de faux avis, pas de faux chiffres, pas de fausses
  certifications. Les valeurs inconnues restent « à valider ».
- **Copie fidèle des modèles** : quand Wilco donne un modèle, recopier sa
  forme à l'identique. En particulier, **ne jamais redessiner les nounours ni
  la face avant des étiquettes** : ce sont les illustrations d'origine du
  site (`assets/visuels/`).
- Tout le travail des agents est consigné dans `REPRISE.md`.

## Mise en place demandée

Créer un dossier `agents/` dans ce dépôt, contenant :

1. **`agents/CLAUDE.md` — le harnais** : consignes permanentes des agents
   GUMBOUM (les règles de Wilco ci-dessus, les sources de vérité du dépôt :
   grille de prix, textes validés, illustrations d'origine), court et chargé
   à chaque session.
2. **`agents/gardien.md` — l'agent unique (schéma 1)** : « Gardien
   GUMBOUM », responsable de la surveillance et de l'entretien courant.
   Mission type : vérifier que le site en ligne répond et que les pages
   (accueil, produit, sachet) affichent les bons prix, les bons textes et
   les bonnes illustrations ; signaler tout écart. Boucle bornée (12 étapes
   maximum), sortie structurée : état par page, écarts trouvés, actions
   proposées (jamais appliquées sans Wilco).
3. **`agents/controle-hebdo.md` — la chaîne de contrôle (schémas 2, 3, 4)** :
   procédure fixe du contrôle hebdomadaire :
   - étape 1 : relever l'état réel du site en ligne (pages, prix, images,
     liens) et le sortir en JSON ;
   - **porte de contrôle** : comparer aux sources de vérité (grille validée,
     textes validés, illustrations d'origine) — tout écart arrête la chaîne
     et part dans le rapport ;
   - étape 2 : classer chaque écart {prix, texte, image, technique, légal}
     (aiguillage) ;
   - étape 3 : rédiger le rapport d'écarts, un seul document, les contrôles
     de pages menés en parallèle puis fusionnés (parallélisation plafonnée
     à 4 agents).
4. **`agents/evaluateur.md` — l'évaluateur (schéma 6)** : grille de notation
   explicite pour tout texte ou visuel produit pour la boutique : fidélité
   au modèle fourni, aucun élément inventé, français/anglais correct selon
   la version, prix conformes à la grille, illustrations = celles d'origine.
   Note sur 5 par critère ; en dessous de 5, liste des corrections et
   régénération ; arrêt au passage ou après 3 tours.
5. **`agents/evals.md` — le jeu d'évaluations (schéma 8)** : 10 contrôles
   types avec le résultat attendu (ex. : « le prix du pack 3 pots affiché
   est 16,97 €/pot », « la page produit ne contient aucun avis client »,
   « l'image héros Beauté est celle de assets/visuels »), à faire passer
   avant et après toute modification des consignes des agents ; journal des
   passages dans `agents/journal.md`.
6. **Orchestrateur (schéma 5) : à ne mettre en place que le jour d'un gros
   chantier** (premier candidat : le passage complet de la boutique en
   version US). Le documenter dans `agents/orchestrateur.md` sous forme de
   procédure prête à l'emploi (planificateur, un travailleur par angle :
   textes, prix, visuels, légal ; synthèse unique), sans le lancer.

## Premier passage

Après la mise en place, faire passer **une fois** le contrôle hebdomadaire
en lecture seule sur le site en ligne, faire noter le résultat par
l'évaluateur, et consigner dans `REPRISE.md` : l'architecture créée, le
résultat du premier contrôle (écarts trouvés, y compris « aucun »), le score
du jeu d'évaluations, et ce qui attend une décision de Wilco.

## Interdits

- Pousser/déployer quoi que ce soit sans validation de Wilco (gel).
- Modifier les prix, les textes ou les illustrations du site en ligne
  pendant la mise en place : le premier passage est un contrôle, pas une
  intervention.
- Inventer un avis, un chiffre, un partenaire ou une certification.
- Relancer ZOOMSHEAL ou tout autre tiers.
