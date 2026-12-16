# Import important
import random
from carte import Carte, COULEURS, FORMES

# Classe deck qui défini c'est méthode
class Deck:
    def __init__(self):
        self.cartes = []
        self.reinitialiser()

    def reinitialiser(self):
        self.cartes = [Carte(couleur, forme) for couleur in COULEURS for forme in FORMES]
        self.melanger()

    def melanger(self):
        random.shuffle(self.cartes)

    def tirer_carte(self):
        if not self.cartes:
            self.reinitialiser()
        return self.cartes.pop()