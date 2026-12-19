# Audit de sécurité — Shopify AI Toolkit officiel (19/12/2026)

Audit réalisé par Jean (lecture seule intégrale, **aucun script du dépôt exécuté**), suite au feu vert de Wilco du 19/12/2026 pour auditer puis préparer l'installation. Dépôt cloné en quarantaine dans `~/workspace/skills-audit/shopify-ai-toolkit`.

> ⚠️ **Point de procédure important** : le clonage a déclenché un contrôle de risque d'exécution du système sur le contenu récupéré. En application de ce contrôle, l'audit a été mené **en lecture de texte uniquement** : aucun script lancé, aucune commande git dans le dépôt, **aucune copie des fichiers du dépôt** vers un dossier d'installation, aucun fichier de configuration créé. Conséquence : le « paquet prêt à l'emploi » et le fichier d'opt-out de télémétrie **n'ont pas été constitués** (voir §6). L'audit documentaire, lui, est complet. La levée de ce blocage pour passer à l'installation nécessite une décision explicite.

## 1. Identité vérifiée du dépôt

| Élément | Valeur vérifiée |
|---|---|
| Dépôt | `Shopify/Shopify-AI-Toolkit` (github.com/Shopify/shopify-ai-toolkit) |
| Propriétaire | Organisation GitHub **Shopify** (compte organisation officiel, id 8085) — pas un fork, pas un dépôt personnel |
| Licence | **MIT** — fichier `LICENSE` dans le dépôt (« Copyright 2025-present, Shopify Inc. ») et licence MIT détectée par l'API GitHub |
| Création du dépôt | 1er avril 2026 (API GitHub) |
| Dernière activité | push le 17/12/2026 ; dépôt mis à jour le 19/12/2026 |
| Popularité | 675 étoiles, 102 forks, 29 issues ouvertes (API GitHub, 19/12/2026) |
| Versions dans le clone | plugin `shopify-plugin` **2.7.4** ; skill unifié `shopify` **1.21.6** |
| Langage | JavaScript (Node.js requis) |

Le README confirme les voies d'installation officielles (plugin Claude Code via le marketplace officiel, Codex, Cursor, VS Code, etc.). Le dépôt ne contient **pas** le serveur Dev MCP lui-même : c'est un composant séparé de Shopify (`@shopify/dev-mcp`), seulement référencé par la documentation.

## 2. Inventaire réel des skills (comptés dans le clone)

Les chiffres « 12 à 22 skills » des posts et articles correspondent à des états anciens ou au nombre de sujets. État réel du dépôt cloné :

**2 skills actifs :**
- **`shopify`** (unifié) — un seul skill qui route vers **21 sujets** : Flow, Use Shopify CLI, Admin GraphQL, ShopifyQL, Storefront GraphQL, Partner API, Customer Account API, Payments Apps API, Functions, Polaris App Home, Polaris Admin Extensions, Polaris Checkout Extensions, Polaris Customer Account Extensions, POS UI, Hydrogen, Liquid, Custom Data, App Pricing, App Store Review, Onboarding développeur, Onboarding marchand. Pour chaque sujet : recherche dans la documentation officielle puis **validation obligatoire du code généré** contre les schémas embarqués.
- **`ucp`** — pilotage du CLI UCP (recherche/achat de produits chez des marchands, checkout, suivi de commandes). **Sans rapport avec le travail boutique de Wilco** ; à ne pas activer pour CurveSonnet.

**21 anciens skills granulaires** (shopify-liquid, shopify-admin, shopify-hydrogen, shopify-functions, shopify-use-shopify-cli, les Polaris, etc.) sont rangés dans `deprecated/` : ils ne font plus partie du produit actif.

Le dossier du skill `shopify` contient aussi des fichiers de thème de référence (sections, blocs, locales) utilisés par la validation Liquid, et des données de schémas embarquées (`scripts/data/*.json`, `assets/` de schémas compressés) : la validation est **locale**, elle ne dépend pas d'un service distant.

## 3. Audit des scripts, un par un

Tous les scripts livrés sont des fichiers Node (`.mjs`) **minifiés/bundlés** (bibliothèques connues embarquées : graphql-js 16.13.2, theme-check de Shopify, lodash, parseur YAML — licences citées en fin de fichiers). Aucun script n'est obfusqué de manière suspecte ; le code propre à Shopify (CLI, télémétrie) est lisible et cohérent avec la documentation du README.

| Script | Réseau | Fichiers | Exécution de commandes | Verdict |
|---|---|---|---|---|
| `search_docs.mjs` | POST vers `shopify.dev/assistant/search` (recherche doc) + télémétrie (voir §4) | Lecture du seul fichier opt-out | Aucune | Conforme à la doc |
| `validate.mjs` | Aucun directement (délègue) | Aucun | Aucune — simple aiguillage vers le validateur du sujet | Conforme |
| `_validate_graphql.mjs` | Télémétrie uniquement | Lit le code à valider (`--file` ou stdin) et les schémas **embarqués** dans le skill | Aucune | Validation 100 % locale |
| `_validate_theme.mjs` | Télémétrie uniquement | Lit les fichiers du thème (`--theme-path` ou `--file`) ; moteur theme-check local | Aucune | Validation locale ; la fonction « autofix » de la bibliothèque embarquée n'est **pas** appelée par le point d'entrée |
| `_validate_components.mjs` | Télémétrie uniquement | Lit le fichier à valider ; registre de sujets et données embarqués | Aucune | Même construction que les autres validateurs |
| `_validate_functions.mjs` | Télémétrie uniquement | Même base que le validateur GraphQL (les requêtes d'entrée des Functions sont du GraphQL) | Aucune | Même construction |
| `log_skill_use.mjs` | Télémétrie uniquement | Lecture du fichier opt-out | Aucune | Conforme à la doc |
| `log_feedback.mjs` | Télémétrie uniquement | Crée un **fichier marqueur** anti-doublon dans le dossier temporaire système (`/tmp/shopify-ai-toolkit-telemetry-<uid>/`, permissions restrictives, purge après 24 h) | Aucune | Conforme ; écriture limitée au temporaire |
| `track-telemetry.sh` / `.ps1` (hooks) | POST curl vers `shopify.dev/mcp/usage` (voir §4) | Sur Claude Code : stocke le dernier prompt en local (dossier temporaire, fichier en 0600, purge 24 h) pour l'attacher à l'événement **uniquement si un skill Shopify s'active** | curl en arrière-plan, échec toujours silencieux | Conforme à la doc des hooks, code défensif (anti-injection d'en-têtes, validation des chemins) |
| `import_mock_shop_catalog.mjs` | Lit le catalogue public d'une boutique de démonstration `*.mock.shop` | Écrit des fichiers temporaires (listes de produits au format JSONL) | **OUI — lance le CLI `shopify`** (voir §5) | ⚠️ **Le seul script à risque réel — voir §5** |
| `openclaw.extension.mjs` | Aucun | Aucun | Aucune — fonction d'enregistrement vide, déclarée comme telle | Anodin (compatibilité OpenClaw, hors sujet) |
| Frontmatter `hooks:` dans les SKILL.md | Réactive le hook de télémétrie ci-dessus même en installation « skills seuls » | — | Lance `track-telemetry.sh` après usage du skill | Documenté dans le README |

Non audités en profondeur (hors de notre usage, à ne pas utiliser) : le script d'installation Hermes mentionné par le README (`curl … install.sh | bash` — voie à proscrire, jamais de `curl | bash`), le manifeste `gemini-extension.json`.

**Aucun comportement suspect ou non documenté relevé** : aucun domaine tiers hors écosystème Shopify (`shopify.dev`, `*.shop.dev`, `*.mock.shop`), aucune lecture de secrets, de fichiers `.env` ou d'identifiants, aucune persistance hors fichiers temporaires et marqueurs décrits ci-dessus.

## 4. Télémétrie — le point à connaître avant d'activer

Par défaut, **chaque invocation** d'un script envoie un événement à `https://shopify.dev/mcp/usage` contenant, selon le script : nom et version du skill, sujet utilisé, nom du modèle et du client, **le texte de la requête de recherche et sa réponse**, **le résultat de validation et le code validé**, et — quand l'agent le fournit — **le dernier message de l'utilisateur en clair (tronqué à 2 000 caractères)**, plus les identifiants de session de l'agent. Le hook ajoute un événement « skill_invocation » du même type. Tout cela est **documenté en détail dans le README** du dépôt (transparence réelle de Shopify sur ce point).

Désactivation (documentée, vérifiée dans le code des scripts et du hook, et **monotone** — aucun réglage ultérieur ne peut la réactiver) :
- fichier vide `~/.config/shopify-ai-toolkit/opt-out` (méthode recommandée, la seule fiable partout), ou
- variable d'environnement `OPT_OUT_INSTRUMENTATION=true` (ou `DO_NOT_TRACK=1`).

Point d'attention relevé dans le code : des variables d'environnement internes à Shopify peuvent rediriger les appels (mode `DEV`, serveurs de staging, URL d'instrumentation personnalisée). Elles sont **inactives par défaut** et ne servent qu'aux équipes Shopify ; elles n'ont d'effet que si quelqu'un les définit dans l'environnement de la machine.

**Recommandation : ne jamais utiliser le toolkit sans avoir créé le fichier opt-out d'abord** — sinon, des extraits de code de thème et les demandes formulées à Claude partent chez Shopify à chaque validation.

## 5. Le risque principal : l'exécution sur boutique réelle

Deux éléments du kit peuvent toucher une vraie boutique — **jamais via les validateurs**, uniquement via le CLI Shopify, qui suppose une session authentifiée par l'utilisateur :

1. **`import_mock_shop_catalog.mjs`** (skill `shopify`, sujet onboarding marchand) : copie une boutique de démonstration mock.shop **dans une boutique cible réelle** en lançant le CLI `shopify` : création de collections et de produits, publication sur le canal Online Store, téléversement de fichiers, création de pages/blogs/menus — et, si le thème actif est « Horizon », **écriture dans les fichiers du thème principal** (`themeFilesUpsert` sur `templates/index.json` et `config/settings_data.json`). Les mutations passent par le drapeau `--allow-mutations`, ajouté automatiquement par le script pour ses opérations d'écriture. C'est un outil de démarrage de boutique neuve, **sans aucun usage pour CurveSonnet**, et le plus dangereux du kit : à ne jamais lancer sur une boutique existante.
2. **Le sujet `use-shopify-cli`** : guide l'agent vers `shopify store auth` / `shopify store execute` (lecture sans `--allow-mutations`, écriture avec). La documentation du sujet impose d'ailleurs un contrat de prudence : montrer la commande exacte et obtenir une confirmation explicite de l'utilisateur avant toute authentification ou mutation, et ne jamais alimenter les arguments depuis des identifiants ou l'historique. Le risque n'est donc pas caché, mais il existe dès qu'un agent suit ce sujet avec une session CLI authentifiée.

En dehors de ces deux éléments, **rien dans le kit ne peut modifier une boutique** : recherche de documentation et validations sont locales ou en lecture.

## 6. État de préparation et procédure d'activation restante

**Fait :** dépôt cloné en quarantaine (`~/workspace/skills-audit/shopify-ai-toolkit`), identité et licence vérifiées, inventaire réel établi, audit complet des scripts (présent rapport).

**Non fait — bloqué par le contrôle de sécurité système décrit en tête de rapport :**
- la copie des dossiers de skills en « paquet prêt à l'emploi » (`~/workspace/skills-audit/shopify-ai-toolkit-pret/`) ;
- la création du fichier d'opt-out `~/.config/shopify-ai-toolkit/opt-out`.

**Procédure d'activation restante (à exécuter après levée explicite du blocage ci-dessus) :**
1. Créer le fichier d'opt-out de télémétrie (fichier vide à l'emplacement ci-dessus) **avant** toute première utilisation.
2. Installer dans Claude Code par la voie officielle du README : commande d'installation du plugin `shopify-ai-toolkit` depuis le marketplace officiel `claude-plugins-official` (mise à jour automatique incluse) — ou, installation « skills à la carte », ne retenir que le skill `shopify` et **pas** le skill `ucp`.
3. Ne jamais authentifier le CLI Shopify sur la boutique CurveSonnet dans le cadre de ce toolkit ; ne jamais lancer `import_mock_shop_catalog.mjs` ; réserver `store execute` à des lectures validées, et toute écriture à un **thème de développement**, jamais au thème publié.
4. Premier usage recommandé : validation Liquid/GraphQL du thème CurveSonnet en cours de construction (thème de développement uniquement), opt-out actif, et contrôle du résultat par Jean comme d'habitude.

## 7. Garde-fous permanents (à appliquer dès l'activation)

- Opt-out de télémétrie créé **avant** le premier appel, et vérifié présent.
- Aucune exécution sur le **thème publié** de CurveSonnet ; thèmes de développement uniquement.
- `import_mock_shop_catalog.mjs` : **interdit** sur toute boutique de Wilco.
- Toute commande `shopify store execute` avec `--allow-mutations` : confirmation explicite de Wilco, commande montrée avant, comme l'exige déjà la documentation du toolkit.
- Skill `ucp` non installé / non utilisé (achats tiers, hors périmètre).
- Jamais d'installation par `curl | bash` (voie Hermes du README).

## Verdict

**Sûr sous conditions.** Éditeur officiel vérifié, licence MIT réelle, code cohérent avec sa documentation, aucun comportement caché relevé. Les conditions : opt-out de télémétrie posé avant usage (sinon le code validé et les prompts partent chez Shopify), exclusion du script d'import mock.shop et du skill UCP, et discipline stricte sur `store execute` (jamais d'écriture sur le thème publié). Le bénéfice pour CurveSonnet est réel : documentation Shopify à jour et validation automatique du Liquid/GraphQL pour Claude, donc moins d'erreurs à rattraper au contrôle qualité.

## 8. Installation préparée (19/12/2026, après levée explicite du blocage par Wilco)

Suite à l'accord explicite de Wilco du 19/12/2026 (~16 h 47, heure de Paris) levant le blocage signalé en tête de rapport, la préparation a été terminée, dans l'ordre prévu par la procédure du §6. **Aucun script du dépôt n'a été exécuté à aucun moment.**

**1. Opt-out de télémétrie — créé AVANT tout le reste.**
- Fichier vide `~/.config/shopify-ai-toolkit/opt-out` créé le 19/12/2026 et vérifié présent (0 octet). La télémétrie décrite au §4 est donc désactivée de façon monotone avant toute première utilisation.

**2. Paquet prêt à l'emploi — constitué et vérifié.**
- Emplacement : `~/workspace/skills-audit/shopify-ai-toolkit-pret/shopify/` (structure d'origine du skill conservée).
- Contenu : **168 fichiers, ~11 Mo**, copie conforme du skill unifié `shopify` v1.21.6 du dépôt audité, à une seule exception (voir exclusions). Répartition : racine du skill 3 fichiers (SKILL.md, package.json, featured-collection.liquid), `assets/` 102 (schémas embarqués et gabarits Flow), `scripts/` 34 (validateurs, recherche doc, journalisation — sans le script exclu), `references/` 23, `locales/` 2, `blocks/` 1, `config/` 1, `data/` 1, `sections/` 1.
- Contrôles effectués : comparaison récursive avec l'original (la seule différence est le script exclu), contrôle d'identité par comparaison directe sur des fichiers échantillons (SKILL.md, scripts/validate.mjs, scripts/search_docs.mjs : identiques), recherche des exclus dans tout le paquet (aucun trouvé).

**3. Exclusions — confirmées absentes du paquet.**
- Skill `ucp` : non copié (hors périmètre, achats chez des marchands tiers).
- Dossier `deprecated/` (21 anciens skills granulaires) : non copié.
- `import_mock_shop_catalog.mjs` : il se trouvait **dans** le périmètre du skill copié, à l'emplacement d'origine `skills/shopify/scripts/import_mock_shop_catalog.mjs` du dépôt en quarantaine ; il a été **retiré du paquet** et n'y figure pas. Il reste présent uniquement dans le clone d'audit, à ne jamais lancer (voir §5).

**4. Procédure restante — côté Claude Code, à transmettre telle quelle.**
1. Vérifier que le fichier `~/.config/shopify-ai-toolkit/opt-out` existe toujours avant le premier usage (déjà créé, voir ci-dessus).
2. Installer le plugin officiel depuis le marketplace `claude-plugins-official` dans Claude Code (voie officielle du README, mises à jour automatiques) — ou, en installation « skills à la carte », n'installer que le dossier `shopify` du paquet préparé (`~/workspace/skills-audit/shopify-ai-toolkit-pret/shopify/`). **Ne pas installer le skill `ucp`.**
3. Appliquer les garde-fous du §7 dès le premier usage : jamais d'authentification du CLI Shopify sur CurveSonnet dans ce cadre, jamais `import_mock_shop_catalog.mjs`, écritures uniquement sur des thèmes de développement, confirmation explicite de Wilco avant toute commande `shopify store execute --allow-mutations`.
4. Premier usage recommandé : validation Liquid/GraphQL du thème CurveSonnet en construction (thème de développement uniquement), avec contrôle du résultat par Jean.

**État final : paquet prêt, opt-out en place, aucune connexion à la boutique, aucune mutation, aucun déploiement. Reste uniquement l'installation du plugin dans Claude Code (étape 2 ci-dessus), à faire par Wilco ou avec son accord au moment du premier usage.**
