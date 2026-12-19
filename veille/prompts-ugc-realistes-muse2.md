# Standard vidéo pub de Wilco — réalisme « quasiment réel » (posé le 19/12/2026)

**Règle de Wilco (19/12/2026, après la vidéo @wizofugc) :** toutes ses vidéos promotionnelles — pubs et autres — doivent atteindre le niveau de réalisme de la vidéo Muse 2 partagée ce jour-là : gestuelle naturelle, voix crédibles, aucune impression d'IA. Ce fichier est la bibliothèque de prompts de référence pour y arriver.

Références :
- @wizofugc (18/12) : Muse 2 vs Seedance 2.5, même prompt — Muse 2 gagne sur les micro-gestes (mains, regard qui se détourne, changement de ton en pleine phrase). Méthode : prendre la meilleure pub UGC, la donner en référence, générer **10 variantes d'accroche**.
- @pato__project (17/12, 352 k vues) : voix **françaises** de Muse Video 2 bluffantes — intonations, petites hésitations, « même ElevenLabs prend une claque ».

## Outil
- **Muse Video 2** (Meta, 16/12/2026) via Higgsfield (promo 1 crédit/s jusqu'au 22/12/2026 ; standard 2,75 crédits/s) ou API/fal à 0,08 $/s. Clips 4–30 s, 720p, son natif synchronisé, références : 20 images / 5 vidéos / 5 audios.
- Ancrage personnage : **fiche 6 vues** (méthode @profpicsou, validée pour Figélia le 19/12) passée en référence à chaque génération.
- Ancrage produit : vraies photos du produit en référence ; **jamais de produit ni de logo redessiné** (règle CurveSonnet).

## Structure de prompt qui marche (retours Higgsfield vérifiés)
1. **Cadrage concret** : position de caméra précise (« filmed on a phone, arm's length, slight handheld shake ») — jamais les mots « 8K » ou « cinematic », qui rendent l'image plastique.
2. **Dialogue court entre guillemets**, ton conversationnel, avec hésitations écrites (« euh », pauses « … ») pour le français.
3. **Micro-gestes imposés** : ce que font les mains, un regard qui se détourne une seconde, un changement de ton au milieu de la phrase, un sourire qui arrive en retard.
4. **Lumière et décor réels** : lumière de fenêtre, pièce vécue, aucun studio.
5. **Son d'ambiance** demandé explicitement (bruits de la pièce, pas de musique par défaut).

## Gabarit (à adapter par produit)
```
UGC selfie video, [personnage de la fiche 6 vues], filmed on her phone at arm's length
in [lieu réel], natural window light, slight handheld movement.
She holds [produit, photo de référence] and says, with a natural [FR/EN] voice,
small hesitations: "[accroche]"
Mid-sentence she glances away briefly, shifts her tone, gestures with her free hand.
Real room sounds. No studio lighting, no beauty filter look.
```
Méthode accroches : 1 vidéo maîtresse validée → 10 variantes en ne changeant que la phrase d'accroche.

## Contrôle avant livraison (règle Wilco : vérifier avant de livrer, aucun flou)
- Relire frame par frame : mains cohérentes, regard vivant, produit fidèle à la photo, logo intact.
- Écouter la voix en entier : intonations, hésitations, pas de dérive du personnage entre plans (limite connue du modèle).
- 720p natif assumé ; ne jamais livrer une génération floue ou déformée — régénérer.

## Module « caméra téléphone » — @otoide_a, 19/12/2026
À coller tel quel dans le prompt (bloc le plus enregistré du moment, 1 865 signets) :
« Unedited vertical iPhone front camera selfie video, one continuous handheld take, no cuts, filmed by the person herself. Real phone look: front camera wide angle, bright areas like the sky or windows blown out white, her face slightly underexposed then auto exposure brightening as she moves, slight digital noise, autofocus hunting, the phone wobbling in her hand, motion blur when the phone moves, no stabilization, no cinematic grading, ordinary not beautiful. Audio: phone microphone, real background sound, no music. »
Principe : le réalisme vient des défauts du téléphone demandés explicitement (surexposition, autofocus qui cherche, tremblement, bruit), pas de la perfection de l'image.
