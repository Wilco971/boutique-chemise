# Veille GitHub 2026-12-22 — ClipForge : une photo produit → une vidéo qui vend, open source

Relevé le 2026-12-22 via le connecteur GitHub (recherche + README et commits lus à la source : https://github.com/xixihhhh/clipforge). **Aucune installation faite** : audit de sécurité + feu vert de Wilco requis, comme pour tout outil tiers.

## Le dépôt, chiffres vérifiés à la source
- **xixihhhh/clipforge** — **1 732 étoiles**, 390 forks, 449 commits, 125 releases.
- Version actuelle : **v0.13.0** (préparée le 2026-12-18 : durcissement sécurité Next.js 16.4.6 / sharp, 5 moteurs TTS locaux, lip-sync unifié, serveur MCP `clipforge-mcp` v0.3.0 à 40 outils).
- Licence **AGPL-3.0** — auto-hébergeable (Docker, app desktop macOS/Windows/Linux), sans filigrane.
- Anciennement « daihuo-jianshou » (historique et étoiles conservés après renommage).

## Ce que ça fait
On dépose **une photo produit** → l'outil extrait les arguments de vente, écrit le script, **verrouille l'image du produit pour qu'il ne soit jamais déformé**, ajoute voix off + sous-titres + cartes prix/arguments animées + musique, et sort une vidéo prête pour **TikTok Shop / Reels / Shorts** (aussi Douyin/Kuaishou/Xiaohongshu), une **matrice de variantes A/B N×M** (accroche × voix × langue × appel à l'action) ou un **brouillon CapCut éditable**. Points saillants de la v0.13.0 : lip-sync photo→personnage qui parle (local via ComfyUI/WanGP ou cloud), 5 TTS locaux gratuits (dont Qwen3-TTS et Kokoro), montage calé sur le rythme en pur FFmpeg à 0 €, « critique visuelle » qui corrige les défauts de mise en page, garde-fou budget (dry-run avec plafond avant toute génération payante), accès agent par MCP sans cloner le dépôt.

## Usage concret chez Wilco
- **CurveSonnet** : le « produit verrouillé, jamais déformé » répond exactement à la règle maison (logo The Silhouette et nounours GUMBOUM jamais redessinés) — générer les vidéos produits des bodys depuis les vraies photos fournisseurs, variantes A/B pour TikTok Shop FR/UE.
- **GUMBOUM / Maison Tonkin** : production de masse de courtes vidéos produits à 0 € en mode local (stock gratuit + TTS local + FFmpeg), avant tout appel à un modèle vidéo payant.
- **Figélia** : le lip-sync photo→avatar parlant et les TTS locaux sont une piste de secours/complément à la chaîne actuelle (Runware bloqué, Higgsfield non payé) — à comparer sur un même brief.

## Vigilances (audit avant tout usage)
- **AGPL-3.0** : usage interne d'un outil auto-hébergé = OK ; intégration dans un produit fermé distribué = analyse juridique requise.
- Pensé d'abord pour le marché chinois : étiquetage AIGC norme CN et scan de termes publicitaires interdits CN activés par défaut — à reconfigurer pour FR/UE/US, interface CN/EN (pas de FR).
- Le badge d'installation passe par **skills.sh** : la veille IA du 22/12 a relevé l'affaire JFrog « LeaderboardCoup » (milliers de fausses skills sur skills.sh) — **ne rien installer via skills.sh** ; si test il y a, partir du dépôt GitHub officiel, code audité, environnement isolé.
- Les modèles vidéo cloud restent payants au fournisseur choisi ; seul le pipeline local est à 0 €.
