# Veille GitHub 2026-12-25 — Dépôts suivis : trois mises à jour sécurité à connaître (agent-skills 0.6.21, ClipForge 0.13.1, wshobson/agents)

Relevé le 2026-12-25 via le connecteur GitHub (releases et commits lus à la source). **Aucune installation ni mise à jour faite** : audit + feu vert de Wilco requis. Détail chiffré de tous les dépôts suivis : `suivi-github-depots.md`, passage du 2026-12-25.

## 1. addyosmani/agent-skills — nouvelle version 0.6.21 (22/12/2026, 22 h 03 UTC)
- Version précédente vue : 0.6.20 (19/12). 126 673 étoiles au relevé.
- Le point qui compte est un **correctif de sécurité dans un exemple** : l'exemple d'en-têtes de cache marquait toutes les réponses API comme publiques — un CDN pouvait servir la réponse d'un utilisateur à un autre. Corrigé en 0.6.21.
- Autres correctifs : un hook (`simplify-ignore`) qui pouvait laisser du texte parasite dans les fichiers Python/shell/LaTeX ; quatre exemples corrigés (idempotence : un paiement refusé est désormais enregistré pour qu'une relance renvoie le refus au lieu d'un 409 ; pagination avec départage par `id` ; migration de colonne) ; la skill TDD suit désormais la politique de tests du dépôt (suite complète en CI → tests ciblés en local).
- **Action** : si des exemples de ce dépôt ont été copiés dans nos projets, reprendre les versions 0.6.21 pour les en-têtes de cache, l'idempotence et la pagination. Pas d'urgence, pas d'installation globale sans audit.

## 2. xixihhhh/clipforge — nouvelle version 0.13.1 (relevée le 25/12)
- Version précédente fichée : v0.13.0 (fiche du 22/12). 1 760 étoiles au relevé. Licence AGPL-3.0 inchangée.
- Essentiel de la 0.13.1 : **gouvernance sécurité de la chaîne d'approvisionnement** — alertes Dependabot ramenées de 214 à 23 (0 critique au total, 0 critique/élevé sur les dépendances d'exécution), suppression d'une dépendance d'exécution inutile, montées de version ciblées (MCP SDK 1.32.3, Electron, Vite…) ; **durcissement des téléchargements de médias** (validation d'URL anti-SSRF : blocage des IP privées/loopback/métadonnées cloud 169.254.169.254, redirections refusées, HTTPS forcé en production) ; `clipforge-mcp` passe en v0.3.1 (40 outils) ; manifests de plugin standardisés pour Claude Code / Codex / Cursor.
- **Action** : si ClipForge est testé un jour (CurveSonnet / GUMBOUM / Figélia), partir directement de la **0.13.1**, jamais de la 0.13.0. Les vigilances de la fiche du 22/12 restent valables (AGPL, marché chinois d'abord, **ne pas installer via skills.sh**).

## 3. wshobson/agents — correctif de sécurité des hooks de gouvernance (24/12/2026)
- Commit `fix(security)` du 24/12 (#960) : les hooks de gouvernance (`protect-mcp`, signature des journaux d'audit) lançaient `npx` depuis le dossier du plugin — un faux paquet `protect-mcp` placé dans le dossier personnel ou `~/.claude` pouvait donc **remplacer le contrôle de politique**. Correctif : démarrage depuis la racine et `--ignore-scripts`.
- Même passage : les tests de ces hooks tournent désormais en CI (#963), et correctif d'alertes SLO Grafana (#962).
- **Action** : dépôt suivi, non installé chez nous — rien à mettre à jour. À retenir comme patron de vigilance pour tout hook qui lance `npx` depuis un dossier non maîtrisé (même famille de risque que l'affaire skills.sh / JFrog du 22/12).

## Et les autres dépôts suivis (résumé)
- **affaan-m/ECC** (installé dans Codex) : toujours **2.2.3**, aucune nouvelle version — commits des 23/12 = correctifs mineurs. Rien à faire.
- **msitarzewski/agency-agents** : commits des 23–24/12 = correctifs « WebMCP » d'un agent AEO (contrôles inventés remplacés). Rien d'actionnable.
- **anthropics/knowledge-work-plugins** et **anthropics/claude-quickstarts** : aucun commit depuis les 18 et 17/12.
- **Shopify/Shopify-AI-Toolkit** : aucun commit depuis le 17/12.
