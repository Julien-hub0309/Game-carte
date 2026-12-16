# Affectation des couleur et forme au carte 
COULEURS = ["Coeur", "Trèfle", "Carreau", "Pique"]
FORMES = [2, 3, 4, 5, 6, 7, 8, 9, 10, "Valet", "Dame", "Roi", "As"]

# classe carte qui y défini c'est méthode
class Carte:
    def __init__(self, couleur, forme):
        self.couleur = couleur
        self.forme = forme

    def __str__(self):
        return f"{self.forme} de {self.couleur}"

    def valeur(self):
        if isinstance(self.forme, int):
            return self.forme
        elif self.forme in ["Valet", "Dame", "Roi"]:
            return 10
        else:
            return 11