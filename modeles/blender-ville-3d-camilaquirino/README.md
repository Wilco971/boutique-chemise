# BRIEF AGENT — Reconstruire un quartier entier en 3D (Blender → Unreal Engine)

**Référence technique Blender / 3D urbaine.** Ce document est un brief réutilisable pour un agent (Blender ou autre) qui doit recréer ce type de scène : un quartier de ville réaliste et animé, reconstruit depuis des données cartographiques, habillé procéduralement, puis rendu en vidéo. Tout ce qui suit vient du post source — aucune étape ajoutée de mémoire.

## Source
- Auteure : @CamilaQuirinoMH
- Post : https://x.com/camilaquirinomh/status/2133112342737010818
- Date du post : 16 décembre 2026 — texte en chinois, lu via api.fxtwitter.com (jamais l'app X)
- Vidéo archivée en local : video.mp4 (2 min 02 s, 1920 × 1080, ~71 Mo) + images extraites frame-3.jpg, frame-15.jpg, frame-30.jpg. La vidéo montre le résultat : vues aériennes d'un quartier dense au bord d'un fleuve (bateaux avec sillages), tours avec façades détaillées et accessoires de toit (panneaux solaires, climatiseurs), arbres dispersés, un parc avec piste d'athlétisme, et un métro aérien qui traverse le quartier entre des immeubles résidentiels.

## 1. Texte original (chinois, intégral)
« Blender 安装 Blosm → 框选陆家嘴、外滩 → 拉取 OSM 建筑（含 height、levels）、道路、水系、绿地。

Blender Python 和 Geometry Nodes 制作立面生成器、屋顶配件、街道家具、树的散布；地标单独精细建模；招牌和站牌用 Text 对象加中文字体。

导出 FBX、glTF 或 USD（或使用 Datasmith）到 UE5.9，再 Nanite 化、编写程序化 PBR 加自发光灯带材质，并用 PCG 散布树木和车辆。

蓝图或 Sequencer 实现车流、地铁、船舶尾迹、灯光秀；Sky Atmosphere 和体积云调出三套时段。
Sequencer 加 Movie Render Queue 输出 24 fps PNG 序列 → ffmpeg 合成 → 剪映或 PR 加字幕和片头。 »

## 2. Traduction fidèle et complète
« Dans Blender, installer Blosm → sélectionner la zone (Lujiazui, le Bund) → importer depuis OpenStreetMap les bâtiments (avec leurs attributs height et levels), les routes, les cours d'eau et les espaces verts.

Avec Blender Python et les Geometry Nodes, créer un générateur de façades, des accessoires de toit, du mobilier urbain et une dispersion d'arbres ; les bâtiments emblématiques (landmarks) sont modélisés à part, en détail ; les enseignes et les panneaux de station sont faits avec des objets Text et des polices chinoises.

Exporter en FBX, glTF ou USD (ou utiliser Datasmith) vers UE5.9 ; là, convertir en Nanite, écrire des matériaux PBR procéduraux avec bandes lumineuses émissives, et disperser arbres et véhicules avec PCG.

Les Blueprints ou le Sequencer réalisent le flux de voitures, le métro, les sillages des bateaux et les shows de lumière ; Sky Atmosphere et les nuages volumétriques règlent trois moments de la journée.

Sequencer + Movie Render Queue sortent une séquence PNG à 24 fps → assemblage avec ffmpeg → finition dans CapCut (剪映) ou Premiere Pro : sous-titres et générique de début. »

## 3. Le pipeline, étape par étape (dans l'ordre du post)
**Phase Blender — la ville statique**
1. Installer l'addon **Blosm** dans Blender.
2. Sélectionner la zone à reconstruire (dans l'exemple : Lujiazui et le Bund, à Shanghai).
3. Importer les données **OpenStreetMap** via Blosm : bâtiments **avec les attributs `height` et `levels`**, routes, eau (水系), espaces verts.
4. **Blender Python + Geometry Nodes** : construire un **générateur de façades**, des **accessoires de toit**, du **mobilier urbain**, et un système de **dispersion d'arbres**.
5. **Bâtiments emblématiques modélisés à part, en détail** (ils ne passent pas par le générateur).
6. **Enseignes et panneaux de station** : objets **Text** de Blender + **polices chinoises**.

**Passerelle**
7. Exporter la scène en **FBX, glTF ou USD** — ou passer par **Datasmith** — vers **Unreal Engine 5.9**.

**Phase Unreal Engine 5.9 — matière, vie, lumière**
8. Convertir les meshes en **Nanite**.
9. Écrire des **matériaux PBR procéduraux** avec **bandes lumineuses émissives** (自发光灯带).
10. **PCG** (Procedural Content Generation) : disperser **arbres et véhicules**.
11. **Blueprints ou Sequencer** : animer le **flux de voitures**, le **métro**, les **sillages de bateaux**, les **shows de lumière**.
12. **Sky Atmosphere + nuages volumétriques** : régler **trois moments de la journée**.

**Rendu et finition**
13. **Sequencer + Movie Render Queue** : rendre une **séquence PNG à 24 fps**.
14. Assembler la séquence avec **ffmpeg**.
15. Finition dans **CapCut (剪映) ou Premiere Pro** : sous-titres et générique de début (片头).

## 4. Ce qu'un agent Blender doit retenir pour recréer ce type de scène
- **Prérequis** : Blender avec l'addon **Blosm** ; les données viennent d'**OpenStreetMap** ; la hauteur des bâtiments vient des attributs OSM **`height` / `levels`** — sans eux, pas de volumes justes.
- **Ordre des opérations (ne pas inverser)** : ① import OSM de la zone → ② habillage procédural (façades, toits, mobilier, arbres) → ③ landmarks à la main → ④ textes/enseignes → ⑤ export → ⑥ Nanite + matériaux → ⑦ PCG → ⑧ animation → ⑨ trois ambiances → ⑩ rendu PNG 24 fps → ⑪ ffmpeg → ⑫ montage.
- **Partage Blender / Unreal (c'est le cœur du procédé)** :
  - **Blender fait la géométrie** : volumes OSM, façades générées (Python + Geometry Nodes), détails de toit, mobilier urbain, première dispersion d'arbres, landmarks, textes.
  - **Unreal fait la matière, la vie et l'image** : Nanite, PBR procédural + émissif, PCG (arbres et véhicules), circulation et animations (Blueprints/Sequencer), ciel et nuages, rendu final (Movie Render Queue).
  - Un agent « Blender seul » ne reproduit donc que la première moitié : la ville statique habillée. Le mouvement (voitures, métro, bateaux, lumière) et le rendu vidéo se font côté Unreal dans ce pipeline.
- **Formats d'export cités** : FBX, glTF, USD, ou Datasmith.
- **Seul paramètre chiffré cité** : le rendu final en **séquence PNG à 24 fps**. Le post ne donne ni résolution de rendu, ni densité d'arbres, ni aucun autre réglage — ne pas en inventer.
- **Le texte fait partie de la scène** : enseignes et panneaux en objets Text avec la police de la langue du lieu (ici chinoise) — pour une scène française, même principe avec les enseignes locales.

## 5. Applicabilité pour Wilco
- **Planézia** : c'est la méthode pour placer une maison Planézia dans son environnement réel — importer le quartier ou le lotissement depuis OpenStreetMap (Blosm), générer rues, verdure et bâtiments voisins procéduralement, modéliser la maison « landmark » à part en détail, puis produire des vues et des vidéos de présentation du projet dans son contexte (3 moments de la journée inclus). À rapprocher de la référence @EhrlichMartin (copie 1:1 d'intérieur, dossier `modeles/studio-3d-ehrlichmartin/`) : Ehrlich = l'intérieur à l'échelle 1:1 ; Camila = le quartier entier vu de l'extérieur.
- **Tout futur travail Blender des agents de Wilco** : ce pipeline est la référence technique à citer dans les briefs — données OSM + Blosm pour le contexte, Python/Geometry Nodes pour l'habillage procédural, export propre vers le moteur de rendu. Pour le body CurveSonnet (modélisation Blender déjà décidée), seule la discipline « générateurs procéduraux + pièce héros modélisée à part » se transpose, pas la partie ville.
