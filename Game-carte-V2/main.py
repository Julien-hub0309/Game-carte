from deck import Deck
from black_jack import Blackjack
from bataille import BatailleDesCartes
from stats_manager import StatsManager


def lancer_blackjack(deck, stats_manager):
    while True:
        deck.reinitialiser()
        partie = Blackjack(deck, solde_initial=100, stats_manager=stats_manager)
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


def lancer_bataille(deck, stats_manager):
    while True:
        deck.reinitialiser()
        partie = BatailleDesCartes(deck, solde_initial=100, stats_manager=stats_manager)
        partie.jouer()

        print(f"\nSolde final : {partie.solde} €")
        while True:
            choix = input("Voulez-vous démarrer une nouvelle partie de Bataille des cartes ? (o/n) : ").strip().lower()
            if choix in ("o", "oui"):
                break
            elif choix in ("n", "non"):
                return
            else:
                print("Répondez par 'o' (oui) ou 'n' (non).")


def menu_principal():
    deck = Deck()
    stats_manager = StatsManager()

    try:
        while True:
            print("\n=== JEUX DE CARTES ===")
            print("1. Blackjack")
            print("2. Bataille des cartes")
            print("3. Voir les statistiques")
            print("0. Quitter")

            choix = input("Votre choix : ").strip()

            if choix == "1":
                lancer_blackjack(deck, stats_manager)
            elif choix == "2":
                lancer_bataille(deck, stats_manager)
            elif choix == "3":
                stats_manager.afficher_resume()
            elif choix == "0":
                print("\nÀ bientôt !")
                break
            else:
                print("\nChoix invalide, veuillez entrer 1, 2, 3 ou 0.")
    except (KeyboardInterrupt, EOFError):
        print("\n\nInterruption détectée. Fermeture propre de l'application. À bientôt !")


if __name__ == "__main__":
    menu_principal()