class JeuDeCarte:
    def __init__(self, deck):
        self.deck = deck
    
    def jouer(self):
        raise NotImplementedError("La méthode jouer doit être implémentée dans une sous-classe")

class BlackJack(JeuDeCarte):
    def jouer(self):
        print("Bienvenue au Blackjack !")
        # Implémentation du jeu de Blackjack
        pass

class BatailleDesCartes(JeuDeCarte):
    def jouer(self):
        print("Bienvenue à la Bataille des Cartes !")
        # Implémentation de la bataille des cartes
        pass

if __name__ == "__main__":
    deck = Deck()
    deck.melanger()
    
    # Choix du jeu
    choix = input("Choisissez un jeu (BlackJack/BatailleDesCartes) : ")
    if choix.lower() == "blackjack":
        jeu = BlackJack(deck)
    elif choix.lower() == "batailledescartes":
        jeu = BatailleDesCartes(deck)
    else:
        print("Jeu non reconnu. Abandon...")
        exit()
    
    # Lancement du jeu
    jeu.jouer()
