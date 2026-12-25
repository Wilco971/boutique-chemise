# Veille agents IA performants — 25/12/2026

Passage quotidien demandé par Wilco le 21/12 (référence : les templates @profpicsou — Atlas, Data Intelligence, Socrate). Dernier passage : 24/12 — cette fiche couvre la fenêtre 24 → 25/12.

**Sources réellement consultées le 25/12** :
- BuyBotHub, « New Grok Bot templates this week » (https://www.buybothub.com/grok/new), relu le 25/12 : **318 bots ajoutés sur 7 jours, dont 37 le 25/12 et 108 le 24/12** — c'est le lot des dernières 24 h côté Grok Bot.
- BotShelf, « New this week » (https://botshelf.dev/new/), relu le 25/12 : partages X des 24-25/12, descriptions et niveaux d'autonomie (« Reads and advises », « Drafts for your approval », « Can act for you ») vérifiés un par un pour les candidats retenus.
- GrokBotUseCases, « Best Grok Bot Templates » (https://www.grokbotusecases.com/guides/best-grok-bot-templates/) : 1 089 templates au total, 109 ajoutés du 18 au 24/12 ; les plus récents du 24/12 (Memo Bot, Invoice Helper, Social Media Manager…) recoupés avec BotShelf.
- GrokBotWiki, « New Grok Bots in December 2026 » : 130 listés, vérifié le 25/12 — recoupement, rien de plus sérieux que les lots ci-dessus.
- GrokSearcher, « New Grok Bot Templates & Agents This Week » : toujours le lot du 21/12 (107 ajoutés, 410 au total) — pas de nouveau lot depuis le passage du 24/12.
- Product Hunt, journée du 24/12 (classement relu via HuntMonitor, https://huntmonitor.co/day/2026-12-24/, et récaps du 25/12) : **21st n° 1 (218 points)**, n8n Werk n° 4, Railway Express n° 8 — le reste est de l'infrastructure autour des agents de code.
- GitHub : `jcurbelo/agent-seed` relu en entier le 25/12 (voir écartés) ; `grasp-technologies/grasp-agents` (framework multi-agent Python, 13 étoiles, 24/12) — framework de plus, pas un agent métier.
- X direct : le scan passe par les annuaires ci-dessus, qui référencent les templates partagés sur X (la route X de Wilco reste l'appareil, jamais le cloud).

Aucune installation, aucun script exécuté. Un résultat de recherche de ce passage n'a pas passé le contrôle de sécurité du navigateur : il n'a été ni suivi ni utilisé, les vérifications ci-dessous reposent uniquement sur les pages relues directement.

---

## 1. Le duo d'audit de flotte — Bot Grader (ZeroTemp) + Blast Radius Audit (Ryno), Grok Bot, 24/12/2026

Un métier nouveau apparaît dans le lot du 24/12, porté par **trois** templates complémentaires publiés le même jour : auditer les agents qu'on a déjà, au lieu d'en ajouter.

- **Sources** : BotShelf (fiches détaillées relues le 25/12 : https://botshelf.dev/templates/d23257f91141/ pour Bot Grader) et BuyBotHub (lot du 24/12, relu le 25/12). Auteurs : Bot Grader par **ZeroTemp (@zerotemp_ai, zerotemp.ai)** ; Blast Radius Audit par **Ryno (@RyanJLevy)**.
- **Métier couvert** : gouvernance / qualité d'une flotte d'agents — le « contrôle technique » des bots.
- **Ce qu'ils font concrètement** :
  - *Bot Grader* : évaluateur **hebdomadaire en lecture seule** qui audite les bots Grok Bot actifs à partir des **transcriptions vérifiables et des journaux d'exécutions planifiées** : erreurs silencieuses, exécutions manquées, bruit inutile. Livrable : un rapport privé en langage clair, avec tableau de bord de la flotte, graphiques de santé actionnables, détail repliable par bot et **prompts d'amélioration copiables**.
  - *Blast Radius Audit* : note **sur 100** le « rayon de dégâts » de l'installation : ce que les bots pourraient **envoyer, dépenser, publier, supprimer ou fuiter sans un oui** de l'utilisateur. Il tourne en lecture seule, montre les **3 fuites principales**, et ne change rien tant que l'utilisateur ne dit pas « fix it ».
  - En appoint le même jour : *Bot Keeper* (@Biggs237) — revue mensuelle de l'équipe (chevauchements, bots morts, routines cassées, mémoire périmée), liste de correctifs classée à approuver.
- **Méthode et garde-fous** : lecture seule par défaut pour les deux principaux ; chez Bot Grader, l'envoi des prompts recommandés aux autres bots existe mais uniquement via un **circuit validé (approval-gated)**, en lot ou un par un ; chez Blast Radius, aucune correction sans l'ordre explicite « fix it ». C'est exactement la discipline « vérifier l'état réel avant d'annoncer » appliquée aux agents eux-mêmes.
- **Accès** : templates Grok Bot publics, **gratuits sur Grok** selon BuyBotHub (« Free on Grok ») ; un abonnement donnant accès à Grok Bot reste nécessaire côté xAI.

**Évaluation**
- (a) **Utile pour** : directement pour l'équipe maison de Wilco — 11 agents (Atlas, Data, Socrate, Aimant…), des routines quotidiennes, et un précédent réel : la journée du 23/12 où les routines se sont tues sans alerte. Un Bot Grader maison qui signale « exécution manquée / erreur silencieuse » avant que Wilco ne s'en aperçoive répond à un manque constaté, pas théorique. Blast Radius formalise de son côté l'audit des permissions de chaque agent (qui peut envoyer, publier, dépenser).
- (b) **Adoptable chez nous** : comme **méthode à reconstruire chez nous, pas comme template à importer** — nos agents ne vivent pas dans Grok Bot, les transcriptions Grok ne sont donc pas accessibles à ces bots. La fiche de poste est copiable en une semaine : score de flotte hebdo, contrôle des exécutions planifiées, top 3 des permissions dangereuses. Aucune installation.
- (c) **Potentiel de revente** : **fort et nouveau**. Toute PME qui déploie 3-4 agents posera la question « qui vérifie les agents ? » — un « audit de flotte » (état des lieux + note de rayon de dégâts + correctifs validés) est une prestation d'entrée propre pour l'offre Skyvant Agents, avant même de vendre un agent de plus.

**Verdict : à adopter comme méthode (rôle d'auditeur de flotte à créer chez nous), à vendre comme prestation d'audit.**

## 2. 21st — la couche « Taste » qui donne le goût design aux agents de code (relancé le 23/12, n° 1 Product Hunt le 24/12/2026)

- **Source** : Product Hunt du 24/12/2026, **n° 1 du jour avec 218 points** (classement HuntMonitor relu le 25/12) ; relance annoncée le 23/12 par le cofondateur Serafim Korablev, vidéo reprise par Y Combinator le 24/12 ; prix et fonctions recoupés par trois récaps indépendants du 24-25/12 (AiPost, Dealroom, 23daily).
- **Métier couvert** : design d'interface pour agents de code — ce n'est pas un agent métier, c'est la couche de références que l'agent lit **avant** de dessiner.
- **Ce qu'il fait concrètement** : trois pièces. **Inspiration** : un flux de composants, pages, vidéos, icônes et thèmes, dont les parcours d'écran de **139 applications réelles**, au-dessus d'une bibliothèque de **12 000+ composants**. **Taste** : par projet, on sauvegarde les pièces qu'on aime **avec la raison écrite en langage clair** (quoi préférer, quoi éviter) — et l'agent connecté lit ce Taste avant de concevoir. **Canvases** : l'agent dessine plusieurs directions côte à côte, avec versions, commentaires épinglés et lien partageable. Un « Design Bug Bot » note en plus les changements d'interface dans les pull requests. Connexion à Claude Code, Codex, Cursor et VS Code via MCP.
- **Méthode et garde-fous** : 21st a **supprimé ses propres commandes de génération d'UI** — c'est l'agent de l'utilisateur qui dessine, donc le travail sur canvas ne consomme **aucun crédit 21st** ; les notes apprises pendant le travail restent **sur la machine locale**, hors Git, seul un petit fichier de lien (`.21st/project.json`) vit dans le dépôt. Limites déclarées : pas d'import Figma à ce jour ; les anciennes clés API (Magic MCP) ont été réinitialisées lors de la migration — tout branchement ancien est à refaire.
- **Accès** : **Starter gratuit** (2 projets, Taste, canvases, 2 déblocages de composants/jour, 5 revues du Design Bug Bot offertes) ; **Professional : 15 $/éditeur/mois, 45 $/trimestre, ou 120 $/an (10 $/mois)**.

**Évaluation**
- (a) **Utile pour** : c'est la version produit de la règle maison de Wilco « modèle d'abord » — au lieu de réexpliquer à chaque construction ce qu'est une belle page (modèles MUTO ONE, Evoke/Flow, Mellow…), le Taste les stocke **avec le pourquoi**, et l'agent de code le relit avant chaque page, pour Skyvant, Premier Ordre et les boutiques. Le canvas à commentaires répond aussi au va-et-vient actuel des validations visuelles.
- (b) **Adoptable chez nous** : à tester sur le **palier gratuit uniquement** (2 projets suffisent pour un essai, p. ex. une boutique), après audit du branchement MCP comme pour tout outil tiers — la commande d'installation unique ne doit pas être lancée à l'aveugle. Le principe, lui, est déjà adoptable sans l'outil : formaliser nos modèles de référence en fichiers « Taste » par projet, relus avant chaque construction.
- (c) **Potentiel de revente** : moyen en direct (clientèle technique), réel en différenciation — pour l'offre « outil IA accompagné » de Skyvant, livrer au client un Taste de sa marque (références + raisons) que ses futurs agents reliront est un livrable tangible qui justifie une partie du prix.

**Verdict : à surveiller et tester en gratuit après audit ; le principe « références + raisons, lues avant de générer » est à adopter tout de suite dans nos propres constructions.**

## 3. Site Persona Tester — par Shayan (Grok Bot, 25/12/2026)

- **Source** : BuyBotHub, lot du 25/12 (fiche détaillée relue le 25/12 : https://www.buybothub.com/grok/bots/site-persona-tester-by-shayan) ; auteur **Shayan** (même auteur que Bot Backup, lot du 24/12).
- **Métier couvert** : assurance qualité (QA) de sites web par personas visiteurs.
- **Ce qu'il fait concrètement** : il teste un site — le sien ou un site qu'on a le droit de tester — **avec des personas de visiteurs, sur ordinateur et sur téléphone**, et rend un **rapport de bugs priorisé avec captures d'écran**, plus l'**export de tests Playwright** rejouables. Le livrable n'est donc pas une opinion : ce sont des captures et des tests qu'on peut relancer après correction.
- **Méthode et garde-fous** : périmètre annoncé honnête (« websites you own or may test » — uniquement des sites qu'on possède ou qu'on est autorisé à tester) ; BuyBotHub rappelle pour ce template comme pour les autres de lire ce que le bot fera et de vérifier ses routines avant de les activer. Aucun chiffre de fiabilité publié : la qualité réelle reste à éprouver.
- **Accès** : template Grok Bot public, **gratuit sur Grok** selon BuyBotHub ; abonnement donnant accès à Grok Bot nécessaire côté xAI.

**Évaluation**
- (a) **Utile pour** : le point faible récurrent de nos livraisons — pages présentées avant vérification dans le rendu réel. Un passage « personas bureau + mobile, captures à l'appui » avant de montrer une page Skyvant, Premier Ordre ou une boutique à Wilco (ou à un client) industrialise le contrôle que Jean fait à la main.
- (b) **Adoptable chez nous** : comme **checklist de recette, pas comme installation** — nos sites ne sont pas testables depuis Grok Bot avec nos accès ; en revanche la méthode (2-3 personas par boutique, parcours mobile d'abord, captures, tests rejouables) est transposable à nos propres contrôles dès maintenant. Le template lui-même : à ne brancher sur aucun site client sans audit.
- (c) **Potentiel de revente** : réel en appoint — un « rapport QA personas » (captures mobile/bureau, bugs priorisés) joint à la livraison d'un site ou d'un outil IA Skyvant est un livrable visible qui matérialise le niveau professionnel vendu.

**Verdict : à vendre comme livrable d'appoint et à copier comme méthode de recette ; pas d'installation.**

---

## Écartés après vérification (pour ne pas faire de bruit)

- **jcurbelo/agent-seed** (GitHub, relu en entier le 25/12) : kit de démarrage « assistant qui s'améliore tout seul », tout en Markdown (AGENTS.md, index, limites de taille, script anti-secrets, MIT, gratuit). Séduisant sur le papier, mais **dépôt créé en mars 2026** (pas une nouveauté du 24/12 — seule une version y a été publiée le 24/12 à 17 h 59), **9 étoiles, 5 commits** : trop petit pour être une référence, et son architecture est déjà celle de notre propre installation, en moins complet. À ne pas re-signaler comme neuf.
- **Video Edit Lab — par @MercyDeGreat** (Grok Bot, 25/12, 7 signets X sur BotShelf, le plus remarqué du jour) : promet d'étudier les montages viraux TikTok/YouTube/X « image par image, avec 26 compétences spécialisées » pour produire storyboards, plans de montage et vidéos finies. La fiche détaillée ne donne **aucun garde-fou, aucune méthode vérifiable** au-delà de cette phrase, et exige les comptes YouTube/TikTok de l'utilisateur. Sujet en plein dans le périmètre d'Aimant/Figélia, mais promesse non étayée : **à surveiller**, pas à retenir ce jour.
- **Business Bookkeeping — par @djminkster** (Grok Bot, 25/12) : tient le livre de l'entreprise et le registre des abonnements, rapproche les reçus des transactions banque/carte/**Stripe**. Pertinent pour Skyvant sur le papier, mais description d'une ligne, aucun garde-fou publié, accès bancaire/Stripe à accorder à un template inconnu : écarté, à revoir seulement si une fiche détaillée paraît.
- **Kranz — par Michael** (Grok Bot, 25/12) et **Bot Keeper** (24/12) : cousins du candidat n° 1 (audit quotidien d'usage / revue mensuelle) — couverts par le duo retenu, à ne pas re-signaler séparément.
- **Kick A$$ Bot Builder — par Krste** (partagé le 23/12, 10 signets X) : architecte de bots Grok (conception, audit, routines, passations multi-bots) — sérieux, mais partagé le 23/12, donc dans la fenêtre du passage précédent, et redondant avec le candidat n° 1 du jour.
- **Product Hunt 24/12, reste du plateau** (n8n Werk, espace de travail open source pour agents de code ; Railway Express, copies d'environnement cloud par agent ; Floo Agent Computers, machines d'exécution pour agents) : de l'infrastructure autour des agents de code, pas des agents métier du niveau Atlas/Data/Socrate.
- **Reste des lots des 24-25/12** (108 + 37 bots : séries lifestyle de John, X Financial Scanner, Cashback Bot, Accountant pour LLC locatives US, Invoice Helper v0.3.0…) : génériques, calibrés US, ou déjà couverts par les agents maison. X Financial Scanner (lecture seule, marchés) est noté dans l'état pour Premier Ordre, sans fiche : Data Intelligence couvre déjà ce poste.
