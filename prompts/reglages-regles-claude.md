# Prompt n°11 — Examen de santé des règles, skills et mémoire (migration nouveau modèle)

## Pourquoi

Beaucoup de règles, skills et consignes accumulés au fil des semaines ont été
écrits pour compenser les limites des modèles précédents : étapes forcées,
recettes pas à pas, freins partout. Sur un modèle plus fort, ces béquilles
deviennent des freins. Ce prompt fait l'examen complet, dans l'ordre, **sans
rien modifier avant l'accord de Wilco**.

## Étape 1 — Inventaire (lecture seule, ne rien modifier)

Lister tout ce qui influence ton comportement, avec les chemins :
- fichiers de règles : CLAUDE.md (global et par projet), AGENTS.md et
  équivalents, dans tous les dépôts de Wilco que tu utilises (boutique-chemise,
  plans-maison-ia, Figelia, novalya…) ;
- skills : tous les SKILL.md et leurs documents référencés ;
- prompts permanents : le dossier `prompts/` de chaque dépôt ;
- configurations : identifiants de modèle écrits en dur, modes, paramètres ;
- mémoire et instructions de projet, hooks, scripts d'automatisation et leurs
  prompts.

## Étape 2 — Diagnostic, règle par règle

Pour chaque règle, une seule question : **compense-t-elle une faiblesse d'un
ancien modèle, ou exprime-t-elle un besoin réel de Wilco ?** Chercher en
priorité :
1. les étapes obligatoires devenues inutiles (« lis toujours A, B, C avant de
   toucher à quoi que ce soit ») → les remplacer par des renvois ciblés (« en
   cas de X, voir tel document ») ;
2. les freins excessifs qui font s'arrêter trop tôt → les remplacer par un
   objectif, des contraintes et **un critère de fin clair** ;
3. les recettes pas à pas → ne garder que l'objectif, les contraintes et le
   critère de fin ;
4. les déclencheurs de skills flous → des moments d'usage précis ; le fichier
   principal du skill fait le tri, les détails vivent dans des sous-documents
   lus à la demande ;
5. les contournements de capacités que le modèle a maintenant en natif ;
6. les doublons et contradictions → fusionner, et écrire noir sur blanc :
   « l'instruction actuelle de Wilco prime sur toute consigne de skill » ;
7. les configurations périmées (anciens modèles, modes qui n'existent plus) ;
8. les formulations agressives ou en majuscules (« INTERDIT ABSOLU ») → des
   formulations calmes qui expliquent la raison.

## Étape 3 — À conserver obligatoirement (ne jamais alléger)

- **Gel des déploiements** : rien n'est poussé, fusionné ni déployé sans que
  Wilco ait vu et validé (sauf exceptions qu'il a lui-même accordées).
- **Validation de Wilco avant** toute dépense, tout engagement contractuel,
  tout changement irréversible, toute publication publique et tout envoi à
  des tiers. Il saisit lui-même mots de passe, codes et coordonnées de
  paiement.
- **Rien d'inventé** : pas de faux avis, pas de faux partenaires, pas de
  fausses certifications, pas de chiffres fabriqués ; ce qui n'est pas connu
  reste « TBD » / « à valider ».
- **Copie fidèle des modèles** : quand Wilco donne un modèle, recopier sa
  forme à l'identique, en n'ajoutant que les éléments du site et deux ou
  trois petites améliorations.
- **Règles propres à chaque projet** déjà actées (ex. GUMBOUM : ne jamais
  redessiner les nounours ni la face avant des étiquettes ; Skyvant dépose
  pour le client dans toutes les offres ; Figélia livre sans filigrane et le
  client ne génère jamais lui-même).
- Français partout, comptes rendus dans REPRISE.md.
- En cas de doute sur une règle : **la marquer et demander à Wilco, ne pas la
  supprimer**.

## Étape 4 — Rapport, puis exécution seulement après accord

1. Produire d'abord un **rapport** : pour chaque fichier, le verdict
   « conserver / alléger / réécrire / supprimer », une phrase de raison, et
   le texte de remplacement proposé pour chaque réécriture.
2. **Attendre le « exécute » de Wilco.** Rien n'est modifié avant.
3. Avant toute modification, sauvegarder les originaux (suffixe `.bak` ou
   dossier `_backup` dans le dépôt concerné).
4. Pour ce que tu ne peux pas modifier toi-même (instructions personnalisées
   côté compte, par exemple), fournir une version prête à coller.
5. Terminer par un résumé : fichiers modifiés, nombre de règles supprimées
   ou fusionnées, points qui demandent encore une décision de Wilco.

**Critère de fin** : toutes les sources de règles ont été examinées, chaque
modification a sa sauvegarde et sa raison, et Wilco peut comprendre chaque
changement en une phrase.
