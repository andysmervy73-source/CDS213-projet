# On importe nos propres fonctions depuis le package "maisons"
from maisons.donnees import charger_donnees
from maisons.stats import filtrer_par_chambres, prix_moyen
# Constante (en MAJUSCULES par convention) : chemin du fichier de données
CHEMIN_DONNEES = "data/maisons.csv"

def main():
    # 1. Charger toutes les maisons depuis le CSV
    maisons = charger_donnees(CHEMIN_DONNEES)
    # 2. Afficher le nombre de maisons et leur prix moyen
    # ":.0f" = afficher le nombre sans décimales
    print(f"Nombre de maisons : {len(maisons)}")
    print(f"Prix moyen : {prix_moyen(maisons):.0f}")
    # 3. Garder les maisons d'au moins 3 chambres et refaire les calculs
    grandes = filtrer_par_chambres(maisons, 3)
    print(f"Maisons avec 3 chambres ou plus : {len(grandes)}")
    print(f"Leur prix moyen : {prix_moyen(grandes):.0f}")

# Ce bloc s'exécute seulement quand on lance "python3 main.py",
# pas quand un autre fichier (par exemple un test) importe main.py
if __name__ == "__main__":
    main()