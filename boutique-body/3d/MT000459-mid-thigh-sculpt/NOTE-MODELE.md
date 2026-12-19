# Mid-Thigh Sculpt MT000459 en 3D

Point de contrôle n°1, en attente de la validation de Wilco. Rien n'est publié sur la boutique.

## Fichiers

| Fichier | Usage |
|---|---|
| `MT000459-mid-thigh-sculpt.glb` | Modèle web : quatre couleurs, 993 Ko, 114 417 triangles, compression Draco |
| `MT000459-mid-thigh-sculpt.blend` | Source Blender 4.5 : pièces nommées, textures embarquées, quatre couleurs |
| `rendus/` | Six images studio sur fond #E7DFD5 : Cocoa de face, de dos et de trois-quarts, Black de face, Khaki de dos, Jasper de trois-quarts |
| `apercu/` | Page de visualisation 3D, à ouvrir par un serveur web. `hero.glb` y est le même modèle, sans Draco |

Dans Blender, les images 1 à 4 de la ligne de temps donnent la face, le trois-quarts, le dos et le profil ; la lumière suit. Pour changer la couleur, ouvrir le texte « Changer la couleur.py » et l'exécuter.

## Fidèle aux photos du produit

- **Coupe** : V arrondi, dos échancré, jambe mi-cuisse. La profondeur du décolleté est mesurée sur la modèle grande taille.
- **Buste** : panneau côtelé ajouré au centre, fronces de chaque côté, ligne ajourée sous les bonnets, côtes sous la bretelle.
- **Dos et flancs** : deux zones galbées en maille plus fine, bande côtelée au centre, côtes fines de 2 mm sur les flancs, du biais du dos jusqu'aux hanches.
- **Finitions** : biais à double piqûre, bretelles satinées, boucle en 8 et régleur, ourlet replié.
- **Entrejambe** : superposition sans pression ni agrafe, avec sa couture en arche. Ce modèle n'a aucune fermeture.
- **Couleurs** : Black, Cocoa, Jasper et Khaki, mesurées sur les photos.

## Approché

- **Tissu sans pli** : les photos sont retouchées. Le body réel marquera quelques plis légers en mouvement.
- **Largeurs fines** : bretelle de 14,5 mm, biais, boucles et ourlet de 2 cm sont estimés sur photo, faute de cotes.
- **Intérieur de l'entrejambe** : la superposition est dessinée par sa couture, sans seconde épaisseur de tissu.

## Silhouette

Elle est créée par réglages à partir d'un corps paramétrique libre de droits (CC0) et ne représente aucune personne réelle. Tour de taille 74 cm, tour de hanches 108 cm, tour de poitrine 96 cm.

Le rapport de largeur entre taille et hanches est de 0,64. Sur les photos de la modèle grande taille, il va de 0,64 à 0,68. La silhouette n'exagère donc pas l'effet du body, ce qui évite toute suggestion d'amincissement.

## Contrôle qualité

| Vérification | Résultat |
|---|---|
| Validateur glTF officiel | 0 erreur, 11 avertissements sans effet visible (tangentes calculées par le lecteur) |
| Échelle réelle, transformations neutres | conforme |
| Faces nulles, arêtes multiples | 2 et 7 sur 114 417 triangles |
| Recouvrement du patron | 0,02 % |
| Normales vers l'extérieur | 97 % des rayons sortent |
| Peau qui traverse le tissu | 22 points sur 4 697, de 3 mm au plus, tous cachés sous les bras |
| Mains et tissu | aucun contact, 10 mm d'écart au minimum |
| Fond des rendus | #E7DFD5 exact |
| Noms interdits dans les fichiers | aucun |

Le pack « blender-skills » demandé dans le brief n'était pas installé dans la session. Son contrôle « asset-qa » est remplacé par `atelier/src/qa.py`, qui vérifie 14 points.

## Limites

- Une seule morphologie pour l'instant.
- Le modèle est statique : il tourne, mais la silhouette ne bouge pas.
