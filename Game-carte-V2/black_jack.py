class Blackjack:
    def __init__(self, deck, solde_initial=100, stats_manager=None):
        self.deck = deck
        self.solde = solde_initial
        self.stats_manager = stats_manager
        self.manches_jouees = 0

    def _calculer_score(self, cartes):
        score = sum(carte.valeur() for carte in cartes)
        as_count = sum(1 for carte in cartes if carte.forme == "As")
        while score > 21 and as_count:
            score -= 10
            as_count -= 1
        return score

    def _est_blackjack_naturel(self, cartes):
        return len(cartes) == 2 and self._calculer_score(cartes) == 21

    def _afficher_main(self, cartes, label="Main du joueur"):
        print(f"{label}:")
        for carte in cartes:
            print(f"  - {carte}")
        print(f"  Score : {self._calculer_score(cartes)}\n")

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

    def _jouer_manche(self):
        if len(self.deck.cartes) < 10:
            self.deck.reinitialiser()

        mise = self._demander_mise()
        self.solde -= mise
        self.manches_jouees += 1

        main_joueur = [self.deck.tirer_carte(), self.deck.tirer_carte()]
        main_banque = [self.deck.tirer_carte(), self.deck.tirer_carte()]

        print()
        self._afficher_main(main_joueur, "Main du joueur")
        self._afficher_main([main_banque[0]], "Main de la banque (carte visible)")

        joueur_bj = self._est_blackjack_naturel(main_joueur)
        banque_bj = self._est_blackjack_naturel(main_banque)

        # Cas immédiat de Blackjack naturel
        if joueur_bj or banque_bj:
            self._afficher_main(main_banque, "Main de la banque")
            if joueur_bj and banque_bj:
                self.solde += mise
                print(f"Double Blackjack naturel ! Égalité, votre mise de {mise} € vous est rendue.")
            elif joueur_bj:
                # Paiement 3:2 -> mise récupérée + 1.5x la mise (= 2.5x la mise totale)
                gain_net = int(mise * 1.5)
                self.solde += mise + gain_net
                print(f"BLACKJACK NATUREL (3:2) ! Vous gagnez {gain_net} € de profit (total rendu : {mise + gain_net} €) !")
            else:
                print(f"La banque a un Blackjack naturel. Vous perdez votre mise de {mise} €.")
            return

        # Tour du joueur
        peut_doubler = True
        while True:
            score_joueur = self._calculer_score(main_joueur)
            if score_joueur >= 21:
                break

            options = "'t' pour tirer, 'p' pour passer"
            if peut_doubler and self.solde >= mise:
                options += ", 'd' pour doubler"

            action = input(f"Action ({options}) : ").strip().lower()

            if action == "t":
                peut_doubler = False
                main_joueur.append(self.deck.tirer_carte())
                print()
                self._afficher_main(main_joueur, "Main du joueur")
                if self._calculer_score(main_joueur) > 21:
                    print(f"Vous avez dépassé 21. Vous perdez votre mise de {mise} €.")
                    return
            elif action == "p":
                break
            elif action == "d" and peut_doubler and self.solde >= mise:
                self.solde -= mise
                mise *= 2
                main_joueur.append(self.deck.tirer_carte())
                print()
                print(f"Mise doublée à {mise} € et une carte tirée !")
                self._afficher_main(main_joueur, "Main du joueur")
                if self._calculer_score(main_joueur) > 21:
                    print(f"Vous avez dépassé 21 après doublage. Vous perdez {mise} €.")
                    return
                break
            else:
                print("Action non reconnue ou doublage impossible.")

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
        elif score_joueur == 21 and score_banque == 21:
            # Un Blackjack naturel a déjà été traité plus haut ; ici c'est un 21 standard vs 21 standard
            self.solde += mise
            print(f"Égalité à 21 ! Votre mise de {mise} € vous est rendue.")
        elif score_joueur > score_banque:
            gain = mise * 2
            self.solde += gain
            print(f"Vous avez un meilleur score ({score_joueur} contre {score_banque}). Vous gagnez {gain} € !")
        elif score_joueur == score_banque:
            self.solde += mise
            print(f"Égalité ! Votre mise de {mise} € vous est rendue.")
        else:
            print(f"La banque a un meilleur score ({score_banque} contre {score_joueur}). Vous perdez {mise} €.")

    def jouer(self):
        print("\n=== Bienvenue au Blackjack ! ===\n")
        resultat_final = "Quitté"

        while self.solde > 0:
            self._jouer_manche()
            print(f"\nSolde restant : {self.solde} €")

            if self.solde <= 0:
                resultat_final = "Faillite"
                break

            while True:
                rejouer = input("Voulez-vous refaire une manche ? (o/n) : ").strip().lower()
                if rejouer in ("o", "oui"):
                    print()
                    break
                elif rejouer in ("n", "non"):
                    print(f"\nVous quittez la table avec {self.solde} €.")
                    resultat_final = "Retrait"
                    if self.stats_manager is not None:
                        self.stats_manager.enregistrer_partie(
                            jeu="Blackjack",
                            solde_final=self.solde,
                            manches_jouees=self.manches_jouees,
                            resultat_final=resultat_final,
                        )
                    return
                else:
                    print("Répondez par 'o' (oui) ou 'n' (non).")

        print("\nVous n'avez plus d'argent ! Fin de la partie de Blackjack.")
        if self.stats_manager is not None:
            self.stats_manager.enregistrer_partie(
                jeu="Blackjack",
                solde_final=self.solde,
                manches_jouees=self.manches_jouees,
                resultat_final=resultat_final,
            )