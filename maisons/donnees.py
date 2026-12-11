# Module de la bibliothèque standard pour lire les fichiers CSV
import csv

def charger_donnees(chemin):
    """Lit le CSV et renvoie une liste de dictionnaires."""
    # Ouvre le fichier ; "with" le referme automatiquement à la fin du bloc
    with open(chemin, newline="") as f:
        # DictReader utilise la 1re ligne (l'en-tête) comme clés :
        # chaque ligne devient {"surface_m2": "...", "chambres": "...", "prix": "..."}
        # list(...) rassemble toutes les lignes dans une liste
        return list(csv.DictReader(f))