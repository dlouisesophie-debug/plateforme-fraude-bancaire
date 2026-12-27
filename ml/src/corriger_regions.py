"""
corriger_regions.py
===================
Passe le fichier fraudTest_senegal.csv de 12 a 14 regions : Kaffrine et Kedougou, qui
figuraient comme VILLES de Kaolack et de Tambacounda, deviennent des REGIONS.

Ce script ne documente QUE cette correction. La fabrication initiale du fichier
(conversion des dollars en FCFA au taux fixe de 560 FCFA pour 1 $, traduction des
categories, villes et regions) a ete faite avant ce depot et n'y figure pas ; les
villes et regions ont ete attribuees independamment des coordonnees GPS (americaines).
Voir ml/README.md, section « Donnees ».

Usage :
    python corriger_regions.py ENTREE.csv SORTIE.csv
"""

import sys

import pandas as pd

VILLES_DEVENUES_REGIONS = ("Kaffrine", "Kédougou")


def corriger_regions(df: pd.DataFrame) -> pd.DataFrame:
    """Retourne une copie ou region = ville pour Kaffrine et Kedougou ; le reste est inchange."""
    sortie = df.copy()
    for ville in VILLES_DEVENUES_REGIONS:
        sortie.loc[sortie["ville"] == ville, "region"] = ville
    return sortie


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    avant = pd.read_csv(sys.argv[1])
    apres = corriger_regions(avant)
    apres.to_csv(sys.argv[2], index=False)
    print(f"{avant['region'].nunique()} -> {apres['region'].nunique()} regions ; "
          f"{int((avant['region'] != apres['region']).sum())} lignes modifiees")
