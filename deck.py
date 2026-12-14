class Deck:
    def __init__(self):
        self.cartes = [Carte(couleur, forme) for couleur in COULEURS for forme in FORMES]
    
    def melanger(self):
        random.shuffle(self.cartes)
    
    def tirer_carte(self):
        return self.cartes.pop()