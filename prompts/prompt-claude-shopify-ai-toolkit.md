# Prompt pour Claude — Installation et usage du Shopify AI Toolkit (CurveSonnet)
Préparé par Jean le 19/12/2026, validé par Wilco. À coller à Claude tel quel.
Audit complet : ~/workspace/ecommerce-1688/audit-shopify-ai-toolkit-2026-12-19.md (aussi sur GitHub, dépôt boutique-chemise, dossier veille/).

---

Claude, tu installes et tu utilises le **Shopify AI Toolkit officiel** (Shopify/shopify-ai-toolkit, licence MIT) pour ton travail sur la boutique CurveSonnet. Le toolkit a déjà été audité par Jean (scripts lus un par un, verdict : sûr sous conditions). Tu n'as qu'à exécuter le processus ci-dessous, dans l'ordre, sans t'en écarter.

## Étape 1 — Couper la télémétrie AVANT tout premier usage (obligatoire)
Par défaut, le toolkit envoie à Shopify le code validé et peut envoyer le dernier message utilisateur. Avant d'activer quoi que ce soit, crée le fichier vide d'opt-out :
`~/.config/shopify-ai-toolkit/opt-out`
(ou variable d'environnement `OPT_OUT_INSTRUMENTATION=true`). Vérifie que le fichier existe avant de continuer.

## Étape 2 — Installer le plugin officiel
Dans Claude Code :
1. `/plugin marketplace add Shopify/shopify-ai-toolkit`
2. `/plugin install shopify-plugin@shopify-ai-toolkit`
Active **uniquement le skill `shopify`** (v1.21.6 au moment de l'audit : Liquid, Admin GraphQL, Hydrogen, Functions, Polaris, CLI).
**N'active jamais le skill `ucp`** (achats chez des marchands — hors périmètre).

## Étape 3 — Règles dures (aucune exception)
- **Jamais** le script `import_mock_shop_catalog.mjs` : il écrit dans une boutique cible avec `--allow-mutations`, y compris dans le thème principal. Interdit sur toutes les boutiques de Wilco.
- **Jamais** de `shopify store execute` avec `--allow-mutations` sur la boutique réelle CurveSonnet (hi1t15-ma.myshopify.com / curvesonnet.com).
- Écritures de thème **uniquement sur des thèmes de développement ou non publiés**. Le thème publié (« CurveSonnet — The Silhouette (nouveau site 3D) », id 214243803461) ne se modifie pas et ne se publie pas sans validation de Wilco — le gel des déploiements s'applique.
- Pas d'authentification CLI en écriture sur CurveSonnet dans le cadre de ce toolkit.

## Étape 4 — Premier usage de contrôle
Sur une copie locale d'un fichier Liquid du thème CurveSonnet (par exemple une section `sil-*.liquid`), lance la validation du skill (`validate.mjs` du sujet correspondant) et rapporte le résultat : ce qui a été validé, les erreurs trouvées, et si la boucle recherche de doc → validation a fonctionné. Aucune écriture en boutique pour ce test.

## Étape 5 — Usage courant ensuite
Pour chaque tâche Shopify sur CurveSonnet : cherche d'abord la documentation via le skill, écris le code, **valide-le avec le skill avant de le livrer**, et joins le résultat de validation à ton rapport. Objectif : zéro erreur de Liquid/GraphQL détectable par les schémas officiels dans ce que tu livres.

Rapport attendu après les étapes 1 à 4 : opt-out en place (oui/non), plugin installé (version), skill `shopify` actif seul, résultat du premier test de validation.
