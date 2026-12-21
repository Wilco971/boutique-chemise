# Lien X — @dariosolenne : 16 bibliothèques open source pour des sites « niveau agence »

- **Source** : https://x.com/dariosolenne/status/2134651532012409264 (post en espagnol du 20/12/2026, lu via API fxtwitter le 21/12/2026 ; 95 000 vues, 1 631 enregistrements)
- **Thèse du post** : un site « fait par IA » se reconnaît à l'absence de mouvement ; donner ces 16 dépôts à l'outil de codage (il cite « GPT-6.3 Astra ») et le rendu devient celui d'une agence de design.

## Les 16 dépôts (tous réels, open source, très utilisés)
| Dépôt | Sert à |
|---|---|
| Barba.js (barbajs/barba) | Transitions de pages comme dans une app |
| Theatre.js (theatre-js/theatre) | Animer des scènes sur une ligne de temps |
| Paper.js (paperjs/paper.js) | Art vectoriel déformé par le code |
| Typed.js (mattboldt/typed.js) | Titres qui s'écrivent tout seuls |
| Lenis (darkroomengineering/lenis) | Défilement fluide « comme la soie » |
| Matter.js (liabru/matter-js) | Physique et gravité dans la page |
| p5.js (processing/p5.js) | Art génératif en quelques lignes |
| AOS (michalsnik/aos) | Sections qui apparaissent au scroll |
| GSAP (greensock/GSAP) | Animations de niveau professionnel |
| Lottie (airbnb/lottie-web) | Animations After Effects en fichiers minuscules |
| React Three Fiber (pmndrs/react-three-fiber) | Scènes 3D en composants React |
| Motion (motiondivision/motion) | Cartes et boutons à effet ressort |
| Swiper (nolimits4web/swiper) | Sliders tactiles et carrousels 3D |
| PixiJS (pixijs/pixijs) | Graphismes 2D WebGL très rapides |
| Anime.js (juliangarnier/anime) | Une seule API pour tout animer |
| Three.js (mrdoob/three.js) | Mondes 3D dans le navigateur |

## Application chez Wilco
- **CurveSonnet (thème 3D « The Silhouette »)** : Three.js est déjà la base ; GSAP + Lenis sont les deux ajouts qui donnent le plus vite l'effet « agence » (animations chorégraphiées + scroll fluide).
- **GUMBOUM (page immersive)** : GSAP/Lenis/AOS pour la montée en gamme de la page validée.
- **Skyvant / Figélia / Premier Ordre** : Swiper pour les carrousels, Lottie pour les micro-animations légères, Typed.js pour un titre d'accroche — à glisser dans les prompts des constructeurs (Astra) plutôt qu'à installer à la main.
- Règle maison inchangée : aucune installation sans audit ; ici ce sont des bibliothèques publiques majeures, à faire intégrer par le constructeur du site concerné.

## Prudence
- Post viral d'un petit compte (325 abonnés) : la liste est juste et les dépôts sont des références établies, mais « parecerá obra de una agencia » reste une promesse marketing — le niveau dépend du modèle copié et de l'intégration, pas de la seule bibliothèque.
