# @bei351009016 — relais du guide « AI Realism using Muse 2 » de @billelxyz (réalisme vidéo UGC)

Post de @bei351009016 publié le 22/12/2026, partagé par Wilco le 23/12 :
https://x.com/bei351009016/status/2135362254937747585
Il cite le post de @billelxyz du 19/12/2026 : https://x.com/billelxyz/status/2134231591895322866 — article complet « AI Realism using Muse 2 (FULL GUIDE) » : https://x.com/i/article/2134222721319927808

## Contenu (article lu en entier via l'API)
L'auteur a publié une vidéo produit faite avec **Muse Video 2** : 281 000 vues en 2 jours, repartagée par Alexandr Wang (Chief AI Officer de Meta). Sa V1, avec le même modèle, avait flopé (« on dirait une pub »). Entre les deux : **seul le prompt a changé**. Le produit filmé est réel : un ours-cadeau d'une boutique française (boîte en forme d'ours, dôme avec rose préservée, collier caché à l'intérieur).

**Les 6 règles de réalisme :**
1. **Personne ne joue pour la caméra** : on capture une réaction, pas une démo (le copain filme pendant qu'elle ouvre son cadeau, il reste hors champ).
2. **La caméra a un opérateur** : défauts précis — cadrage qui suit avec un temps de retard, un zoom mal jugé, un autofocus qui cherche une fois. « Slightly shaky » ne suffit pas.
3. **Détails spécifiques et usés** : pull qui bouloche, vernis écaillé, mèches qui s'échappent, mascara de la veille, rougeurs autour du nez. « Neuf et propre = faux ; usé = réel. »
4. **L'arrière-plan est vivant** : papier cadeau déchiré au sol, deux tasses, radiateur sous la fenêtre, petit sapin qui clignote. Phrase reprise partout : « Leave the background alive. »
5. **Le son est celui de la pièce** : pas de musique ; 3-4 sons nommés (papier froissé, radiateur qui cliquette, TV du voisin à travers le mur, clic du dôme) ; deux voix avec hésitations, respirations, une réplique qui démarre sur la fin d'un rire.
6. **Le personnage est verrouillé par une fiche** (character sheet) : sans elle, le modèle invente un visage « moyen » trop beau.

**La méthode en 4 étapes :**
1. **Character sheet** faite avec **Soul 2.0 (Higgsfield)** : une image fond gris, 4 vues de la même personne (portrait serré, corps entier face/profil/dos). Description ordinaire et précise (grains de beauté, sourcils irréguliers, forme du nez et de la mâchoire — jamais « belle » ni « mannequin »), **prompt enhancer désactivé**, générer en double et garder celle qui a le bon âge. La tenue de la fiche = la tenue de la vidéo. Coût annoncé : moins d'un centime par fiche.
2. **Photos produit en référence** : Muse Video 2 accepte des images de référence ; une photo par élément à garder fidèle et **un gros plan dédié par petit détail** (sans gros plan du pendentif, le double cœur devenait un cœur simple en cours de vidéo). Dans le prompt, nommer chaque image : « Keep the bear exactly as in @Image1 » ; pour la fiche : préciser « identité seulement, ignorer le fond gris ».
3. **Prompt en 10 blocs** : ouverture documentaire (« quinze secondes de vraie vie, sans surveillance ») → lieu et moment précis (ville, jour, mois — jamais « cosy ») → personnage → qui filme → produit → décor vivant → défauts caméra + aucun jeu d'acteur → son → timing en 3 blocs (0-4 s, 4-9 s, 9-15 s, une action + une courte réplique chacun, phrases inachevées) → fin (la vie continue quand l'enregistrement s'arrête ; ni ralenti, ni titres, ni logos).
4. **Le prompt complet, mot pour mot**, est fourni dans l'article (vidéo 15 s, 9:16, 720p, audio activé, 4 images de référence). Dialogue dans la langue du public : le modèle parle la langue des répliques entre guillemets. L'article se termine par les sections « What it costs » et « What it can't do (yet) ».

## Utilité pour Wilco
- **Figélia (prioritaire)** : c'est exactement son cœur de métier — vidéos UGC quotidiennes d'une figure IA qui doivent paraître réelles. La fiche personnage en 4 vues recoupe la fiche personnage Figélia déjà validée sur Higgsfield ; la structure de prompt en 10 blocs est directement réutilisable.
- **CurveSonnet / GUMBOUM** : vidéos produit quasi réelles (règle Wilco : « vidéo pub quasi réelle ») — la règle du gros plan par petit détail protège les produits (logo, formes) contre les déformations en cours de vidéo.
- Rien n'a été installé ni acheté ; le guide est un texte, pas un outil.
