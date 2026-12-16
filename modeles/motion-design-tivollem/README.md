# 20 repos pour transformer ton agent IA en studio de motion design

Guide de référence enregistré le **2026-12-16**.

- **Source** : post X de Tiv (@tivollem) — https://x.com/tivollem/status/2132863250538598432
- **Page du guide** : https://tivollem.com/res/9qagqmj/guide (« 20 repos that turn your AI agent into a motion design studio »)
- **Principe** : tous les dépôts sont gratuits et open source. Chacun vient avec un prompt à copier-coller : on le donne à son agent (Claude Code, Codex, Cursor), il installe tout et fait le travail. Une demande à la fois, puis on vérifie le résultat.
- Les nombres d'étoiles sont ceux indiqués sur la page du guide au moment de l'enregistrement. Les prompts sont reproduits **verbatim** (en anglais, tels quels).

---

## Partie 01 — The engine

L'agent qui fait le travail, et ce qu'il doit savoir sur le mouvement.

### 1. Codex CLI — 138 574 étoiles

- Dépôt : https://github.com/openai/codex
- Agent de code qui tourne dans le terminal ; c'est lui qui installe et utilise tout le reste de la liste.

```
Read the README at https://github.com/openai/codex and install Codex CLI in my project. Set yourself up and prepare a project folder for making animations and short videos. Don't touch the rest of the code and show me the result.
```

### 2. Official plugins — 8 849 étoiles

- Dépôt : https://github.com/openai/plugins
- Le catalogue officiel des plugins pour Codex ; plusieurs dépôts de cette liste s'y trouvent.

```
Read the README at https://github.com/openai/plugins and install Official plugins in my project. List the plugins that are useful for video and animation, then install the ones I need. Don't touch the rest of the code and show me the result.
```

### 3. Image skill — 30 097 étoiles

- Dépôt : https://github.com/openai/skills/tree/main/skills/.system/imagegen (dans github.com/openai/skills)
- Le skill qui génère ou modifie une image, un arrière-plan, une texture ou un détourage sur fond transparent.

```
Read the README at https://github.com/openai/skills/tree/main/skills/.system/imagegen and install Image skill in my project. Generate the background scene for my video, in vertical format, in the style of my site. Don't touch the rest of the code and show me the result.
```

### 4. Motion design skill — 4 574 étoiles

- Dépôt : https://github.com/LottieFiles/motion-design-skill
- Les règles de motion design à donner à l'agent : timing, courbes, enchaînement des éléments.

```
Read the README at https://github.com/LottieFiles/motion-design-skill and install Motion design skill in my project. Read this skill and apply its rules to every animation you make for me. Don't touch the rest of the code and show me the result.
```

### 5. AffectUI — 1 551 étoiles

- Dépôt : https://github.com/flohoeller/affectui
- Composants React prêts à l'emploi pour montrer ce que fait un agent IA : étapes, appels d'outils, validations.

```
Read the README at https://github.com/flohoeller/affectui and install AffectUI in my project. Add a component that shows my agent's steps while it works. Don't touch the rest of the code and show me the result.
```

---

## Partie 02 — Video

L'agent écrit le code, on obtient une vraie vidéo.

### 6. Remotion — 79 592 étoiles

- Dépôt : https://github.com/remotion-dev/remotion
- Des vidéos construites en React ; chaque plan est du code que l'agent peut modifier.

```
Read the README at https://github.com/remotion-dev/remotion and install Remotion in my project. Build a 15-second vertical video that presents my product, with an animated title at the start. Don't touch the rest of the code and show me the result.
```

### 7. Plugin Remotion — 8 849 étoiles

- Dépôt : https://github.com/openai/plugins/tree/main/plugins/remotion (dans github.com/openai/plugins)
- Le plugin qui branche Remotion directement dans Codex : on demande, il rend la vidéo.

```
Read the README at https://github.com/openai/plugins/tree/main/plugins/remotion and install Plugin Remotion in my project. With Remotion, cut my video down to 6 seconds and sync every shot to the beat of the music. Don't touch the rest of the code and show me the result.
```

### 8. HyperFrames — 8 849 étoiles

- Dépôt : https://github.com/openai/plugins/tree/main/plugins/hyperframes (dans github.com/openai/plugins)
- Des vidéos écrites en HTML et CSS, avec sous-titres, transitions et visuels qui bougent au son.

```
Read the README at https://github.com/openai/plugins/tree/main/plugins/hyperframes and install HyperFrames in my project. Make a 20-second video with word-by-word subtitles and a transition between each idea. Don't touch the rest of the code and show me the result.
```

### 9. Video app — 98 étoiles

- Dépôt : https://github.com/openai/openai-sora-sample-app
- Une application d'exemple pour générer des vidéos via l'API OpenAI ; une base solide pour son propre outil.

```
Read the README at https://github.com/openai/openai-sora-sample-app and install Video app in my project. Run this example app locally and show me how to generate a first video. Don't touch the rest of the code and show me the result.
```

---

## Partie 03 — 3D and animation

Les bibliothèques qui font bouger tout le reste.

### 10. three.js — 121 231 étoiles

- Dépôt : https://github.com/mrdoob/three.js
- La bibliothèque 3D du web : scènes, lumières et caméras, directement dans le navigateur.

```
Read the README at https://github.com/mrdoob/three.js and install three.js in my project. Add a 3D object that slowly spins above my page title. Don't touch the rest of the code and show me the result.
```

### 11. GSAP — 32 285 étoiles

- Dépôt : https://github.com/greensock/GSAP
- Le moteur d'animation JavaScript le plus utilisé par les studios ; il anime n'importe quoi sur une page.

```
Read the README at https://github.com/greensock/GSAP and install GSAP in my project. Animate my sections coming in on scroll, one after the other. Don't touch the rest of the code and show me the result.
```

### 12. Motion — 36 600 étoiles

- Dépôt : https://github.com/motiondivision/motion
- Les animations les plus utilisées pour React : fondus, transitions de page, boutons qui réagissent.

```
Read the README at https://github.com/motiondivision/motion and install Motion in my project. Make my cards fade in when you scroll to them. Don't touch the rest of the code and show me the result.
```

### 13. Shap-E — 12 289 étoiles

- Dépôt : https://github.com/openai/shap-e
- Génère un objet 3D à partir d'un texte ou d'une image.

```
Read the README at https://github.com/openai/shap-e and install Shap-E in my project. Generate a 3D object of my product from this photo and export it. Don't touch the rest of the code and show me the result.
```

### 14. Game Studio — 8 849 étoiles

- Dépôt : https://github.com/openai/plugins/tree/main/plugins/game-studio (dans github.com/openai/plugins)
- Un plugin pour concevoir et publier des jeux navigateur, en 2D ou 3D.

```
Read the README at https://github.com/openai/plugins/tree/main/plugins/game-studio and install Game Studio in my project. Make a 30-second mini-game in the browser with my logo as the character. Don't touch the rest of the code and show me the result.
```

### 15. Plugin Figma — 8 849 étoiles

- Dépôt : https://github.com/openai/plugins/tree/main/plugins/figma (dans github.com/openai/plugins)
- Transforme une maquette Figma en code qui fonctionne.

```
Read the README at https://github.com/openai/plugins/tree/main/plugins/figma and install Plugin Figma in my project. Turn this Figma mockup into a working page, with the planned animations. Don't touch the rest of the code and show me the result.
```

### 16. Hatch Pet — 30 097 étoiles

- Dépôt : https://github.com/openai/skills/tree/main/skills/.curated/hatch-pet (dans github.com/openai/skills)
- Crée une mascotte animée à partir d'un dessin ou des couleurs de sa marque.

```
Read the README at https://github.com/openai/skills/tree/main/skills/.curated/hatch-pet and install Hatch Pet in my project. Create an animated mascot in my brand colors. Don't touch the rest of the code and show me the result.
```

---

## Partie 04 — Sound

Voix off, musique et sous-titres.

### 17. Voice skill — 30 097 étoiles

- Dépôt : https://github.com/openai/skills/tree/main/skills/.curated/speech (dans github.com/openai/skills)
- Transforme un texte en voix off pour une démo ou une vidéo.

```
Read the README at https://github.com/openai/skills/tree/main/skills/.curated/speech and install Voice skill in my project. Make a 20-second voiceover from this text and add it to my video. Don't touch the rest of the code and show me the result.
```

### 18. openai.fm — 2 935 étoiles

- Dépôt : https://github.com/openai/openai-fm
- Le code derrière la démo vocale d'OpenAI, pour tester des voix et des tons.

```
Read the README at https://github.com/openai/openai-fm and install openai.fm in my project. Run this demo locally and let me hear 3 different voices on my text. Don't touch the rest of the code and show me the result.
```

### 19. Whisper — 114 789 étoiles

- Dépôt : https://github.com/openai/whisper
- La transcription audio la plus utilisée ; parfaite pour obtenir des sous-titres.

```
Read the README at https://github.com/openai/whisper and install Whisper in my project. Transcribe my video and give me a subtitle file synced word for word. Don't touch the rest of the code and show me the result.
```

---

## Partie 05 — Ship it

Mettre ce qu'on a fabriqué devant les gens.

### 20. Apps SDK — 2 429 étoiles

- Dépôt : https://github.com/openai/openai-apps-sdk-examples
- Des applications d'exemple à intégrer directement dans ChatGPT.

```
Read the README at https://github.com/openai/openai-apps-sdk-examples and install Apps SDK in my project. Turn my tool into an app you can use in ChatGPT, starting from the simplest example. Don't touch the rest of the code and show me the result.
```

---

## Utilité pour les projets de Wilco

- **Sites immersifs de boutiques** (CurveSonnet, GUMBOUM, Maison Tonkin — niveau « site d'agence » exigé, modèle MUTO ONE) : **three.js** pour la 3D temps réel dans le navigateur (déjà la voie retenue pour la scène produit de la vitrine body) et **GSAP** pour les animations au scroll et les enchaînements soignés ; le **Motion design skill** de LottieFiles peut servir de référentiel de règles (timing, courbes) à donner au constructeur.
- **Vidéos Figélia** (UGC quotidiennes qui vendent) : **Remotion** et son plugin Codex pour produire des vidéos verticales programmables et synchronisées à la musique, **HyperFrames** pour les vidéos HTML/CSS avec sous-titres mot à mot, **Whisper** pour générer les sous-titres mot à mot des vidéos, et le **Voice skill** pour les voix off.
- **3D produit** : **Shap-E** pour générer un objet 3D d'un produit à partir d'une photo (piste complémentaire à la modélisation Blender envisagée pour les bodys CurveSonnet à partir des photos HD fournisseurs).
- **Méthode** : chaque prompt suit le même schéma (« Read the README at …, install … in my project, [tâche], don't touch the rest of the code and show me the result ») — le même format que les prompts que Jean prépare pour ChatGPT, à réutiliser tel quel le moment venu.
