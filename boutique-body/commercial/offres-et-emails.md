# CurveSonnet · offres et e-mails US

Version de travail. Aucun envoi, achat ou encaissement. Les gabarits ci-dessous sont en anglais américain. Les valeurs entre doubles accolades proviennent de la future plateforme de commerce.

## Catalogue et règles

La [matrice de stock](variantes.csv) réunit les 54 variantes, soit deux coupes, trois teintes et neuf tailles du XS au 5XL. Les quantités restent vides tant que le stock physique n’a pas été vérifié. Utiliser cet export comme modèle d’import. Le générateur le reconstruit à chaque exécution, conserver les quantités réelles dans le système de gestion du stock.

| Offre | Prix US avant taxes | Présentation |
|---|---:|---|
| The Backless Bodysuit | $39.99 | Produit d’entrée. Bretelles fines, dos échancré et coupe string. À montrer sous une robe dos nu. |
| The High-Back Bodysuit | $39.99 | Plus couvrant, à présenter avec son propre soutien-gorge. Confirmer la construction sur échantillon. |
| Deux pièces du même modèle | $69.99 | Deux teintes au choix, une seule taille. Livraison standard US offerte. |

La remise du lot vaut $9.99 sur deux unités au prix courant de $79.98. La maquette reprend « Save $10* » avec la précision chiffrée immédiate. Pour une campagne payante, préférer « Two for $69.99 with free U.S. shipping » ou indiquer $9.99 exactement. Le prix de comparaison de $54.99 et l’économie de $15 doivent avoir une justification documentée sur chaque modèle avant diffusion. Si cette justification manque, supprimer l’ancre et son économie. Ne déclencher « Most Popular » que si le lot est effectivement premier sur une période représentative.

Le seuil de gratuité s’applique après remise, avant taxes. Le panier conserve des lignes distinctes. Les lots sont choisis explicitement. Les prix et la disponibilité devront être recalculés côté serveur. Les deux SKU doivent pouvoir être réservés ensemble. En cas de retour partiel, proposition à approuver et à communiquer avant commande, répartir les cents en $35.00 et $34.99 selon l’ordre des articles. Ne jamais dépasser le total payé. Les échanges de taille sont gratuits dans les 60 jours suivant la livraison. Le remboursement reste une option pour les articles éligibles.

**Élargissement.** Commencer par vérifier le taux d’échange par coupe, teinte et taille. Si les clientes associent les deux coupes et que les stocks le permettent, tester un duo mixte dos nu / dos haut. Tester ensuite des tons additionnels en lumière du jour, puis une rotation trois pièces. Recalculer les coûts réels de port, retours et disponibilité avant de chiffrer une nouvelle offre. Aucune option payante ni inscription automatique.

**Avant ouverture.** Confirmer les délais de préparation et de transit, zones et frais sous le seuil, frais de retour pour remboursement, traitement des frais initiaux, délai du remboursement, adresse de retour, forme de la protection hygiénique et procédure SAV. Aligner la [page client](../public/shipping.html), le paiement et les réponses support.

Les [quatre gabarits HTML](emails) utilisent le [logo pour courriel](../branding/logo-email.png) à 240 px de large. Joindre ce PNG en ligne avec l’identifiant de contenu `curvesonnet-logo` à chaque message avant l’envoi. Les variables doivent être échappées par la plateforme, les URL validées et les conditions de déclenchement testées.

## 1. Confirmation de commande

Déclencheur unique après validation effective de la commande et du paiement. Dédupliquer par identifiant de commande.

**Subject** — We’ve received your order #{{order_number}}

**Preview** — Check your shades, sizes and delivery address.

![CurveSonnet](../branding/logo-email.png)

Hi {{first_name}},

Thanks for choosing CurveSonnet. We’ve received your order and will email you when it ships.

{{items_with_style_shade_size_quantity_and_line_total}}

Subtotal {{subtotal}} · Shipping {{shipping}} · Tax {{tax}}<br>
**Total paid {{total_usd}}**

Ship to {{shipping_address}}<br>
Estimated delivery {{delivery_window}}

[View order]({{order_url}})

See a size or address that needs changing? Reply right away. We’ll check whether we can update it before it ships.

With care,<br>
The CurveSonnet team

## 2. Expédition

Déclencher après remise effective du colis au transporteur. Répéter uniquement pour les expéditions distinctes.

**Subject** — Your CurveSonnet order is on its way

**Preview** — Track package {{package_number}} from our U.S. shipping location.

![CurveSonnet](../branding/logo-email.png)

Hi {{first_name}},

{{carrier}} has your package for order #{{order_number}}.

{{shipped_items}}<br>
Tracking number {{tracking_number}}<br>
Estimated arrival {{carrier_estimate}}

[Track my package]({{tracking_url}})

When it arrives, try your bodysuit on over underwear. Leave the tags and hygiene seal in place while you check the fit. You have 60 days from delivery to request a free size exchange or a refund on an eligible return.

[Read the fit guarantee]({{returns_url}}) · Reply here if you need help.

The CurveSonnet team

## 3. Demande d’avis

Proposition à J+10 après livraison confirmée. Uniquement pour de vraies commandes et selon la base légale applicable. Suspendre pendant un litige en cours, reprendre après résolution quel qu’en soit le résultat. Solliciter toutes les notes.

**Subject** — How did your {{style}} fit?

**Preview** — Your sizing notes can help the next person choose.

![CurveSonnet](../branding/logo-email.png)

Hi {{first_name}},

Did you reach for your bodysuit under jeans, a dress or something else? Tell us how it felt standing, sitting and moving. Would you choose the same size again?

[Share an honest review]({{verified_review_url}})

All feedback is welcome. Photos and fit details are optional. We’ll ask before using your content in a campaign.

If you need a different size or want to request a refund, [get help here]({{returns_url}}).

The CurveSonnet team

{{business_name_and_postal_address}} · [Email preferences]({{preferences_url}}) · [Unsubscribe]({{unsubscribe_url}})

## 4. Panier abandonné

Une seule relance proposée, quatre heures après abandon. Nécessite une adresse obtenue licitement, l’autorisation requise et une fonction de désabonnement. Exclure les commandes finalisées, retraits d’accord et variantes indisponibles. La maquette ne collecte aucune adresse. Le lien sécurisé doit expirer et recalculer prix et disponibilité.

**Subject** — Still deciding on a size?

**Preview** — Compare your waist and hip measurements before you choose.

![CurveSonnet](../branding/logo-email.png)

Hi {{first_name}},

You were looking at {{style}} in {{shade}}. If you’re between sizes, go up. You can compare bust, waist and hip ranges in inches or centimeters on the product page.

[Return to my bag]({{restore_url}}) · [Check my size]({{size_url}})

Your bag doesn’t reserve stock. Eligible orders include our 60-Day Fit Guarantee with a free size exchange or a refund.

The CurveSonnet team

This is a promotional email from {{business_name_and_postal_address}}. [Unsubscribe]({{unsubscribe_url}})

---

Tester les montants à deux décimales, accents des prénoms, variantes multiples, lots, envois séparés, liens expirés, rendu texte simple et mobile. Prévoir des formulations de secours si prénom ou estimation manquent. Ne jamais inclure les mesures privées de la cliente.
