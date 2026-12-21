# Import d'un flux de produits affilies

Ce depot ne contient pas de catalogue reel. Le script `scripts/import_feed.py`
transforme un fichier CSV de produits affilies en catalogue par categorie.

## Avant de commencer

1. Obtenir l'approbation du compte d'affiliation aupres du programme choisi.
2. Recuperer le flux de produits officiel fourni apres approbation.
3. Ne jamais moissonner un site: cela peut violer ses conditions d'utilisation.

## Format du CSV

Colonnes obligatoires: `nom`, `categorie`, `prix`, `devise`, `lien_affilie`.
Colonnes facultatives: `identifiant`, `image`, `description`.

## Utilisation

```
python scripts/import_feed.py data/exemple-flux.csv --out build
```

Le script ecrit `build/catalogue.json` et un fichier par categorie dans
`build/categories/`. Les lignes invalides sont ignorees et listees.

## Mention a afficher

Sur tout site qui affiche ces produits, indiquer clairement que les liens sont
des liens affilies et qu'une commission peut etre versee.

## Etat

Les donnees de `data/exemple-flux.csv` sont fictives. Le projet n'est pas une
boutique en production.
