# Veille X — Stack 3D navigateur pour modèles architecturaux interactifs

Source : post de @Jomolos (Can Matrix), 01/01/2027, lien partagé par Wilco le 02/01/2027.
https://x.com/jomolos/status/2139007296705327559 — il cite et note un post viral de @maindrovex (31/12/2026) : un modèle architectural interactif construit avec Claude, entièrement dans le navigateur (cliquer un appartement → la caméra entre, plan d'étage, bascule jour/nuit, version photoréaliste par modèle d'image, code source et prompt partagés).

## Les 5 dépôts (notes de @Jomolos)
- **Three.js** — 9/10. La base de tout rendu 3D navigateur. https://github.com/mrdoob/three.js
- **React Three Fiber** — 8/10. 3D interactive pratique dans React. https://github.com/pmndrs/react-three-fiber
- **Drei** — 7/10. Helpers prêts (caméras, contrôles, matériaux). https://github.com/pmndrs/drei
- **Open BIM Components** — 8/10. Conçu pour l'architecture : plans d'étage, navigation, mesures. Le plus proche du cas d'usage. https://github.com/ThatOpen/engine_components
- **Postprocessing** — 7/10. Effets de lumière et de rendu (bloom, mode nuit). https://github.com/pmndrs/postprocessing

## Le verdict honnête du post (traduit du turc)
Les promesses « branche ces dépôts à un agent, chef-d'œuvre en 10 minutes » sont exagérées et taillées pour l'engagement. Les outils sont réels et bons ; un agent produit la scène de base et le code de contrôle, mais la finition (lumière juste, textures, performance, débogage, navigation propre) demande des heures d'itération et du savoir-faire. Note globale : 4/10 pour la promesse « baguette magique », bien plus haut pour les outils eux-mêmes.

## Application pour Wilco
- **Planézia (application directe)** : Open BIM Components + Three.js = la pile candidate pour le visualiseur de plans 3D de Planézia (visiter un plan de maison en 3D, entrer dans les pièces, jour/nuit) — exactement la démo du post viral, appliquée aux plans de maisons au lieu d'immeubles.
- **Premier Ordre / Gastronomie (confirmation de direction)** : Three.js est déjà la base utilisée (resto-afro-halal, bokit 3D de Gastronomie). Le post confirme le réglage d'attente : l'agent pose la base vite, la qualité « waouh » vient des itérations de finition — c'est ce que Claude a fait sur Gastronomie dans la nuit du 01 au 02/01.
