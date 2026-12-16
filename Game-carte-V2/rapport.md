└─▸ python3 -m unittest discover -v                                                                                                                                                                                                [  9:38 ]
test_action_doubler (test_blackjack.TestBlackjack.test_action_doubler) ... 
=== Bienvenue au Blackjack ! ===

Solde actuel : 100 €

Main du joueur:
  - 4 de Carreau
  - 3 de Coeur
  Score : 7

Main de la banque (carte visible):
  - 10 de Pique
  Score : 10


Mise doublée à 40 € et une carte tirée !
Main du joueur:
  - 4 de Carreau
  - 3 de Coeur
  - 2 de Pique
  Score : 9


Main de la banque:
  - 10 de Pique
  - 5 de Coeur
  - Roi de Trèfle
  Score : 25

La banque a dépassé 21. Vous gagnez 80 € !

Solde restant : 140 €

Vous quittez la table avec 140 €.
ok
test_blackjack_naturel_3_2 (test_blackjack.TestBlackjack.test_blackjack_naturel_3_2) ... 
=== Bienvenue au Blackjack ! ===

Solde actuel : 100 €

Main du joueur:
  - 6 de Trèfle
  - 2 de Coeur
  Score : 8

Main de la banque (carte visible):
  - As de Carreau
  Score : 11

Main de la banque:
  - As de Carreau
  - Dame de Trèfle
  Score : 21

La banque a un Blackjack naturel. Vous perdez votre mise de 20 €.

Solde restant : 80 €

Vous quittez la table avec 80 €.
FAIL
test_calcul_score_as_dynamique (test_blackjack.TestBlackjack.test_calcul_score_as_dynamique) ... ok
test_demander_mise_validation (test_blackjack.TestBlackjack.test_demander_mise_validation) ... Solde actuel : 100 €
Veuillez entrer un nombre entier valide.
Solde actuel : 100 €
La mise doit être comprise entre 1 et 100 €.
Solde actuel : 100 €
La mise doit être comprise entre 1 et 100 €.
Solde actuel : 100 €
La mise doit être comprise entre 1 et 100 €.
Solde actuel : 100 €
ok
test_fin_automatique_a_zero_euro (test_blackjack.TestBlackjack.test_fin_automatique_a_zero_euro) ... 
=== Bienvenue au Blackjack ! ===

Solde actuel : 100 €

Main du joueur:
  - 7 de Coeur
  - 9 de Pique
  Score : 16

Main de la banque (carte visible):
  - 8 de Pique
  Score : 8


Main de la banque:
  - 8 de Pique
  - Valet de Coeur
  Score : 18

La banque a un meilleur score (18 contre 16). Vous perdez 100 €.

Solde restant : 0 €

Vous n'avez plus d'argent ! Fin de la partie de Blackjack.
ok
test_valeur_as (test_blackjack.TestCarte.test_valeur_as) ... ok
test_valeur_carte_numerique (test_blackjack.TestCarte.test_valeur_carte_numerique) ... ok
test_valeur_figures (test_blackjack.TestCarte.test_valeur_figures) ... ok
test_deck_52_cartes (test_blackjack.TestDeck.test_deck_52_cartes) ... ok
test_tirer_carte_et_renouvellement (test_blackjack.TestDeck.test_tirer_carte_et_renouvellement) ... ok

======================================================================
FAIL: test_blackjack_naturel_3_2 (test_blackjack.TestBlackjack.test_blackjack_naturel_3_2)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/vodahmin/Dev/Game-carte-V2/test_blackjack.py", line 87, in test_blackjack_naturel_3_2
    self.assertEqual(self.jeu.solde, 130)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
AssertionError: 80 != 130

----------------------------------------------------------------------
Ran 10 tests in 0.005s

FAILED (failures=1)
