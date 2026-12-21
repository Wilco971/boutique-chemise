# Lien X — @cnemalek : 20 dépôts open source pour transformer une IA en analyste de marchés

- **Source** : post X de @cnemalek (56 593 abonnés), 20/12/2026 21:39 UTC, en arabe — https://x.com/cnemalek/status/2134765665890488543
- **Partagé par Wilco le 21/12/2026 au soir** avec consigne : « analyse ce lien et prends ce qui est bon » (contexte : agents de trading). Post lu en entier via l'API publique : 32 421 vues, 580 signets ; une vidéo de 50 s l'accompagne.
- **Pertinence : finances de Wilco (classement ETF mensuel, agent Data Intelligence) — tri ci-dessous.**

## Le contenu : 20 dépôts GitHub en 4 familles

1. **Données et prix** : pandas, binance-public-data, coinbase-advanced-py, FinanceDataReader, pybit.
2. **Recherche et analyse** : scipy, FinancePy, finta (indicateurs techniques), Qbot (recherche de stratégies, backtests locaux), tsfresh.
3. **Modèles IA** : CatBoost, MLForecast, Time-Series-Library, Gymnasium (apprentissage par renforcement), Keras.
4. **Agents IA** : ADK-Python (Google), Haystack, GPT Researcher, CAMEL, MetaGPT.

L'auteur précise lui-même : les résultats ne garantissent aucun profit, tester avant tout argent réel. Le « prompt complet » est en commentaire contre engagement (appât classique).

## Le tri pour Wilco

**À PRENDRE (utile tout de suite, faible risque)**
- **pandas + scipy** : le socle de calcul du classement ETF mensuel (rendements, volatilité, momentum) — le job `classement-etf-mensuel` (premier passage le 01/01/2027) doit s'appuyer dessus plutôt que sur des calculs ad hoc.
- **finta** : indicateurs techniques (RSI, MACD, bandes) calculés proprement — utile pour les relevés chiffrés de Data Intelligence et le contenu éducatif Premier Ordre (jamais comme signal d'achat personnalisé).
- **GPT Researcher** : piste pour les scans de marché autonomes de Data Intelligence — à auditer avant tout usage, comme tout outil tiers.

**À ÉCARTER (et pourquoi)**
- **Qbot, MLForecast, Time-Series-Library, Gymnasium, Keras, CatBoost** : prédiction de prix et trading algorithmique. La stratégie de Wilco est un momentum mensuel sur ETF, décidé par lui — pas de bot de trading, pas de modèle prédictif présenté comme fiable. Complexité énorme, gain non prouvé, risque de fausse confiance.
- **pybit, coinbase-advanced-py, binance-public-data** : API d'exécution/places crypto. Binance France ferme le 31/12/2026 ; aucun ordre automatisé sur ses comptes — Wilco valide et transmet lui-même.
- **FinancePy, tsfresh, FinanceDataReader** : hors sujet (pricing d'options/obligations ; extraction de features ; données centrées Corée) pour un portefeuille ETF UCITS européens.
- **CAMEL, MetaGPT, ADK-Python, Haystack** : frameworks d'agents généralistes — l'équipe d'agents de Wilco existe déjà (Atlas, Data Intelligence, Socrate…) ; pas de valeur ajoutée démontrée.

## Application décidée
Le classement ETF mensuel du 01/01/2027 utilisera pandas/scipy (et finta si un indicateur sert le classement) pour ses calculs. Rien n'est installé sans l'audit de sécurité habituel.
