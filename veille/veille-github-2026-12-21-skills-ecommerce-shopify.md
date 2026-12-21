# Veille GitHub 2026-12-21 — Deux collections de skills e-commerce / Shopify pour agents

Relevées le 2026-12-21 via le connecteur GitHub (recherche `shopify ai agent`, triés par étoiles, README lus à la source). Aucune installation faite : audit de sécurité + feu vert de Wilco requis, comme pour tout outil tiers.

## 1. nexscope-ai/eCommerce-Skills — skills e-commerce gratuits, texte seul
- Dépôt : https://github.com/nexscope-ai/eCommerce-Skills — **1 779 étoiles**, mis à jour le 2026-12-21 (actif aujourd'hui même).
- Ce que c'est : une collection de skills au format SKILL.md pour vendeurs Amazon, Shopify, eBay, Etsy, TikTok Shop et Walmart. Compatibles Claude Code, Codex, Cursor, Windsurf et tout agent qui lit le format Skills.
- Point clé du README : « plain-text instruction files… No binaries, no API keys, no setup friction — just markdown ». Des fichiers d'instructions en texte seul : surface d'audit simple, rien d'exécutable à ce stade de la lecture.
- Skills vedettes citées : **E-Commerce Growth Strategy** (diagnostic unit economics CAC/LTV/AOV + feuille de route 90 jours), **Cross-Border E-Commerce** (scoring de 15+ marchés, conformité TVA/IOSS, logistique et localisation), **Marketing Strategy Builder** (pub, SEO, e-mail/SMS, contenu, influence).
- Usage concret chez Wilco : CurveSonnet (vente cross-border US depuis la France, TikTok Shop FR/UE), GUMBOUM (US d'abord), Maison Tonkin — les trois skills vedettes correspondent à des questions ouvertes (stratégie de croissance, conformité TVA/IOSS des ventes UE, plan marketing). À auditer fichier par fichier avant tout usage ; l'éditeur (Nexscope) vend par ailleurs ses propres outils MCP/API — rester sur la partie gratuite et open source, aucune dépense.

## 2. 40RTY-ai/shopify-admin-skills — 116 skills d'exploitation de boutique Shopify
- Dépôt : https://github.com/40RTY-ai/shopify-admin-skills — **210 étoiles**, licence **MIT**, dernier push relevé le 2026-12-15.
- Ce que c'est : 116 skills en 11 catégories + 21 routines planifiées pour opérer une boutique Shopify : surveillance stock, fraude, fulfillment, finance, santé client.
- Catégories directement utiles à CurveSonnet : **Conversion** (cross-sell, frequently-bought-together, ROI des codes promo, enquêtes post-achat), **Merchandising** (prix, prévision de demande, performance par variante, COGS), **Agentic** (préparation aux agents acheteurs : JSON-LD produit, GTIN, alt-text, llms.txt, schéma Organization), **Finance** (profit, réconciliation des payouts, AOV), **Returns** (analyse des motifs de retour — sujet direct de la garantie « 30-Day Perfect-Fit Promise »).
- Installation annoncée : `npx skills add 40RTY-ai/shopify-admin-skills` ou marketplace Claude Code. **Ne pas installer sans audit** : ces skills sont pensés pour agir sur une boutique réelle (commandes, remboursements, prix) — audit de sécurité complet et périmètre lecture seule à définir d'abord, boutique CurveSonnet toujours fermée au public.

## Écartés au même passage
- feichanggege/ecommerce-visual-copywriting-skill (1 827 étoiles, actif le 2026-12-21) : SOP de visuels produits e-commerce en chinois, pensé pour le marché CN — intéressant pour les visuels 1688/Dongguan, mais barrière de langue et périmètre flou ; gardé en simple repère, pas de fiche dédiée.
- Recherches sans résultat exploitable ce jour (requêtes GitHub poussées après le 01/12, seuils d'étoiles relevés) : avatar/UGC vidéo IA, signature électronique + facturation, plans de maison 3D, éducation financière. Un seul résultat transport : motis-project/motis (659 étoiles, routage multimodal + tuiles de carte, poussé le 2026-12-20) — repère pour Vialtique, pas d'action.
