# « Donner le sens du design » à Claude — @okapi_fukugyo (X, 17/12/2026)

Source : https://x.com/okapi_fukugyo/status/2133319668614189270 (post en japonais, lu via api.fxtwitter.com)

Idée : les pages générées par IA « font IA » (dégradés violet/bleu, cartes dans des cartes, icônes en emoji) non pas parce que le code est mauvais, mais parce que l'agent n'a pas de **référentiel de design**. On lui en donne un avec 5 paires d'outils gratuits et open source, puis on lui passe l'URL de référence en lui demandant d'aligner le design dessus.

## Les 5 paires

1. **extract-design-md + tweakcn** — extraire couleurs, typographies et espacements d'une page modèle pour en faire un thème propre.
   - https://github.com/google-labs-code/stitch-skills/tree/main/plugins/stitch-design/skills/extract-design-md
   - https://github.com/jnsahaj/tweakcn
2. **Impeccable + awesome-design-md** — 134 règles de design ; construire d'après des exemples, puis traquer spécifiquement les « tics IA » en finition.
   - https://github.com/pbakaus/impeccable
   - https://github.com/VoltAgent/awesome-design-md
3. **shadcn/ui + Magic UI** — composants propres + animations (bordures lumineuses, compteurs animés). React ; pour une page HTML unique, demander la «移植» (transposition).
   - https://github.com/shadcn-ui/ui
   - https://github.com/magicuidesign/magicui
4. **Open Props + Lucide** — espacements sur une échelle mesurée (pas au feeling) ; remplacer tous les emoji par 2 500+ icônes ligne.
   - https://github.com/argyleink/open-props
   - https://github.com/lucide-icons/lucide
5. **chroma.js + Leonardo (Adobe)** — à partir d'une seule couleur principale, calculer des palettes lisibles en clair et en sombre (contrastes vérifiés).
   - https://github.com/gka/chroma.js
   - https://github.com/adobe/leonardo

## Application directe pour Wilco (règle « modèle d'abord »)

- **extract-design-md est l'outil qui industrialise la règle maison** : pour chaque modèle de la bibliothèque (MUTO ONE, Evoke/Flow, AFROBEAT Deadstock Coffee, Garden House, abby.fr…), générer un `design.md` (couleurs, typos, espacements extraits de la vraie page) et le joindre systématiquement aux prompts constructeur, en plus des captures. Objectif : supprimer les écarts « page générique » constatés (CurveSonnet 16/12).
- **Impeccable** en passe de finition avant de montrer un aperçu à Wilco : chasse aux tics IA (dégradés violet/bleu, emoji-icônes, cartes imbriquées).
- **Lucide** : bannir les emoji comme icônes sur toutes les boutiques (cohérent avec le niveau « site d'agence » exigé).
- **chroma.js/Leonardo** : vérifier les contrastes des chartes existantes (Skyvant, GUMBOUM) en clair/sombre au lieu de choisir les déclinaisons au feeling.
- La fin du post renvoie à un article du même auteur sur un Muse « qui travaille pendant le sommeil » (brief du matin : mails importants, actu IA en 3 lignes, 3 priorités) — déjà en place chez Wilco (briefing du matin + vérification mails 6 h).
