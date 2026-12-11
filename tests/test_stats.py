import pytest
from maisons.stats import filtrer_par_chambres, prix_au_m2, prix_moyen

# Petites données de test écrites à la main : on connaît d'avance
# les bons résultats. Les valeurs sont du texte, comme dans le CSV.
MAISONS = [
    {"surface_m2": "50", "chambres": "1", "prix": "100000"},
    {"surface_m2": "100", "chambres": "3", "prix": "200000"},
]

# pytest exécute automatiquement chaque fonction dont le nom commence par "test_"
def test_prix_moyen():
    # assert : si la condition est fausse, le test échoue
    # (100000 + 200000) / 2 = 150000
    assert prix_moyen(MAISONS) == 150000

def test_prix_au_m2():
    # 1re maison : 100000 / 50 m2 = 2000
    assert prix_au_m2(MAISONS[0]) == 2000

def test_filtrer_par_chambres():
    # Au moins 2 chambres : seule la 2e maison (3 chambres) doit rester
    resultat = filtrer_par_chambres(MAISONS, 2)
    assert len(resultat) == 1
    assert resultat[0]["prix"] == "200000"
def test_prix_moyen_liste_vide():
    # pytest.raises vérifie que le code dans le bloc LÈVE bien une erreur ValueError.
    # Le test réussit seulement si cette erreur se produit.
    with pytest.raises(ValueError):
        prix_moyen([])  
def test_filtrer_par_chambres_aucun_resultat():
    # Avec 10 chambres, aucune de nos 2 maisons de test ne doit rester
    resultat = filtrer_par_chambres(MAISONS, 10)
    assert resultat == []