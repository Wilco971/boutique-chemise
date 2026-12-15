# Récapitulatif — site EPI BTP (catalogue SAFETYBOY)

Extraction du 15/12/2026 à partir du catalogue « SAFETYBOY CATALOG.pdf » (48 pages). Les prix du catalogue n'ont été repris nulle part, ni sur le site ni dans les données.

## Produits extraits par famille

| Famille | Produits | Adresse |
|---|---:|---|
| Chaussures de sécurité | 53 | `/chaussures-de-securite/` |
| Vêtements de travail et haute visibilité | 66 | `/vetements-de-travail/` |
| Gants de protection | 40 | `/gants/` |
| Protection de la tête | 17 | `/casques/` |
| Protection des yeux et du visage | 16 | `/lunettes-et-masques/` |
| Protection auditive | 14 | `/protection-auditive/` |
| Protection respiratoire | 10 | `/protection-respiratoire/` |
| Protection antichute | 9 | `/protection-antichute/` |
| Combinaisons de protection | 2 | `/combinaisons-de-protection/` |
| Signalisation de chantier | 11 | `/signalisation/` |
| **Total** | **238** | |

Les fiches en double dans le catalogue (même référence, mêmes caractéristiques, coloris différents) ont été regroupées en une seule fiche avec plusieurs photos : YL1850, YL1870, YL1401, YL1402, YL1406, YP1401, YL1010, YL1012, YL1015, YL1102 et YL1124 (cuir).

## Pages créées

258 pages HTML : accueil, catalogue complet avec recherche, 10 pages famille, 238 fiches produit, panier-devis, confirmation de demande, À propos, Contact, Mentions légales, CGV, Confidentialité et page 404. Plus `sitemap.xml` et `robots.txt`.

## Informations à compléter

### Réglages du site (`data/site.json`)

- Nom de la boutique : « EPI BTP » est un nom provisoire (`nom_boutique`).
- Champs « [À COMPLÉTER] » : `contact.email`, `contact.telephone`, `contact.adresse`, `contact.horaires`, `societe.raison_sociale`, `societe.forme_juridique`, `societe.capital`, `societe.siege`, `societe.siret`, `societe.rcs`, `societe.tva`, `societe.directeur_publication`, `societe.hebergeur`.
- Réception des demandes de devis : ni adresse e-mail ni service de formulaire configuré (`contact.email` ou `formulaire_devis.endpoint`). Tant que ce n'est pas fait, la page de confirmation affiche « l'envoi n'est pas encore configuré ».
- Adresse publique provisoire : https://wilco971.github.io/boutique-chemise/epi-btp/ (à changer avec le nom de domaine).

### Pages légales (brouillons)

- Mentions légales : identité de l'éditeur, directeur de la publication, hébergeur.
- CGV : clientèle visée, validité des devis, prix HT ou TTC et frais, modalités de paiement et taux des pénalités, livraison et transfert des risques, réclamations et retours, garantie commerciale, limitation de responsabilité, réserve de propriété, tribunal compétent.
- Confidentialité : destinataires des données et durée de conservation.
- À propos : présentation de l'entreprise.
- Ces textes sont des brouillons : à faire valider par un professionnel du droit avant la mise en ligne.

### Fiches produit

- **Prix** : les 238 produits sont en « Prix sur demande » (`prix_ht` vide dans `data/products.json`).
- **Sans référence imprimée** (49 fiches, affichées « Réf. à compléter ») :
  - Chaussures de sécurité : Chaussure de sécurité IMPULSE FOAM
  - Vêtements de travail et haute visibilité : Veste de sécurité haute visibilité ×4, Ensemble de travail Conti ×3, Ensemble Conti ×3, Blouse de travail, Combinaison de travail à bandes réfléchissantes, Combinaison de travail, Combinaison ignifugée haute visibilité, Combinaison ignifugée, Combinaison de travail haute visibilité, Veste de pluie (Raincoat), Poncho de pluie, Manteau de pluie long ×2, Manteau de pluie long à bandes réfléchissantes, Ensemble de pluie (veste et pantalon) ×8
  - Protection de la tête : Casque de travail en hauteur avec visière (Height Endurance), Casque de travail en hauteur à large bord (Height Endurance), Casque de sécurité ×4, Casque de sécurité à large bord ×2
  - Signalisation de chantier : Ruban de signalisation (rubalise), Bâton lumineux LED, Lampes de signalisation, Miroir de circulation, Grillage de signalisation, Cônes de signalisation, Balises de signalisation, Barre d'extension pour cônes, Trousse de premiers secours, Griffes de grimpe, Chaîne plastique de signalisation
- **Conditionnement absent** (38 fiches) : Balises de signalisation, Barre d'extension pour cônes, Bâton lumineux LED, Casque de sécurité à large bord, Casque de travail en hauteur avec visière (Height Endurance), Casque de travail en hauteur à large bord (Height Endurance), Chaussure de sécurité IMPULSE FOAM, Chaîne plastique de signalisation, Cônes de signalisation, Griffes de grimpe, Grillage de signalisation, Lampes de signalisation, Miroir de circulation, Ruban de signalisation (rubalise), Trousse de premiers secours, Veste de pluie (Raincoat), YL11000, YL1101, YL1370, YL1371, YL1372, YL1373, YL1380, YL1380-1, YL1385, YL1386, YL1387, YL1600, YL1620, YL1621, YL1623, YL1624, YL1625, YL1626, YL1627, YL1628, YL1631_6001.
- **Tailles non imprimées** (8 fiches) : Casque de travail en hauteur avec visière (Height Endurance), Casque de travail en hauteur à large bord (Height Endurance), Chaussure de sécurité IMPULSE FOAM, YL1370, YL1385, YL1387, YL1512, YL1514.
- **Matière non imprimée** (42 fiches) : Balises de signalisation, Barre d'extension pour cônes, Bâton lumineux LED, Casque de travail en hauteur avec visière (Height Endurance), Casque de travail en hauteur à large bord (Height Endurance), Chaussure de sécurité IMPULSE FOAM, Chaîne plastique de signalisation, Cônes de signalisation, Griffes de grimpe, Grillage de signalisation, Lampes de signalisation, Miroir de circulation, Ruban de signalisation (rubalise), Trousse de premiers secours, YL11000, YL1380-1, YL1500, YL1501, YL1502, YL1503, YL1540, YL1542, YL1544, YL1555, YL1621, YL1623, YL1624, YL1625, YL1626, YL1627, YL1628, YL1631_6001, YL1651, YL1656, YL1657, YL1660, YL1661, YL1664, YL1670, YL1671, YL1672.
- **Aucune norme imprimée** (12 fiches) : Balises de signalisation, Barre d'extension pour cônes, Bâton lumineux LED, Chaîne plastique de signalisation, Cônes de signalisation, Griffes de grimpe, Grillage de signalisation, Lampes de signalisation, Miroir de circulation, Ruban de signalisation (rubalise), Trousse de premiers secours, YL1380-1.
- Pour masquer ces lignes « À compléter » au lancement : `"masquer_a_completer": true` dans `data/site.json`, puis régénérer.

## Incohérences relevées dans le catalogue (à vérifier avec le fournisseur)

- Casques (p. 26) : 6 casques ont une référence imprimée incomplète « YL15- » et un tableau qui indique YL1539 (probable erreur de mise en page) ; fiches affichées « Réf. à compléter »
- YL1952 (p. 5) : l'étiquette indique S3/SRA mais la ligne « Degree » indique S3/SRC HRO (classe reprise : S3/SRC HRO)
- YP5203 (p. 8) : l'étiquette indique S1P mais la ligne « Degree » indique S1 / SRC (classe reprise : S1 / SRC)
- YL1423 (p. 15) : la référence YL1423 apparaît deux fois (p. 15 en polyester tricot, p. 16 en polyester maille/mesh) : deux fiches créées
- YL1512 (p. 27) : le tableau de la fiche YL1512 indique la référence YL1539 (probable erreur de mise en page)
- YL1514 (p. 27) : le tableau de la fiche YL1514 indique la référence YL1539 et la matière ABS (probable erreur de mise en page)
- YL1540 (p. 30) : la référence YL1540 est imprimée pour deux produits différents (lunettes p. 30 en haut à gauche et surlunettes p. 30 en bas)
- YL1555 (p. 31) : le texte de la fiche YL1555 (« style wayfarer pour femmes ») ne semble pas correspondre à la photo (lunettes à écran teinté)
- YP0023 (p. 31) : le texte de la fiche YP0023 (branches en nylon bleu) ne semble pas correspondre à la photo (masque intégral à écran teinté)
- YL1660 (p. 33) : le texte des fiches YL1660, YL1661 et YL1664 reprend celui des bouchons (« classe 5, 26 dB, emballé individuellement… »)
- YL1631_6001 (p. 34) : la cartouche porte l'étiquette « YL1631 » sur la photo et « YL1631_6001 » dans le tableau
- YL1600 (p. 34) : le tableau du masque YL1600 cite aussi « YL1623 » (classe 2, quantité 400), référence déjà utilisée pour un masque FFP2 p. 35
- YL1627 (p. 35) : le tableau des fiches YL1626, YL1627 et YL1628 indique le code « VIC821P1 »
- YL1101 (p. 37) : le gant YL1101 n'a pas de conditionnement imprimé
- YP5202 (p. 37) : la référence YP5202 est aussi celle d'une chaussure (p. 8 ou 9) : deux fiches distinctes
- YP5201 (p. 37) : la référence YP5201 est aussi celle d'une chaussure (p. 8 ou 9) : deux fiches distinctes
- YL1001 (p. 38) : la référence YL1001 est imprimée pour trois gants différents (p. 38 latex crêpé, p. 40 picots rouges, p. 40 coton nitrile) : trois fiches créées
- Gants (p. 38 à 41) : le badge « ANSI CUT LEVEL A5 » figure sur toutes les fiches gants des p. 38 à 41, y compris des gants nylon/latex simples (probable gabarit) : à confirmer avant toute mise en avant
- YL1013 (p. 38) : YL1013 : étiquette « Latex » mais enduction « nitrile » imprimée
- YL1124 (p. 40) : la référence YL1124 est imprimée pour un gant à picots (p. 40) et pour un gant en cuir (p. 41) : deux fiches créées
- YI1001 (p. 40) : référence imprimée « YI1001 » (avec un I) : à vérifier
- YL1370 (p. 42) : harnais et longes p. 42-43 : conditionnement non imprimé
- YL1380-1 (p. 43) : YL1380-1 : matière, résistance et norme non imprimées
- YL11000 (p. 45) : la référence YL11000 est imprimée pour deux combinaisons différentes (jaune et blanche) : deux fiches créées ; conditionnement non imprimé

## Choix faits sans te demander

- **Nom et identité** : le site s'appelle provisoirement « EPI BTP » et présente SAFETYBOY comme la marque des produits, pas comme l'éditeur du site. Aucune coordonnée du fournisseur (site web, adresse, QR code, réseaux sociaux du catalogue) n'est reprise.
- **Familles** : les 6 familles demandées, puis dans l'ordre du catalogue : protection respiratoire, antichute, combinaisons de protection, signalisation de chantier.
- **Noms des produits** : le catalogue ne donne que des références ; chaque nom est composé à partir des données imprimées (ex. « Chaussure de sécurité S3, cuir Barton action »). Les descriptions reprennent les caractéristiques imprimées, sans rien ajouter.
- **Conditionnement** : « 1 Pairs / 100 Boxes » est lu « 100 par carton », « 12 PCS / 25 Boxes » est lu « 12 pièces par boîte, 25 boîtes par carton », « 12 Pairs/Bag 360 Pairs/CTN » est lu « 12 paires par sachet, 360 paires par carton ».
- **Badge ANSI A5 des gants** : affiché dans le tableau de la fiche avec la mention « à confirmer », jamais dans les pastilles de normes ni dans le bandeau Normes.
- **Normes** : seules les normes et marquages imprimés sur la fiche du produit (ou en tête de sa gamme) sont repris ; les pictogrammes génériques des en-têtes de page ne sont pas attribués aux produits.
- **Photos** : recadrées depuis les pages du PDF, fond blanc nettoyé ; visuels détourés pour l'accueil. Les photos d'ambiance et de mannequins ne sont pas utilisées.
- **Demande de devis** : pas de paiement en ligne. La sélection est gardée dans le navigateur du visiteur ; l'envoi se fait par e-mail (bouton qui ouvre la messagerie) ou par un service de formulaire si son adresse est renseignée.
- **Polices** : Barlow et Barlow Condensed hébergées avec le site (aucun appel à Google Fonts).

## Avant de vendre

Les normes affichées reprennent le catalogue du fabricant. Pour vendre des EPI dans l'Union européenne, demande au fournisseur la déclaration UE de conformité de chaque produit et, pour les EPI de catégorie II et III (casques, harnais, protection respiratoire, combinaisons chimiques…), l'attestation d'examen UE de type délivrée par un organisme notifié (règlement (UE) 2016/425).
