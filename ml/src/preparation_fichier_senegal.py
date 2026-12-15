"""Preparation du fichier senegalais (fraudTest_senegal.csv) a partir de fraudTest.csv.

Ce script est la cellule 2 du notebook Fraud-Detection-M.ipynb (24/06/2026),
reprise telle quelle (meme logique, memes listes). Seuls les chemins des
fichiers ont ete rendus modifiables en ligne de commande.

Utilisation :
    python preparation_fichier_senegal.py fraudTest.csv fraudTest_senegal.csv

Ce que fait le script :
    - convertit les montants en FCFA (taux fixe : 1 USD = 560 FCFA) ;
    - tire au hasard, pour CHAQUE transaction, une ville parmi 43 villes du
      Senegal, puis deduit la region de la ville ;
    - tire au hasard un prenom et un nom parmi 20 prenoms et 20 noms ;
    - renomme les colonnes en francais, traduit les categories, ajoute `pays`.

Limites a connaitre :
    - Aucune graine aleatoire (pas de random.seed) : relancer le script donne
      un fichier different (villes, regions, prenoms, noms). Le fichier de
      reference reste fraudTest_senegal.csv, tel qu'utilise pour entrainer.
    - La region est un attribut simule : elle n'a aucun lien avec les
      coordonnees GPS, les codes postaux et les rues, qui restent americains.
    - Dans cette version, Kaffrine et Kedougou sont des VILLES (donc 12
      regions). La correction a 14 regions est faite ensuite par
      corriger_regions.py.
"""
import random
import sys

import numpy as np
import pandas as pd

FICHIER_ENTREE = sys.argv[1] if len(sys.argv) > 1 else "fraudTest.csv"
FICHIER_SORTIE = sys.argv[2] if len(sys.argv) > 2 else "fraudTest_senegal.csv"

print("="*60)
print(" CHARGEMENT ET ADAPTATION DU DATASET AU SÉNÉGAL")
print("="*60)

# Charger le dataset
df = pd.read_csv(FICHIER_ENTREE)
print(f" Dataset original chargé : {df.shape[0]:,} transactions")

# Taux de change (1 USD = 560 FCFA)
TAUX_CHANGE = 560

# 1. Convertir les montants en FCFA
df['amt'] = df['amt'] * TAUX_CHANGE

# 2. Villes et régions du Sénégal
villes_senegal = {
    'Dakar': ['Dakar', 'Pikine', 'Guédiawaye', 'Rufisque', 'Bargny'],
    'Thiès': ['Thiès', 'Mbour', 'Tivaouane', 'Nguékhokh', 'Mboro', 'Sébikotane'],
    'Saint-Louis': ['Saint-Louis', 'Dagana', 'Podor', 'Richard-Toll'],
    'Kaolack': ['Kaolack', 'Nioro', 'Kaffrine', 'Gossas'],
    'Ziguinchor': ['Ziguinchor', 'Bignona', 'Oussouye'],
    'Diourbel': ['Touba', 'Diourbel', 'Bambey'],
    'Louga': ['Louga', 'Linguère', 'Kébémer'],
    'Kolda': ['Kolda', 'Vélingara', 'Médina Yoro Foulah'],
    'Tambacounda': ['Tambacounda', 'Kédougou', 'Bakel'],
    'Fatick': ['Fatick', 'Foundiougne', 'Sokone'],
    'Matam': ['Matam', 'Kanel', 'Ranérou'],
    'Sédhiou': ['Sédhiou', 'Bounkiling', 'Goudomp']
}

toutes_villes = []
for ville in villes_senegal.values():
    toutes_villes.extend(ville)

# 3. Remplacer les villes
df['city'] = [random.choice(toutes_villes) for _ in range(len(df))]

# 4. Remplacer les états par les régions
def get_region(ville):
    for region, villes in villes_senegal.items():
        if ville in villes:
            return region
    return 'Dakar'

df['state'] = df['city'].apply(get_region)

# 5. Renommer les colonnes en français
colonnes_francais = {
    'Unnamed: 0': 'id',
    'trans_date_trans_time': 'date_transaction',
    'cc_num': 'num_carte',
    'merchant': 'commercant',
    'category': 'categorie',
    'amt': 'montant_fcfa',
    'first': 'prenom',
    'last': 'nom',
    'gender': 'genre',
    'street': 'rue',
    'city': 'ville',
    'state': 'region',
    'zip': 'code_postal',
    'lat': 'latitude_client',
    'long': 'longitude_client',
    'city_pop': 'population_ville',
    'job': 'profession',
    'dob': 'date_naissance',
    'trans_num': 'num_transaction',
    'unix_time': 'temps_unix',
    'merch_lat': 'latitude_commercant',
    'merch_long': 'longitude_commercant',
    'is_fraud': 'est_fraude'
}
df = df.rename(columns=colonnes_francais)

# 6. Traduire les catégories
categories_francais = {
    'grocery_net': 'courses_en_ligne',
    'grocery_pos': 'courses',
    'personal_care': 'soins_personnels',
    'health_fitness': 'sante_sport',
    'travel': 'voyage',
    'entertainment': 'divertissement',
    'misc_net': 'divers_en_ligne',
    'misc_pos': 'divers',
    'shopping_net': 'achats_en_ligne',
    'shopping_pos': 'achats',
    'food_dining': 'restauration',
    'kids_pets': 'enfants_animaux',
    'home': 'maison',
    'gas_transport': 'auto_transport'
}
df['categorie'] = df['categorie'].map(categories_francais).fillna(df['categorie'])

# 7. Remplacer les prénoms par des prénoms sénégalais
prenoms_senegalais = ['Abdoulaye', 'Mamadou', 'Aminata', 'Fatou', 'Ibrahima',
                      'Marième', 'Cheikh', 'Oumou', 'Aliou', 'Ndeye',
                      'Souleymane', 'Aïssatou', 'Modou', 'Astou', 'Bamba',
                      'Khady', 'Moussa', 'Rokhaya', 'Ousmane', 'Ramatoulaye']
df['prenom'] = [random.choice(prenoms_senegalais) for _ in range(len(df))]

# 8. Remplacer les noms par des noms sénégalais
noms_senegalais = ['Diallo', 'Diouf', 'Ndiaye', 'Sow', 'Ba', 'Sarr', 'Fall',
                   'Dieng', 'Cissé', 'Gueye', 'Thiam', 'Faye', 'Seck', 'Mbaye',
                   'Niang', 'Kane', 'Sy', 'Ly', 'Diop', 'Sall']
df['nom'] = [random.choice(noms_senegalais) for _ in range(len(df))]

# 9. Ajouter une colonne pays
df['pays'] = 'Sénégal'

print(f" Dataset adapté au Sénégal : {df.shape[0]:,} transactions, {df.shape[1]} colonnes")
print(f" Colonnes : {df.columns.tolist()}")
print(f" Villes : {df['ville'].unique()[:10]}")
print(f" Régions : {df['region'].unique()}")
print(f" Catégories : {df['categorie'].unique()}")

# Sauvegarder le dataset adapté
df.to_csv(FICHIER_SORTIE, index=False)
print(f" Dataset adapté sauvegardé : {FICHIER_SORTIE}")
