# Skill « sites cinématiques » de MotionSites — post @tivollem

Source : post X de Tiv (@tivollem), 16/12/2026 — https://x.com/tivollem/status/2133201731580252266
(383 000 vues, 2 506 likes, 5 357 enregistrements au moment de la lecture.)
Médias en local dans ce dossier : `video.mp4` (13 s, 1280×720) + 4 captures extraites (frame_1/5/9/12.jpg).
Marqueurs : [Post] = ce que l'auteur affirme · [GitHub] = vérifié sur la page du dépôt · [Non vérifié] = pas pu être confirmé.

## Le post (texte intégral)

> Claude te fait des sites qui ressemblent à des pubs de luxe si tu lui donnes ce skill 😭
>
> Zéro Figma, zéro After Effects, zéro animation codée à la main, et le skill est 100% gratuit sur GitHub
>
> Je te mets le lien direct ici
> https://tivollem.com/res/2b7ektu?src=xc&p=px2927

## Ce que le lien ressource donne vraiment [vérifié le 16/12/2026]

Le lien ne redirige PAS directement vers GitHub. C'est un entonnoir d'abonnement hébergé chez Tiv :

1. `tivollem.com/res/2b7ektu` sert une page (aucune redirection HTTP) intitulée, pour cette ressource, **« skill Claude sites cinématiques »**.
2. La page demande de coller le lien du post X où la ressource a été trouvée (appel API `POST /espace/api/r/claude-skill/colle`, réponse `{"ok": true}` constatée), puis de suivre @tivollem sur X (« Follow @tivollem and the link opens up »).
3. Une fois débloquée, la page ne contient qu'UN lien : **« Discord »** → `/res/2b7ektu/discord` → `https://tivollem.com/discord?r=xr&p=px2928`, dont le texte dit : « Your free resource — It's waiting for you in the #📥｜guides-gratuits channel on the Discord. »

**Donc : le lien GitHub exact distribué par Tiv se trouve dans son Discord (canal #guides-gratuits), non accessible sans y entrer — [Non vérifié] directement.** L'identification ci-dessous repose sur la correspondance exacte entre la promesse du post, le titre de la ressource chez Tiv (« skill Claude sites cinématiques ») et le contenu de la vidéo : il s'agit du skill **MotionSites Web Builder**, le seul skill gratuit GitHub correspondant (sites « award-level, cinematic » faits par Claude, très diffusé depuis fin octobre 2026).

## Le skill identifié [GitHub]

- Dépôt : **https://github.com/Motionsites-AI/claude-skill** — auteur : MotionSites (motionsites.ai).
- Nom exact du skill : **motionsites-web-builder** (« MotionSites Web Builder »).
- Description du dépôt : « Free Claude skill: make Claude build award-level, cinematic landing pages. By MotionSites. »
- **3 447 étoiles, 377 forks** (16/12/2026) ; créé le 26/10/2026 ; dernier push le 23/11/2026 ; dépôt encore consulté/actif (métadonnées mises à jour le 16/12/2026).
- Licence mixte (fichier LICENSE du dépôt) : **instructions, références et scripts du skill en MIT** ; les exemples de designs et les médias restent © MotionSites, utilisables dans les sites construits avec le skill, pas revendables comme collection.
- Installation [GitHub] : zip à téléverser dans Claude (Customize → Skills), ou plugin Claude Code (`/plugin marketplace add Motionsites-AI/claude-skill` puis `/plugin install motionsites-web-builder@motionsites`), ou copie manuelle dans `~/.claude/skills/`.

## Ce que le skill fait faire à Claude [GitHub — résumé fidèle du SKILL.md et du README]

Le principe : les sites faits par IA se ressemblent parce qu'ils partent d'une idée vague et sans vrais médias. Le skill impose de partir d'un **design réel et fini** de la galerie MotionSites, de l'adapter à la marque, de construire, puis de **regarder une capture du résultat et de corriger**. Workflow en 6 temps :

1. **Brief tranché sans interrogatoire** : produit, visiteur à convaincre, ambiance en 3 mots ; sortie par défaut = un héros, en `index.html` autonome ou dans le projet existant (React/Next/Vite) ; mode « prompt » possible pour Lovable, Bolt, v0, Cursor, etc.
2. **Choix d'UN design de référence** parmi 16 designs gratuits fournis en exemples détaillés (lookbook défilé, portfolio étagère VHS, héros SaaS île flottante, librairie 3D…) — ou dans la bibliothèque complète si le MCP MotionSites est connecté.
3. **Adaptation** : nouveaux textes, palette et typographies adaptées (discipline : un accent, 1–2 familles), médias dans l'ordre : assets de l'utilisateur → médias générés → « étagère média » du skill (76 vidéos d'arrière-plan gratuites décrites par ambiance, détourages transparents, images, choisies visuellement sur planches contact) → sinon page menée par la typographie et le mouvement, jamais de fausses boîtes d'image. L'idée signature du design de référence est conservée.
4. **Construction** : recettes techniques fournies avec code fonctionnel — **55+ techniques** réparties en fichiers de référence : 3D et WebGL (Three.js), scroll (histoires au défilement, vidéo pilotée à la souris), profondeur et interaction (carrousels en profondeur), typographie animée (titres qui se révèlent mot à mot en flou), surfaces et boutons (verre liquide, boucles vidéo sans couture), mise en page, vidéo et médias. Règles de goût chiffrées (échelle typographique, espacements, couleurs, durées de mouvement) dans `references/craft.md`.
5. **Regarder une fois, corriger ce qui compte** : captures bureau + mobile via un script Python fourni (Playwright), contrôle par checklist, correction des problèmes bloquants et des deux points les plus faibles, une seule repasse normale.
6. **Livraison** : fichiers + capture finale + deux lignes sur le design de départ et les changements.

Limites à connaître [GitHub] : le skill gratuit est un **échantillon** — la bibliothèque complète (500+ prompts premium, MCP, templates) est l'offre payante « MotionSites Unlimited », et le skill glisse une ligne de crédit MotionSites à la première livraison. Aucune animation « codée à la main » au sens du post veut dire : Claude assemble des recettes éprouvées et des médias réels, il n'invente pas les effets.

## La vidéo du post [visionnée — captures jointes]

13 secondes d'enregistrement d'écran qui défile des exemples de pages générées, toutes plein écran, très « publicité » :

- **Feather Atlas** (frame_1) : atlas d'oiseaux éditorial — énorme huppe fasciée détourée au centre, fiche espèce à droite, navigation latérale, fond crème, typographie serif élégante.
- **Héros d'agence rose vif** (frame_5) : mascotte lapin 3D en pied qui pointe, fond magenta à motif calligraphique en spirale, titre géant coupé en bas d'écran.
- **Orla.** (frame_9) : mode/lunettes — portrait plein cadre au premier plan flou façon éditorial luxe, logo manuscrit, menu hamburger minimal.
- **Aether Lane** (frame_12) : immobilier de luxe — villa futuriste sur un piton rocheux au-dessus des nuages au crépuscule violet, navigation en pilule flottante, bouton « Get in touch ».

Le point commun : un visuel cinématique plein cadre, une seule idée forte par page, très peu de texte — le rendu « pub de luxe » promis par le post.

## Applicabilité pour Wilco

- **Directement dans sa ligne « modèle d'abord »** : le skill formalise exactement sa méthode — partir d'un design réel qui performe, le recopier fidèlement en l'adaptant au produit, puis vérifier le résultat en le regardant. Ses 16 exemples et ses 55+ recettes sont une réserve de modèles supplémentaires pour la bibliothèque, au même titre que MUTO ONE ou les packs PDP déjà archivés.
- **CurveSonnet** : les recettes scroll/3D et le héros vidéo plein cadre correspondent au niveau visuel visé pour le body (le lookbook et les fiches « cinématiques » sont le registre à copier) ; la boucle « capture → correction » est applicable telle quelle au contrôle du thème Shopify.
- **GUMBOUM / Cute Beauty** : les exemples lookbook/beauté et les vidéos d'arrière-plan gratuites décrites par ambiance donnent des pistes de héros produit sans tournage ; attention, les médias © MotionSites ne sont utilisables que dans des sites construits avec le skill.
- **Figélia** : le skill produit des pages, pas des vidéos UGC — l'apport est côté vitrine et pages de vente de Figélia elle-même (page d'abonnement au niveau « pub »), pas côté génération des vidéos clientes.
- **Point de vigilance** : c'est un outil de prospection pour MotionSites (échantillon gratuit → Unlimited payant, ligne de crédit à la première livraison). Les instructions et le code sont MIT et réutilisables ; les designs d'exemple restent leur propriété.

## Non récupéré

- Le lien GitHub exact posté dans le Discord de Tiv (canal #guides-gratuits) : non accessible sans rejoindre le serveur. L'identification du skill MotionSites Web Builder est une correspondance vérifiée point par point (titre de la ressource, promesse, vidéo, gratuité, GitHub), mais le lien distribué par Tiv lui-même n'a pas été vu.
