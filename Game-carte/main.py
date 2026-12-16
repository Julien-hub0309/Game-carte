# Import important
from deck import Deck
from black_jack import Blackjack

# Fonction pour lancer le black jack avec comme paramètre le deck
def lancer_blackjack(deck):
    while True:
        deck.reinitialiser()
        partie = Blackjack(deck, solde_initial=100)
        partie.jouer()

        print(f"\nSolde final : {partie.solde} €")
        while True:
            choix = input("Voulez-vous démarrer une nouvelle partie de Blackjack ? (o/n) : ").strip().lower()
            if choix in ("o", "oui"):
                break
            elif choix in ("n", "non"):
                return
            else:
                print("Répondez par 'o' (oui) ou 'n' (non).")

# Menu principal, la ou l'on choisi le jeux 
def menu_principal():
    deck = Deck()

    while True:
        print("\n=== JEUX DE CARTES ===")
        print("1. Blackjack")
        print("2. Bataille des cartes (bientôt disponible)")
        print("0. Quitter")

        choix = input("Votre choix : ").strip()

        if choix == "1":
            lancer_blackjack(deck)
        elif choix == "2":
            print("\nBataille des cartes n'est pas encore implémentée.")
        elif choix == "0":
            print("\nÀ bientôt !")
            break
        else:
            print("\nChoix invalide, veuillez entrer 1, 2 ou 0.")

if __name__ == "__main__":
    menu_principal()