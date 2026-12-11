def prix_moyen(maisons):
    """Calcule le prix moyen des maisons."""
    # Le CSV donne du texte : float() convertit chaque prix en nombre.
    # On construit la liste de tous les prix (compréhension de liste).
    prix = [float(m["prix"]) for m in maisons]
    # Moyenne = somme des prix / nombre de prix
    return sum(prix) / len(prix)

def prix_au_m2(maison):
    """Calcule le prix au mètre carré d'une maison."""
    # Une seule maison (un dictionnaire) : prix divisé par la surface
    return float(maison["prix"]) / float(maison["surface_m2"])

def filtrer_par_chambres(maisons, nb_chambres):
    """Garde seulement les maisons qui ont au moins nb_chambres chambres."""
    # Nouvelle liste avec uniquement les maisons qui passent la condition ;
    # int() convertit le texte "3" en nombre 3 pour pouvoir comparer
    return [m for m in maisons if int(m["chambres"]) >= nb_chambres]    