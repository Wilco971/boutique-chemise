# Prompt pour Claude — Mes Heures : mise à jour au niveau de l'application CADRAN de @profpicsou
Préparé par Jean le 19/12/2026, à la demande de Wilco. À coller à Claude tel quel.
Ce prompt MET À JOUR et complète le prompt du 17/12/2026 (`prompt-claude-application-mes-heures.txt`) et son complément du 18/12/2026. En cas de contradiction, ce prompt-ci prime pour la partie « modèle à recopier » ; tout le reste du prompt du 17/12 (règles métier, données, calculs, phases, critères d'acceptation) reste en vigueur intégralement.

---

## Documents de référence (à lire avant de commencer, dans cet ordre)

1. **Le code en production** : dossier `suivi-heures-paie/mes-heures/` — `index.html`, `app-core.js`, `sw.js` (cache v7), `test-calculs.js`, et les données réelles de Wilco chargées dans l'application. C'est ton point de départ, pas l'aperçu design non déployé.
2. **La spec et les images du modèle** : `suivi-heures-paie/modele-profpicsou/recopie-cadran-spec.md` et le dossier `suivi-heures-paie/modele-profpicsou/frames/` (images de la vidéo du modèle, écran par écran).
3. **Les prompts précédents** : `suivi-heures-paie/prompt-claude-application-mes-heures.txt` (17/12/2026) et son complément du 18/12/2026 — leurs règles restent en vigueur : §B (règles métier non négociables), §D (règles de calcul), §E (format d'import du planning), §I (critères d'acceptation).

---

Claude, tu mets à jour l'application **« Mes Heures »** de Wilco (suivi des heures et de la paie d'un conducteur de bus intérimaire chez Ilévia). Objectif de cette mise à jour : amener Mes Heures **au même niveau de complétude et de finition que l'application terminée de notre modèle**, en recopiant ce modèle fidèlement — pas en t'en inspirant vaguement.

## 1. Le modèle à recopier : « CADRAN » de @profpicsou

Le modèle est l'application **CADRAN** de @profpicsou (suivi d'heures et de paie pour intérimaires et salariés), une application **terminée** et montrée en vidéo :
- Post texte du 16/12/2026 : https://x.com/profpicsou/status/2133108194973028418
- Vidéo de démonstration du 17/12/2026 (45 s) : https://x.com/profpicsou/status/2133642935023308858

La spécification complète, écran par écran, a déjà été extraite de sa vidéo image par image par Jean : **`recopie-cadran-spec.md`** (dossier `modele-profpicsou/`, avec les images de la vidéo). **Lis cette spécification en entier avant de commencer, et traite-la comme le cahier des charges visuel et fonctionnel de cette mise à jour.** Quand un détail n'est pas dans la spécification, regarde la vidéo.

## 2. Ce que tu recopies, élément par élément

Reprends de CADRAN, en les transposant à Mes Heures :

1. **Écran principal** : grand anneau de progression de la journée, chronomètre géant **en temps réel** du service en cours (« En cours »), objectif du jour affiché sous le chrono, pastille mission/employeur, gros bouton Pause, et les **3 cartes : Travaillé · Pauses · Gagné estimé** — le gagné s'actualise en direct pendant le service.
2. **Vue Paie du mois complète** : sélecteur de mois ; « Net à payer estimé » en montant énorme avec badge **« Estimation »** ; détail « pour X h de travail · dont Y h sup. » ; et les **3 onglets Journalier** (graphique en barres du gagné par jour, jour sélectionné détaillé) / **Cumulé** / **Objectif** (grand anneau de progression vers un objectif mensuel en euros, réglable par boutons − / +).
3. **Les deux widgets natifs** : « Aujourd'hui » (heures du jour, gagné, barre de progression) et « Mois » (net estimé, % de l'objectif, mini-graphique en barres).
4. **Live Activity / Dynamic Island** pendant un service en cours : le chrono vit hors de l'application.
5. **Le niveau de finition du modèle, partout** : chez CADRAN, tout est cohérent — un seul langage visuel (le même anneau, les mêmes cartes, la même typographie massive, un seul accent couleur), du chrono au widget en passant par la vue Paie. Applique la même discipline : chaque écran de Mes Heures doit sembler sortir de la même main. Aucun écran « à part », aucun style improvisé.

## 3. Ce qui reste propre à Mes Heures (nos avantages, à conserver absolument)

- L'interface actuelle de Mes Heures (thème sombre « fitness », 5 onglets Pointage / Historique / Paie / Missions / Réglages) reste la base : tu intègres les écrans du modèle **dans** cette interface, tu ne la remplaces pas par celle de CADRAN. On copie le modèle, pas sa marque : ni le nom CADRAN, ni son logo, ni son identité.
- Les services viennent du **planning Ilévia importé automatiquement** (format JSON du §E du prompt du 17/12, fourni par Jean chaque jour) — chez le modèle, tout est pointé à la main ; chez nous, le planning est la source, le pointage confirme.
- **Services coupés** en deux segments avec reprise (et alertes 1 h avant la prise et 1 h avant chaque reprise).
- Les **taux réels de Wilco** : 14,31 €/h ; dimanche 18,60 €/h ; heures supplémentaires +25 % / +50 % au-delà de 35 h hebdomadaires ; pause de 20 minutes non payée après 6 h ; règles complètes au §D du prompt du 17/12.
- La **comparaison au bulletin de paie** avec le bloc « Heures dues » et l'alerte d'écart (absente chez le modèle — c'est notre avance, ne la perds pas).
- L'accès **partagé avec Célia** : elle voit tout, sans restriction.
- Règles métier non négociables du prompt du 17/12 (§B) : jamais d'heure inventée ; un jour sans horaire publié s'affiche « Horaire non publié », **jamais « Repos »** ; aucun montant inventé ; chaque journée affiche sa source et sa date de lecture.

## 4. État actuel de Mes Heures (point de départ, ne régresse pas)

- Application web (PWA) en production sur le VPS de Wilco, base de code dans `mes-heures/` (`index.html`, `app-core.js`, `sw.js` — cache v7 depuis le 19/12/2026), données réelles de Wilco chargées (mission Ilévia depuis le 03/11/2026, bulletin de novembre 2026 figé, écart « heures dues » de 11 h 02 suivi).
- Le widget « Cadran du jour » (anneau temps réel, gagné estimé, Paie Journalier / Cumulé / Objectif) a été construit le 18/12/2026 : pars de l'existant, vérifie ce qui est déjà là avant de reconstruire.
- Un aperçu design (82 Ko) existe mais n'est **pas** déployé car il ne charge pas `app-core.js` : ne pars pas de cet aperçu, pars du code en production.
- Les 23 contrôles de calcul automatisés existants (`test-calculs.js`) doivent rester verts après ta mise à jour.

## 5. Livrable et façon de travailler

1. Commence par un **état des lieux écrit** : pour chaque élément du §2, dis ce qui existe déjà dans Mes Heures, ce qui manque, ce qui est à corriger — en te basant sur le code réel, pas sur des suppositions.
2. Réalise la mise à jour élément par élément, dans l'ordre du §2.
3. À la fin : **vérifie chaque critère** — les critères d'acceptation du §I du prompt du 17/12, plus ceux-ci :
   - [ ] Pendant un service en cours, l'écran principal affiche l'anneau de la journée, le chrono temps réel et les 3 cartes, avec le Gagné estimé qui augmente en direct.
   - [ ] La vue Paie affiche le net estimé du mois avec le badge « Estimation », le détail des heures supplémentaires, et les 3 onglets Journalier / Cumulé / Objectif fonctionnels, l'objectif étant réglable.
   - [ ] Les deux widgets affichent les vraies données du jour et du mois sans ouvrir l'application.
   - [ ] Les chiffres de référence restent exacts (semaine 51 : 39 h 35 ; jeudi 17/12 : M15 · Ligne 18, 13:24–20:02, brut 94,92 € ; écart novembre : 11 h 02, 157,89 € / ≈ 215,19 €).
   - [ ] Captures côte à côte : chaque écran mis à jour face à l'écran correspondant du modèle (images de `modele-profpicsou/frames/`).
4. Rapporte : ce qui a été recopié, ce qui diffère encore du modèle et pourquoi, les captures, les résultats des contrôles de calcul. Ne déploie rien en production sans validation de Wilco.
