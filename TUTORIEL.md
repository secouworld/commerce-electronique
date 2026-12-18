# Tutoriel : tester un catalogue de commerce en ligne sans paiement

Le fichier [catalogue-demo.html](examples/catalogue-demo.html) est un petit
prototype statique et local. Il permet de tester une recherche, un filtre et
un panier fictif. Il n’enregistre rien, ne contacte aucun serveur et ne passe
pas de commande.

**Coût :** aucun service ou abonnement requis pour ouvrir la démonstration.
**Vérification des sources :** 2026-12-18.

## Essayer la démonstration

1. Télécharger ou cloner ce dépôt et ouvrir
   `examples/catalogue-demo.html` dans un navigateur moderne.
2. Saisir `carnet` dans la recherche et vérifier que seul le carnet de
   démonstration reste affiché.
3. Choisir une catégorie, puis ajouter un ou plusieurs articles au panier.
   Le compteur et le total utilisent uniquement des prix fictifs.
4. Cliquer sur **Vider le panier**, tester un terme sans résultat et vérifier
   le message accessible aux lecteurs d’écran.
5. Modifier le tableau `products` dans le fichier pour tester d’autres
   exemples. Utiliser uniquement des textes, images et prix que vous avez le
   droit d’utiliser.

## Passer du prototype à une étude de boutique

1. Compléter la [fiche catalogue](docs/fiche-catalogue.md) avant de saisir
   les détails d’un produit.
2. Établir séparément les coûts éventuels : domaine, hébergement, extensions,
   taxes et frais de paiement. La gratuité du code n’implique pas que
   l’exploitation d’une boutique soit gratuite.
3. Pour étudier une plateforme réelle, consulter la documentation officielle
   de [WooCommerce](https://woocommerce.com/document/build-online-store/) et
   de ses rubriques sur les produits, paiements et commandes. Ne pas activer
   de paiement réel pour un test.
4. Pour une démonstration fonctionnelle de plateforme open source avec
   données fictives, consulter le [tutoriel Saleor de ce projet](https://github.com/secouworld/commerce-vente/blob/main/TUTORIEL.md).
5. Avant toute boutique réelle, vérifier la législation et les obligations
   applicables au pays, la sécurité, l’accessibilité, la protection des
   données, les retours, la fiscalité et les licences des contenus. Ce dépôt
   n’est pas un conseil juridique ni un système de vente prêt à produire.

## Limites

- Le panier ne crée aucune commande et disparaît au rechargement.
- Il n’y a pas de stock, de base de données, de compte, de paiement ni
  d’administration.
- Les trois articles et leurs prix sont des exemples inventés.
- Aucun service externe ni contenu commercial n’est inclus.

## Sources

- [WooCommerce : construire une boutique en ligne](https://woocommerce.com/document/build-online-store/) — étapes de mise en place, consulté le 2026-12-18.
- [Documentation WooCommerce : paiements](https://woocommerce.com/documentation/woocommerce/payments/) — passerelles et contexte d’usage, consultée le 2026-12-18.
- [Saleor](https://github.com/saleor/saleor) — projet open source documenté séparément dans [RESSOURCES.md](RESSOURCES.md); coûts d’hébergement et de paiement à vérifier.
