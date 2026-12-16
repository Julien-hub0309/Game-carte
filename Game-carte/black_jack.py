# Classe black jack qui y défini c'est méthode 
class Blackjack:
    def __init__(self, deck, solde_initial=100):
        self.deck = deck
        self.solde = solde_initial

# Fonction de calcule de score
    def _calculer_score(self, cartes):
        score = sum(carte.valeur() for carte in cartes)
        as_count = sum(1 for carte in cartes if carte.forme == "As")
        while score > 21 and as_count:
            score -= 10
            as_count -= 1
        return score

# Fonction d'affichage du deck joueur 
    def _afficher_main(self, cartes, label="Main du joueur"):
        print(f"{label}:")
        for carte in cartes:
            print(f"  - {carte}")
        print(f"  Score : {self._calculer_score(cartes)}\n")

# Fonction pour miser au jeux 
    def _demander_mise(self):
        while True:
            print(f"Solde actuel : {self.solde} €")
            saisie = input(f"Entrez votre mise (1 à {self.solde} €) : ").strip()
            try:
                mise = int(saisie)
                if 1 <= mise <= self.solde:
                    return mise
                print(f"La mise doit être comprise entre 1 et {self.solde} €.")
            except ValueError:
                print("Veuillez entrer un nombre entier valide.")

# Fonction qui défini les paramètre d'une manche 
    def _jouer_manche(self):
        if len(self.deck.cartes) < 10:
            self.deck.reinitialiser()

        mise = self._demander_mise()
        self.solde -= mise

        main_joueur = [self.deck.tirer_carte(), self.deck.tirer_carte()]
        main_banque = [self.deck.tirer_carte(), self.deck.tirer_carte()]

        print()
        self._afficher_main(main_joueur, "Main du joueur")
        self._afficher_main([main_banque[0]], "Main de la banque (carte visible)")

        # Tour du joueur
        while True:
            score_joueur = self._calculer_score(main_joueur)
            if score_joueur == 21:
                break

            action = input("Taper 't' pour tirer une carte, ou 'p' pour passer : ").strip().lower()
            if action == "t":
                main_joueur.append(self.deck.tirer_carte())
                print()
                self._afficher_main(main_joueur, "Main du joueur")
                if self._calculer_score(main_joueur) > 21:
                    print(f"Vous avez dépassé 21. Vous perdez votre mise de {mise} €.")
                    return
            elif action == "p":
                break
            else:
                print("Action non reconnue. Tapez 't' ou 'p'.")

        # Tour de la banque (tire jusqu'à au moins 17)
        while self._calculer_score(main_banque) < 17:
            main_banque.append(self.deck.tirer_carte())

        print()
        self._afficher_main(main_banque, "Main de la banque")

        score_joueur = self._calculer_score(main_joueur)
        score_banque = self._calculer_score(main_banque)

        if score_banque > 21:
            gain = mise * 2
            self.solde += gain
            print(f"La banque a dépassé 21. Vous gagnez {gain} € !")
        elif score_joueur > score_banque:
            gain = mise * 2
            self.solde += gain
            print(f"Vous avez un meilleur score ({score_joueur} contre {score_banque}). Vous gagnez {gain} € !")
        elif score_joueur == score_banque:
            self.solde += mise
            print(f"Égalité ! Votre mise de {mise} € vous est rendue.")
        else:
            print(f"La banque a un meilleur score ({score_banque} contre {score_joueur}). Vous perdez {mise} €.")

# Interface graphique cli du jeux 
    def jouer(self):
        print("\n=== Bienvenue au Blackjack ! ===\n")

        while self.solde > 0:
            self._jouer_manche()
            print(f"\nSolde restant : {self.solde} €")

            if self.solde <= 0:
                break

            while True:
                rejouer = input("Voulez-vous refaire une manche ? (o/n) : ").strip().lower()
                if rejouer in ("o", "oui"):
                    print()
                    break
                elif rejouer in ("n", "non"):
                    print(f"\nVous quittez la table avec {self.solde} €.")
                    return
                else:
                    print("Répondez par 'o' (oui) ou 'n' (non).")

        print("\nVous n'avez plus d'argent ! Fin de la partie de Blackjack.")