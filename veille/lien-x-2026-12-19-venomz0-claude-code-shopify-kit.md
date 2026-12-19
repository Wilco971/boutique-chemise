# Lien X — @Venomz0_ : kit Claude Code gratuit pour boutiques Shopify (partagé par Wilco le 19/12/2026)

- Post (en espagnol, 18/12/2026) : « Claude Code a maintenant un kit GRATUIT pour monter des boutiques Shopify — 12 skills et 6 agents prêts, thèmes, boutiques headless et apps, licence MIT, open source. Les boutiques en ligne se voient maintenant en 3D. » Vidéo d'une boutique 3D jointe ; dépôt annoncé « en dessous » (dans ses réponses, non récupérable via l'API publique).
- Lien : https://x.com/Venomz0_/status/2134051176005894415

## Vérification de Jean (19/12)
- Le dépôt exact lié par @Venomz0_ n'a pas pu être confirmé (lien dans les réponses du post). En revanche, l'outil officiel qui correspond à la description existe et est documenté par plusieurs sources : **Shopify AI Toolkit** (github.com/Shopify/shopify-ai-toolkit), publié par Shopify le 9 avril 2026, gratuit, licence MIT. Il donne à Claude Code (et Codex, Cursor, Gemini CLI) des skills Shopify — Liquid/thèmes, Admin GraphQL, Hydrogen (headless), Functions, Polaris — plus le Dev MCP : recherche dans la documentation officielle et VALIDATION du code généré contre les schémas réels (boucle search → validate, 3 essais max).
- Installation documentée : plugin Claude Code (`/plugin marketplace add Shopify/shopify-ai-toolkit`) ou skills à la carte (`npx skills add Shopify/shopify-ai-toolkit`).
- Vigilance relevée par les retours d'expérience : le skill d'exécution peut modifier une boutique réelle (`shopify store execute --allow-mutations`) → à n'utiliser que sur des thèmes de développement, jamais en direct sur le thème publié ; la télémétrie des scripts se désactive (fichier opt-out).

## Ce que ça vaut pour Wilco
- Direct pour CurveSonnet : Claude construit le site Shopify 3D ; ce toolkit officiel lui donnerait la doc Shopify à jour + la validation automatique du Liquid/GraphQL, donc moins d'erreurs de thème à corriger au QC.
- À rapprocher du chantier « skills tiers » en attente de décision de Wilco (audit avant installation, rien installé à ce jour). Celui-ci a un atout : éditeur officiel Shopify, licence MIT.
