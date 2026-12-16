import unittest
from unittest.mock import patch

from carte import Carte
from deck import Deck
from black_jack import Blackjack
from stats_manager import StatsManager


class TestCarte(unittest.TestCase):
    def test_valeur_carte_numerique(self):
        carte = Carte("Coeur", 7)
        self.assertEqual(carte.valeur(), 7)
        self.assertEqual(str(carte), "7 de Coeur")

    def test_valeur_figures(self):
        for figure in ("Valet", "Dame", "Roi"):
            carte = Carte("Carreau", figure)
            self.assertEqual(carte.valeur(), 10)

    def test_valeur_as(self):
        carte = Carte("Pique", "As")
        self.assertEqual(carte.valeur(), 11)
        self.assertEqual(str(carte), "As de Pique")


class TestDeck(unittest.TestCase):
    def test_deck_52_cartes(self):
        deck = Deck()
        self.assertEqual(len(deck.cartes), 52)
        uniques = {(c.couleur, c.forme) for c in deck.cartes}
        self.assertEqual(len(uniques), 52)

    def test_tirer_carte_et_renouvellement(self):
        deck = Deck()
        carte = deck.tirer_carte()
        self.assertIsInstance(carte, Carte)
        self.assertEqual(len(deck.cartes), 51)

        # Vider le paquet puis tirer à nouveau doit déclencher reinitialiser()
        deck.cartes.clear()
        carte_apres_vide = deck.tirer_carte()
        self.assertIsInstance(carte_apres_vide, Carte)
        self.assertEqual(len(deck.cartes), 51)


class TestBlackjack(unittest.TestCase):
    def setUp(self):
        self.deck = Deck()
        self.jeu = Blackjack(self.deck, solde_initial=100)

    def test_calcul_score_as_dynamique(self):
        self.assertEqual(self.jeu._calculer_score([Carte("Coeur", 10), Carte("Pique", 8)]), 18)
        self.assertEqual(self.jeu._calculer_score([Carte("Coeur", "As"), Carte("Pique", 9)]), 20)
        self.assertEqual(
            self.jeu._calculer_score([Carte("Coeur", "As"), Carte("Pique", 9), Carte("Trèfle", 5)]),
            15,
        )
        self.assertEqual(
            self.jeu._calculer_score([Carte("Coeur", "As"), Carte("Pique", "As"), Carte("Trèfle", 9)]),
            21,
        )

    def test_demander_mise_validation(self):
        inputs = iter(["abc", "0", "-10", "150", "25"])
        with patch("builtins.input", side_effect=lambda _: next(inputs)):
            mise = self.jeu._demander_mise()
        self.assertEqual(mise, 25)

    def test_blackjack_naturel_3_2(self):
        # Ordre de pop() : dernier élément de deck.cartes est tiré en premier
        # Joueur reçoit Roi puis As -> Blackjack naturel (21 en 2 cartes)
        # Banque reçoit 6 puis 7 -> 13 (tire un 8 -> 21 en 3 cartes)
        self.deck.cartes = [
            Carte("Trèfle", 8),    # tirée par la banque (3e carte)
            Carte("Pique", 7),     # banque 2e carte
            Carte("Carreau", 6),   # banque 1re carte
            Carte("Coeur", "As"),  # joueur 2e carte
            Carte("Pique", "Roi"), # joueur 1re carte
        ]
        # Mise 20 €, puis refus de rejouer ('n')
        inputs = iter(["20", "n"])
        with patch("builtins.input", side_effect=lambda _: next(inputs)):
            self.jeu.jouer()

        # Solde initial 100 - 20 = 80 ; gain 3:2 sur 20 => +30 de profit => total rendu 50 => 80 + 50 = 130
        self.assertEqual(self.jeu.solde, 130)

    def test_action_doubler(self):
        # Joueur reçoit 5 puis 6 (score 11), double ('d'), tire 10 (score 21)
        # Banque reçoit 9 puis 8 (score 17)
        self.deck.cartes = [
            Carte("Trèfle", 8),   # banque 2e carte
            Carte("Carreau", 9),  # banque 1re carte
            Carte("Pique", 10),   # joueur 3e carte (après doublage)
            Carte("Coeur", 6),    # joueur 2e carte
            Carte("Pique", 5),    # joueur 1re carte
        ]
        # Mise 20 €, doubler ('d'), puis refuser de rejouer ('n')
        inputs = iter(["20", "d", "n"])
        with patch("builtins.input", side_effect=lambda _: next(inputs)):
            self.jeu.jouer()

        # 100 - 20 (mise) - 20 (doublage) + 80 (gain 2 * 40) = 140
        self.assertEqual(self.jeu.solde, 140)

    def test_fin_automatique_a_zero_euro(self):
        # Joueur mise tout (100 €) avec 10 + 9 (19) et passe ('p')
        # Banque a 10 + Roi (20) -> joueur perd, solde = 0, pas de question "refaire une manche"
        self.deck.cartes = [
            Carte("Trèfle", "Roi"), # banque 2e carte
            Carte("Carreau", 10),  # banque 1re carte
            Carte("Pique", 9),     # joueur 2e carte
            Carte("Coeur", 10),    # joueur 1re carte
        ]
        inputs = iter(["100", "p"])
        with patch("builtins.input", side_effect=lambda _: next(inputs)):
            self.jeu.jouer()

        self.assertEqual(self.jeu.solde, 0)


if __name__ == "__main__":
    unittest.main()