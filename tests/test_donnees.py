from maisons.donnees import charger_donnees

def test_charger_donnees():
    # Test sur le vrai fichier du projet
    maisons = charger_donnees("data/maisons.csv")
    # Le CSV contient 5 maisons
    assert len(maisons) == 5
    # Chaque maison a exactement ces 3 colonnes (set = ensemble, l'ordre ne compte pas)
    assert set(maisons[0].keys()) == {"surface_m2", "chambres", "prix"}