import random
from deck import Deck
from carte import Carte
from black_jack import Blackjack


if __name__ == "__main__":
    deck = Deck()
    deck.melanger()
    
    # Choix du jeu
    choix = input("Choisissez un jeu (BlackJack/BatailleDesCartes) : ")
    if choix.lower() == "blackjack":
        jeu = Blackjack(deck)
    elif choix.lower() == "batailledescartes":
        jeu = BatailleDesCartes(deck)
    else:
        print("Jeu non reconnu. Abandon...")
        exit()
    
    # Lancement du jeu
    jeu.jouer()
