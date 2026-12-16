class BatailleDesCartes:
    def __init__(self, deck, solde_initial=100, stats_manager=None):
        self.deck = deck
        self.solde = solde_initial
        self.stats_manager = stats_manager
        self.manches_jouees = 0

    def _force_carte(self, carte):
        if carte.forme == "As":
            return 14
        if carte.forme == "Roi":
            return 13
        if carte.forme == "Dame":
            return 12
        if carte.forme == "Valet":
            return 11
        return int(carte.forme)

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

    def _tirer_carte_securise(self):
        return self.deck.tirer_carte()

    def _jouer_manche(self):
        if len(self.deck.cartes) < 8:
            self.deck.reinitialiser()

        mise = self._demander_mise()
        self.solde -= mise
        self.manches_jouees += 1
        enjeu_total = mise

        while True:
            carte_joueur = self._tirer_carte_securise()
            carte_banque = self._tirer_carte_securise()

            force_joueur = self._force_carte(carte_joueur)
            force_banque = self._force_carte(carte_banque)

            print(f"\nVotre carte : {carte_joueur} (force {force_joueur})")
            print(f"Carte banque : {carte_banque} (force {force_banque})")

            if force_joueur > force_banque:
                gain = enjeu_total * 2
                self.solde += gain
                print(f"Vous remportez le pli et gagnez {gain} € !")
                return
            elif force_banque > force_joueur:
                print(f"La banque remporte le pli. Vous perdez {enjeu_total} €.")
                return
            else:
                print("\n=== BATAILLE ! Égalité sur le pli ===")
                if self.solde <= 0:
                    print("Plus assez d'argent pour relancer une bataille : vous perdez l'enjeu en cours.")
                    return

                while True:
                    choix = input(
                        f"Continuer la bataille en misant à nouveau (max {self.solde} €) ? (o/n) : "
                    ).strip().lower()
                    if choix in ("o", "oui"):
                        mise_sup = self._demander_mise()
                        self.solde -= mise_sup
                        enjeu_total += mise_sup
                        # Carte face cachée brûlée
                        self._tirer_carte_securise()
                        break
                    elif choix in ("n", "non"):
                        print(f"Vous abandonnez la bataille et perdez {enjeu_total} €.")
                        return
                    else:
                        print("Répondez par 'o' (oui) ou 'n' (non).")

    def jouer(self):
        print("\n=== Bienvenue à la Bataille des cartes ! ===\n")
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
                            jeu="Bataille des cartes",
                            solde_final=self.solde,
                            manches_jouees=self.manches_jouees,
                            resultat_final=resultat_final,
                        )
                    return
                else:
                    print("Répondez par 'o' (oui) ou 'n' (non).")

        print("\nVous n'avez plus d'argent ! Fin de la partie de Bataille.")
        if self.stats_manager is not None:
            self.stats_manager.enregistrer_partie(
                jeu="Bataille des cartes",
                solde_final=self.solde,
                manches_jouees=self.manches_jouees,
                resultat_final=resultat_final,
            )