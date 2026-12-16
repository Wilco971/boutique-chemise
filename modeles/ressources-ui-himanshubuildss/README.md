# Ressources UI/UX « scroll » — post de @himanshubuildss

- **Post** : https://x.com/himanshubuildss/status/2133030366193840469
- **Auteur** : Himanshu Hingorani (@himanshubuildss)
- **Date du post** : 16 décembre 2026 (02:44 UTC)
- **Engagement relevé au 16/12/2026** : 60 likes, 6 retweets, 2 322 vues
- **Médias en local** : `video.mp4` (22 s, 1332×792) + `frame-1.jpg`, `frame-2.jpg`, `frame-3.jpg` (extraites à 2 s, 8 s et 15 s)
- **Archivé le** : 16 décembre 2026

## Texte intégral du post

> UI/UX designers, thank me later.
>
> http://scrolltide.co — 600+ Design inspiration library packed with premium designs and prompts.
>
> http://scrolltide.co/components — Animated UI components with prompts and full source code.
>
> http://scrolltide.co/shaders — 270+ animated shader backgrounds for stunning hero sections.
>
> http://snapblocks.site — UI blocks and scroll animation inspiration.
>
> http://github.com/scrolltide/ai-studio-skill — The free Claude skill behind these sites. Open source.
>
> http://inspora.design — Curated website design inspiration for your next project.
>
> http://cta.gallery — CTA inspiration for your next project.
>
> Save this for your next build. 🔖

## La vidéo du post [Vidéo]

Montage en écran partagé 2×2 de quatre sites interactifs en cours d'utilisation, qui défilent et réagissent en direct :

- **DYENN** (en haut à gauche) : site d'une crème « Cornish Clotted Cream » — film piloté par le scroll, puis section « SCALDED SLOW » avec un stepper 1-2-3 et un « scald clock 12/12H ».
- **Otis** (en haut à droite) : portfolio « HEY I'M OTIS » avec un visage cartoon WebGL qui change d'expression d'une image à l'autre (visage étiré, grimaces, langue tirée) — c'est l'un des 9 builds gratuits du skill Scrolltide (voir plus bas).
- **Kage** (en bas à gauche) : héros de studio sombre et rouge, « The Studio That Moves Before You See It », personnage masqué, compteurs 140+ / 12 / 48h.
- **Platen** (en bas à droite) : application d'écriture « Write like it's permanent » avec machine à écrire rouge ; le compteur de mots en bas avance entre les images (19 → 24 → 29 mots), preuve d'une démo en direct.

La vidéo ne cite aucune des 7 ressources par leur nom : elle montre le type de sites que ces bibliothèques et ce skill permettent de produire.

## Ressource par ressource : [Post] vs [Vérifié]

Vérifications faites le 16 décembre 2026 en visitant chaque page.

### 1. scrolltide.co — bibliothèque d'inspiration et de prompts

- **[Post]** « 600+ Design inspiration library packed with premium designs and prompts. »
- **[Vérifié]** Le site existe et se présente comme « Cinematic website prompts & templates » : une bibliothèque de modèles pilotés par le scroll, à copier-coller dans une IA (Claude, Cursor, v0) — React, Vite, Next.js, Tailwind, Framer Motion, GSAP, Three.js, WebGL, Lenis. Compteurs affichés sur la page d'accueil : **193 templates, 154 composants, 277 shaders, 31 sections, 27 écrans UI**, soit 682 éléments au total — l'ordre de grandeur « 600+ » du post est donc cohérent avec la somme des catégories, pas avec les seuls templates (193). Accès **payant** : bannière « Early access Lifetime access — $299 one-time » et plans Yearly/Lifetime ; la page annonce « 24,500+ builders » (chiffre marketing du site, non vérifiable de l'extérieur).

### 2. scrolltide.co/components — composants UI animés

- **[Post]** « Animated UI components with prompts and full source code. »
- **[Vérifié]** La page existe : **154 composants**, chacun livré comme **un prompt unique** à coller dans Claude, Cursor ou v0, qui produit un composant autonome à intégrer dans son projet. Accès « included with Yearly and Lifetime » (payant). Nuance : la page parle de prompts qui génèrent le composant ; la mention « full source code » du post n'y est pas formulée telle quelle — le code source complet est en revanche bien le principe du skill GitHub et des dépôts frères (voir §5).

### 3. scrolltide.co/shaders — arrière-plans shader animés

- **[Post]** « 270+ animated shader backgrounds for stunning hero sections. »
- **[Vérifié]** La page existe et affiche **277 shaders** : le « 270+ » du post est exact. Arrière-plans animés GPU, boucles sans couture, chacun livré de trois façons : MP4 à la taille voulue, image fixe (pour les OG images), ou **composant React en un seul fichier, sans dépendance**, qui se met en pause hors écran. Accès inclus dans les plans Yearly et Lifetime (payant).

### 4. snapblocks.site — blocs UI et animations au scroll

- **[Post]** « UI blocks and scroll animation inspiration. »
- **[Vérifié]** Le site existe : **136 composants React pilotés par le scroll** (« Components that move when you scroll »), filtrables par type d'interaction (scroll, survol, clic, glisser, à l'affichage, ambiant). Deux voies d'usage affichées : copier le code, ou copier le **prompt de reconstruction complet** (tous les fichiers, versions épinglées — exemple montré : « Glowcap », 17 fichiers, 1 524 lignes) à donner à Claude Code, Cursor, Codex ou v0. Nouveautés hebdomadaires. **Prix non affiché sur la page d'accueil lue** — le modèle gratuit/payant de Snapblocks n'a pas pu être confirmé depuis la page visitée.

### 5. github.com/scrolltide/ai-studio-skill — le skill Claude

- **[Post]** « The free Claude skill behind these sites. Open source. »
- **[Vérifié]** Dépôt public réel, consulté directement :
  - **1 470 étoiles, 172 forks**, 4 watchers, 3 issues ouvertes (au 16/12/2026)
  - Créé le **23 novembre 2026**, dernier push le **3 décembre 2026** — dépôt récent et actif
  - Langage : JavaScript ; page d'accueil : scrolltide.co
  - **Licence double** (le fichier LICENSE du dépôt ; GitHub la classe « Other ») : les instructions du skill, le house style, les patterns et les scripts sont **MIT** ; les 9 builds de la bibliothèque et leurs assets sont **© Scrolltide** — utilisables pour ses propres sites et ceux de ses clients, y compris en travail payé, **mais redistribution interdite** (pas de revente comme templates, prompts, thèmes ou kits).
  - **Contenu réel (README et arborescence lus)** : un skill nommé `scrolltide-ai-studio` qui construit des sites pilotés par le scroll en partant du **code source complet de vrais builds Scrolltide livrés**, pas d'une description. Il contient :
    - **9 builds gratuits complets** (`library/`) : NAÏADE (boutique en film de 481 images piloté par la barre de scroll), SELENE (parallaxe 6 couches, trajet qui se dessine), Otis (visage WebGL2 étirable — celui de la vidéo du post), Visor, Fluxora, Aurora, Monsoon, Glacier, Drop a Line (pied de page contact en mesh-gradient WebGL) ;
    - un **house style** chiffré (fonds, accent, typographie, formes, durées de scroll) « mesuré sur 317 builds Scrolltide publiés » ;
    - **8 patterns de scroll en code vanilla** (`patterns/`) : boucle de scroll unique, films en séquence d'images avec rampes de vitesse, scènes en couches, tracés qui se dessinent, reels horizontaux, mouvements de typographie, révélations, héros vidéo ;
    - un **script de contrôle par captures** (`scripts/scrollshot.mjs`, Node + Playwright) : captures à 0, 25, 50, 75 et 100 % du scroll, bureau et téléphone, avec détection d'une scène épinglée qui ne bouge plus entre deux points de contrôle ;
    - des **notes de passation** (`handoff.md`) pour produire un prompt à source complète destiné à Lovable, Bolt, v0 ou Cursor au lieu de coder.
  - **Méthode en 6 temps** : cadrer le brief et nommer « le moment de scroll » en une phrase → choisir le build de départ le plus proche → le faire tourner tel quel → l'adapter (textes, palette, médias) → contrôler tout le scroll par captures → livrer avec la liste de ce qu'il reste à remplacer.
  - **Installation** : plugin Claude Code (`/plugin marketplace add scrolltide/ai-studio-skill`), copie manuelle dans `~/.claude/skills/`, ou ZIP à téléverser dans Claude.ai / l'app desktop (exécution de code requise).
  - Le même éditeur publie **4 skills frères gratuits** cités dans le README : Components (composants interactifs « physiques »), Shaders (arrière-plans WebGL en composants React mono-fichier), Sections (pieds de page, tarifs…), UI (tableaux de bord). La bibliothèque commerciale complète est annoncée à « 370+ » éléments dans le README du skill — les compteurs de la page d'accueil du site, eux, totalisent 682 éléments toutes catégories (voir §1) : les deux chiffres ne portent pas sur le même périmètre.

### 6. inspora.design — inspiration design

- **[Post]** « Curated website design inspiration for your next project. »
- **[Vérifié]** Le site existe : « a curated archive of recent visual design inspiration and creative work » — flux de travaux récents (sites, logos, animations UI : sliders parallaxe, signatures numériques, héros particules…), consultable librement, compte gratuit proposé pour sauvegarder l'inspiration et gérer un profil créateur. Encarts sponsorisés affichés (affectui.com).

### 7. cta.gallery — inspiration CTA

- **[Post]** « CTA inspiration for your next project. »
- **[Vérifié]** Le site existe : galerie d'appels à l'action réels (« Curated gallery of Call-to-Actions designed to inspire creativity and maximize conversions »), filtrable par secteur et par mode, avec des dizaines d'exemples récents et un bouton « Submit Your CTA ». Consultation libre ; le site vit de sponsors et de templates partenaires affichés dans le flux (webestica).

## Limites et points non vérifiés

- Le prix de Snapblocks n'est pas affiché sur la page d'accueil lue : impossible de confirmer s'il est gratuit, freemium ou payant sans aller plus loin dans le site.
- Les chiffres de Scrolltide (compteurs de la bibliothèque, « 24,500+ builders ») sont ceux affichés par le site lui-même ; seul le compteur des shaders (277) recoupe exactement l'affirmation du post (« 270+ »), et le « 600+ » ne se vérifie que comme somme des cinq catégories (682).
- « Full source code » pour /components : la page visitée parle de prompts générant le composant ; le code source complet est avéré pour le skill GitHub et ses dépôts frères, pas formulé ainsi sur la page composants.
- Tous les liens cités étaient accessibles le 16/12/2026 ; aucun lien mort.

## Applicabilité pour les projets de Wilco

- **CurveSonnet** : les **277 shaders** (composant React mono-fichier, MP4 ou image) sont une source directe d'arrière-plans de héros immersifs sans tournage ; le build **NAÏADE** (boutique dont le scroll joue un film image par image avec des cartes produit sur les temps d'arrêt) est un patron de fiche produit « effet waouh » directement transposable au body héros ; les patterns « film en séquence d'images » et « tracé qui se dessine » servent les sections matière et guide des tailles.
- **GUMBOUM** : héros shader + film au scroll pour une page gummies aux États-Unis, sans tournage produit ; **cta.gallery** comme réserve d'appels à l'action testés pour les boutons d'offre et d'abonnement ; les composants Snapblocks filtrables « au scroll » pour les sections bénéfices.
- **Figélia** : la vitrine a besoin du même niveau d'immersion que le produit vendu — les 9 builds gratuits du skill (héros cinématographiques Aurora/Monsoon/Glacier, pied de page WebGL Drop a Line) sont des points de départ complets et vérifiés par captures, et le skill frère **UI** vise précisément les tableaux de bord, c'est-à-dire l'écran que les abonnés Figélia utiliseront.
- **Méthode** : le skill formalise la règle « modèle d'abord » de Wilco — partir du source complet d'un design réel fini, l'adapter, puis **contrôler par captures à 0/25/50/75/100 % du scroll, bureau et téléphone**. Son script `scrollshot.mjs` détecte même une scène épinglée qui ne bouge plus : c'est un contrôle qualité réutilisable tel quel sur les sites construits par les agents.

## Comparaison avec le skill MotionSites (archivé la même nuit)

Les deux skills partent d'un design réel fini et imposent une boucle capture d'écran → correction ; MotionSites (« MotionSites Web Builder », Motionsites-AI/claude-skill, 3 447 étoiles) est l'option « pub de luxe » généraliste — 16 exemples gratuits, étagère de 76 vidéos d'arrière-plan, 55+ recettes Three.js/WebGL — quand Scrolltide AI Studio (1 470 étoiles) est le spécialiste du **scroll** : 9 builds à source complète centrés sur le film au scroll, la parallaxe et les tracés, un house style mesuré sur 317 builds, et une licence qui autorise explicitement le travail client mais interdit toute redistribution en templates.
