# CurveSonnet · charte de la collection de lancement

![CurveSonnet et son monogramme CS](logo-light.svg)

CurveSonnet est le nom utilisé pour les essais privés. Confirmer le nom, les antériorités et le dessin avant impression et diffusion. La vitrine ouvre sur « Made for your curves. » puis montre deux silhouettes sous une robe et avec un jean.

## Positionnement

**“Seamless bodysuits in XS–5XL, chosen by your measurements and the way you dress.”**

La promesse est d’aider à choisir une première couche adaptée à la tenue. On la rend vérifiable dès la fiche avec trois mesures, deux coupes et la possibilité de demander un échange gratuit de taille ou un remboursement sous 60 jours.

## Voix américaine

S’adresser directement à la cliente. Une phrase par geste, des détails précis sur le tombé du vêtement. Laisser la cliente décrire elle-même son ressenti.

| Situation | Formulation conseillée | Formulation à éviter |
|---|---|---|
| Taille | “Tap 2XL to see all three measurements.” | “Just size down for extra control.” |
| Robe | “Check where the back of your dress dips.” | “Hide your problem areas.” |
| Confort | “Try sitting and reaching in your usual size.” | “Guaranteed comfort for every body.” |
| Retours | “Need another size? Your first step is to reply to your order email.” | “Zero risk, no questions asked.” |
| Teinte | “Compare Espresso and Cappuccino in daylight.” | “Universal nude.” |

## Identité visuelle

Deux traits entrelacés dessinent le C et le S de CurveSonnet. Le monogramme se lit sur un fond encre dans le favicon, le pied de page et l’avatar. Centrer le signe et le lettrage CURVESONNET dans l’en-tête. Écrire CurveSonnet dans un texte courant. Utiliser les logos horizontaux pour les courriels et les cartes du colis. Conserver un espace libre d’au moins un quart de la hauteur du signe.

| Usage | Valeur |
|---|---|
| Encre, texte et bouton principal | `#311F19` |
| Cacao, aplats | `#48291F` |
| Ivoire, fond et texte inversé | `#FFFDF9` |
| Sable, mesures et encarts | `#F5EEE7` |
| Argile, économie et accents | `#83452F` |
| Black / Espresso / Cappuccino, nuancier d’intention | `#211E1D` / `#59352B` / `#BD8869` |

Le lettrage CURVESONNET est dessiné en courbes vectorielles dans `src/lettering.mjs`. La jambe du R accompagne le V, le O a un axe incliné et les pleins et déliés du S répondent au monogramme. Baskervville 400, romain et italique, pour les titres. DM Sans 400 à 650 pour les textes, mesures et commandes. Polices latines locales, licences OFL dans `public/assets/`. Texte courant à 16 px. Vérifier le contraste sur chaque recadrage et conserver le nom écrit des couleurs.

- [Fond clair](logo-light.svg) · [fond sombre](logo-dark.svg) · [avatar SVG 1080](social.svg) · [favicon](../public/assets/mark.svg).
- Modifier `brand` dans `src/catalog.mjs`, puis exécuter `node build.mjs`. En cas de changement de nom, redessiner les initiales dans `src/brand.mjs` et le lettrage dans `src/lettering.mjs`. Contrôler le mot sur téléphone et l’icône au format avatar. Les SVG sont tracés et indépendants des polices. Pour l’impression, contrôler les couleurs sur le support réel.

## Cahier photo pour remplacer les illustrations

1. Obtenir les accords des participantes adultes pour les supports, territoires et durées convenus. Photographier les deux coupes sur plusieurs morphologies XS à 5XL, en gardant les grandes tailles au premier plan et plusieurs carnations. Pour les photos produit, lumière naturelle diffuse et balance des blancs fixe. Photographier un repère de couleur pour reproduire les teintes des échantillons.
2. Prévoir un horizontal 2:1, espace à gauche pour le texte, et un vertical 9:16, visages en haut. Portraits produit 4:5 de face, profil, dos, en mouvement et assise. Montrer la bretelle, le tricot et l’ouverture réelle. Une robe satinée et une tenue de jour par coupe.
3. Relever avec accord la taille portée, la stature et les trois tours. Gabarit de légende en anglais **“Model wears size {{size}} · {{height}} · Bust / waist / hip {{measurements}} in.”** N’écrire « Model wears size 2XL » que pour une photo documentée en 2XL.
4. Filmer la même tenue avec et sans le body, cadrage, distance, lumière et posture constants. Aucun remodelage, faux avis, compteur, effet médical ou changement de poids. Conserver les originaux et autorisations hors du répertoire servi.
5. Les créations IA visibles dans la maquette servent à tester les compositions. Les remplacer avant tout usage marchand. La référence du dos haut nécessite aussi une autorisation de diffusion. Vérifier les fichiers, textes alternatifs et métadonnées après export.
