#!/usr/bin/env python3
"""Importe un flux CSV de produits affilies et genere un catalogue par categorie.

Aucun moissonnage de site: le fichier d'entree doit provenir d'un programme
d'affiliation dont le compte est approuve (flux produits officiel).

Usage:
    python scripts/import_feed.py data/exemple-flux.csv --out build
"""
import argparse
import csv
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

REQUIRED = ["nom", "categorie", "prix", "devise", "lien_affilie"]
OPTIONAL = ["image", "description", "identifiant"]


def slugify(texte):
    texte = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode()
    texte = re.sub(r"[^a-zA-Z0-9]+", "-", texte).strip("-").lower()
    return texte or "sans-categorie"


def lien_valide(url):
    p = urlparse(url)
    return p.scheme in ("http", "https") and bool(p.netloc)


def lire_flux(chemin):
    produits, erreurs = [], []
    with open(chemin, newline="", encoding="utf-8-sig") as f:
        lecteur = csv.DictReader(f)
        manquants = [c for c in REQUIRED if c not in (lecteur.fieldnames or [])]
        if manquants:
            raise SystemExit("Colonnes manquantes: " + ", ".join(manquants))
        for n, ligne in enumerate(lecteur, start=2):
            nom = (ligne.get("nom") or "").strip()
            categorie = (ligne.get("categorie") or "").strip()
            lien = (ligne.get("lien_affilie") or "").strip()
            try:
                prix = float((ligne.get("prix") or "").replace(",", "."))
                if prix < 0:
                    raise ValueError
            except ValueError:
                erreurs.append(f"ligne {n}: prix invalide")
                continue
            if not nom or not categorie:
                erreurs.append(f"ligne {n}: nom ou categorie vide")
                continue
            if not lien_valide(lien):
                erreurs.append(f"ligne {n}: lien affilie invalide")
                continue
            produits.append({
                "id": (ligne.get("identifiant") or "").strip() or slugify(nom),
                "nom": nom,
                "categorie": categorie,
                "slug_categorie": slugify(categorie),
                "prix": round(prix, 2),
                "devise": (ligne.get("devise") or "EUR").strip().upper(),
                "lien_affilie": lien,
                "image": (ligne.get("image") or "").strip(),
                "description": (ligne.get("description") or "").strip(),
            })
    return produits, erreurs


def ecrire(produits, sortie):
    sortie = Path(sortie)
    (sortie / "categories").mkdir(parents=True, exist_ok=True)
    par_categorie = defaultdict(list)
    for p in produits:
        par_categorie[p["slug_categorie"]].append(p)
    for slug, liste in par_categorie.items():
        (sortie / "categories" / f"{slug}.json").write_text(
            json.dumps(liste, ensure_ascii=False, indent=2), encoding="utf-8")
    index = {
        "total_produits": len(produits),
        "categories": {s: len(l) for s, l in sorted(par_categorie.items())},
        "mention": "Liens affilies: une commission peut etre versee sans surcout pour vous.",
    }
    (sortie / "catalogue.json").write_text(
        json.dumps({"index": index, "produits": produits}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    return index


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("flux")
    parser.add_argument("--out", default="build")
    args = parser.parse_args(argv)
    produits, erreurs = lire_flux(args.flux)
    index = ecrire(produits, args.out)
    for e in erreurs:
        print("ignore:", e, file=sys.stderr)
    print(f"{index['total_produits']} produits, {len(index['categories'])} categories, {len(erreurs)} lignes ignorees")
    return 0


if __name__ == "__main__":
    sys.exit(main())
