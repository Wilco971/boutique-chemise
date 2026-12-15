# Campagne vidéo gloss Cute Beauty — « le tube qui passe » (prompt n°15)

Publicité verticale 9:16 pour le **gloss 2 en 1 mat & brillant Cute Beauty** (19,99 €),
sur le modèle de la référence fournie (cinq femmes, un studio gris, un seul tube qui passe
de bouche en bouche). Message unique : **un gloss pour toutes les carnations**, montré par
les cinq modèles. Aucun autre argument produit n'est ajouté.

## Déroulé (12 s, plan-séquence)

| Temps | Image clé | Action |
|---|---|---|
| 0 s | `cle-1` | Modèle 1 (peau ébène, afro court) applique la couleur |
| ~2,4 s | `cle-2` | Le tube passe à la modèle 2 (peau brun foncé, tresses) |
| ~4,8 s | `cle-3` | Modèle 3 (peau mate, cheveux longs ondulés) |
| ~7,2 s | `cle-4` | Modèle 4 (peau claire dorée, carré frange) |
| ~9,6 s | `cle-5` | Modèle 5 (peau claire taches de rousseur, cheveux cuivrés) |
| 12 s | `fin` | Le tube revient au centre, tenu face caméra, étiquette CUTEBEAUTY lisible |

Caméra : travelling latéral lent le long de la rangée, à hauteur des lèvres. Chaque modèle
qui a appliqué le gloss garde les lèvres rouge tomate brillantes.

## Fidélité produit

- Teinte utilisée : duo **Tomato** (mat YG01 / brillant CC07), tel qu'il figure sur le site.
- Références produit : les vrais visuels du tube, dans `references/`
  (`tube-tomato-face.png` = détourage réel du site sur fond gris ; `tube-tomato-deux-finis.png`
  = visuel réel « Deux finis. Un seul tube. »). Le tube n'a pas été redessiné à la main :
  chaque image clé a été générée à partir de ces photos réelles, puis contrôlée à la loupe
  (étiquette blanche, mot-symbole doré CUTEBEAUTY vertical, CUTE en gras / BEAUTY en fin,
  couronne dorée, haut mat, bas brillant pailleté, embouts transparents).
- L'image de fin (étiquette en gros plan) reproduit fidèlement l'étiquette réelle ; la vidéo
  se termine exactement sur cette image.
- Aucune allégation (pas de « repulpant », « 24 h », etc.), aucun logo ni produit d'une autre
  marque.

## Outils

- Krea AI n'est pas disponible côté Claude ; équivalent utilisé via Higgsfield :
  - distribution et images clés : GPT Image 2.6 (2K, qualité haute), avec les photos réelles
    du tube en référence ;
  - vidéo : Kling 4.0, image-to-video à images clés ordonnées (début, 4 intermédiaires, fin),
    9:16, 12 s.
- Les modèles sont des personnes fictives générées par IA (aucune photo de personne réelle
  utilisée comme référence).

## Identifiants Higgsfield (bibliothèque de Wilco)

| Élément | Job |
|---|---|
| Distribution (5 modèles) | `dcf746b4-f893-4bbc-96d1-068b92827d33` |
| Image clé 1 | `1b887c3f-2934-42c6-a975-8b986ba34c98` |
| Image clé 2 | `e6df12b4-38dd-4a57-b7d1-7b4d0c8d2967` |
| Image clé 3 | `f7f92d05-b911-42a9-b478-bffcba8a609a` |
| Image clé 4 | `081c7fd5-059b-478f-887a-02f174349812` |
| Image clé 5 | `587b9927-75cf-4a14-93e9-d45927893396` |
| Image de fin | `5a95d5ed-fab2-4236-804f-b838853ac43a` |
| Vidéo principale (Kling 4.0, 720p) | `3117685a-5c64-4987-b798-d159f7752755` |
| Relais modèle 4 → 5, remplacement (Kling 3.0 Omni, 3 s) | `16404182-fbc0-4c4b-8248-7ae285417b7c` |
| Essai d'upscale 1080p (écarté) | `87220dac-e2d7-4176-a2de-6b11745e58dd`, `9cd55550-b75c-45b2-8c24-845d1ea5d5d7` |

## Contrôle qualité

- Plan principal vérifié image par image : identités stables, relais naturels de main en
  main, lèvres rouges qui restent après chaque application, fin exacte sur l'image clé.
- Défaut repéré : vers 7,4 s (relais modèle 4 → 5), le tube se déforme en rouge à lèvres
  court. Ce passage est remplacé par le plan « relais », où le tube garde sa forme.
- Pendant les mouvements, le petit texte de l'étiquette devient flou (limite des vidéos IA) ;
  il est net et fidèle sur l'image de fin, tenue 1,5 s.
- L'upscale IA en 1080p a été écarté : il lisse la peau et lui donne un aspect plastique.
  Le montage part des rendus d'origine (720×1280), agrandis en 1080×1920 sans retouche de
  la peau.

## Livrables

Montage : `sources/assembler.py` (raccords calés automatiquement, fondus de 4 images,
tenue finale 1,5 s), puis export :

- `gloss-cute-beauty-tube-qui-passe.mp4` — H.264, 1080×1920, sans son (à poser sur un son
  tendance au moment de publier sur TikTok / Reels / Shorts)
- `gloss-cute-beauty-tube-qui-passe.webm` — VP9, même vidéo, pour la fiche produit du site
- `gloss-cute-beauty-tube-qui-passe-poster.webp` — image poster tirée de la vidéo
