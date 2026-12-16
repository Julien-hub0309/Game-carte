---
title: Cahier des Charges — Game-Carte V2 (Blackjack & Bataille CLI)
date: 2026-12-16
tags:
  - projet/python
  - game-carte-v2
  - cahier-des-charges
  - cli
  - blackjack
  - bataille
status: v2-en-cours
langage: Python 3
---

# 🃏 Cahier des Charges : Game-Carte V2 (CLI)

> [!abstract] Résumé de la version V2
> Évolution de l'application CLI **Game-Carte** vers une **V2** intégrant le **Blackjack naturel (3:2)**, l'action **Doubler (*Double Down*)**, le jeu complet de **Bataille des cartes**, la persistance des statistiques dans `stats.json`, la gestion propre des interruptions clavier (`Ctrl+C` / `EOFError`) et une suite de tests unitaires (`unittest`).

---

## 1. Présentation générale

### 🎯 Objectif
Fournir une suite de jeux de cartes en ligne de commande (CLI) modulaire et extensible, avec gestion d'argent virtuel, règles enrichies au Blackjack, un second jeu jouable (*Bataille des cartes*) et un suivi des performances persisté sur disque.

### 📋 Périmètre fonctionnel V2
- [x] **Menu principal enrichi** : accès au Blackjack, à la Bataille des cartes, à l'affichage des statistiques (`stats.json`) et sortie propre.
- [x] **Moteur de cartes générique (`[[carte.py]]`, `[[deck.py]]`)** : paquet de 52 cartes avec mélange, pioche et renouvellement automatique.
- [x] **Blackjack V2 (`[[black_jack.py]]`)** :
  - Gestion d'un solde initial (`100 €`), mises validées, fin automatique à `0 €` et relance directe.
  - **Blackjack naturel (3:2)** : paiement `mise + int(mise * 1.5)` (soit `2.5x` la mise totale rendue) et priorité sur un `21` en 3 cartes ou plus.
  - **Action Doubler (`d`)** : disponible sur les 2 premières cartes si `solde >= mise` (double la mise, tire 1 carte et termine le tour du joueur).
- [x] **Bataille des cartes (`[[bataille.py]]`)** : comparatif de force des cartes (`As` = 14 jusqu'à `2`), gestion des mises, résolution des égalités en *Bataille* et fin à `0 €`.
- [x] **Statistiques persistantes (`[[stats_manager.py]]`)** : enregistrement du meilleur solde atteint et de l'historique des parties dans `stats.json`.
- [x] **Résilience CLI** : interception de `KeyboardInterrupt` et `EOFError` pour éviter les traces d'erreur brutes.

### ⚙️ Contraintes techniques
* **Langage** : Python 3 (bibliothèque standard uniquement : `random`, `json`, `pathlib`, `datetime`, `unittest`).
* **Interface** : 100 % ligne de commande (`input()` / `print()`), sans interface graphique `tkinter`.

---

## 2. Architecture et explication du code (V2)

| Module | Rôle dans Game-Carte V2 | Composants clés |
| :--- | :--- | :--- |
| `[[carte.py]]` | Représentation d'une carte standard | `COULEURS`, `FORMES`, classe `Carte` (`__str__`, `valeur()`) |
| `[[deck.py]]` | Gestion du paquet de 52 cartes | Classe `Deck` (`reinitialiser()`, `melanger()`, `tirer_carte()`) |
| `[[black_jack.py]]` | Moteur du Blackjack (règles V2) | `Blackjack` (`_est_blackjack_naturel()`, action `'d'`, gestion du solde) |
| `[[bataille.py]]` | Moteur de la Bataille des cartes | `BatailleDesCartes` (`_force_carte()`, résolution des égalités, mises) |
| `[[stats_manager.py]]` | Persistance des scores et parties | `StatsManager` (`stats.json`, `enregistrer_partie()`, `afficher_resume()`) |
| `[[main.py]]` | Orchestration CLI & sécurité d'arrêt | `menu_principal()`, `lancer_blackjack()`, `lancer_bataille()`, `try/except` |

### 🧠 Points techniques clés
* **Calcul des scores et Blackjack naturel** : `_calculer_score()` ajuste dynamiquement la valeur des As (`11` $\rightarrow$ `1`) pour éviter de dépasser `21` ; `_est_blackjack_naturel()` détecte un `21` exact en exactement `2` cartes dès la distribution initiale.
* **Action Doubler** : débite une seconde fois le montant de la mise initiale (`mise *= 2`), pioche une unique carte pour le joueur et passe immédiatement la main à la banque (sauf si le score dépasse `21`).
* **Sauvegarde `stats.json`** : charge les données existantes de manière tolérante aux erreurs (fichier absent ou JSON corrompu) et met à jour `meilleur_solde` ainsi que `historique`.

---

---

### 3. Rapport de tests unitaires (`python3 -m unittest discover -v`)

```markdown
---
title: Rapport de Tests Unitaires — Game-Carte V2
date: 2026-12-16
tags:
  - projet/python
  - game-carte-v2
  - tests
  - rapport
status: echec-1-sur-10
---

# 🧪 Rapport d'exécution des tests unitaires

**Commande exécutée :** `python3 -m unittest discover -v`  
**Répertoire :** `/home/vodahmin/Dev/Game-carte-V2`  
**Durée totale :** `0.005s`  
**Résultat global :** **ÉCHEC (`FAILED (failures=1)`) — 9 OK / 1 ÉCHEC sur 10 tests**

---

## 📊 Synthèse par module de test

| Classe de test | Tests exécutés | Réussis | Échecs | Erreurs |
| :--- | :---: | :---: | :---: | :---: |
| `TestBlackjack` | 5 | 4 | 1 | 0 |
| `TestCarte` | 3 | 3 | 0 | 0 |
| `TestDeck` | 2 | 2 | 0 | 0 |
| **Total** | **10** | **9** | **1** | **0** |

---

## 📋 Détail des résultats

- [x] `test_action_doubler` (`TestBlackjack`) — **OK** (solde passé de `100 €` à `140 €` après doublage à `40 €` et victoire).
- [ ] `test_blackjack_naturel_3_2` (`TestBlackjack`) — **FAIL** (`AssertionError: 80 != 130`).
- [x] `test_calcul_score_as_dynamique` (`TestBlackjack`) — **OK**.
- [x] `test_demander_mise_validation` (`TestBlackjack`) — **OK** (rejet de `abc`, `0`, `-10`, `150`, puis acceptation de `25`).
- [x] `test_fin_automatique_a_zero_euro` (`TestBlackjack`) — **OK** (défaite sur tapis de `100 €`, solde à `0 €`, arrêt immédiat).
- [x] `test_valeur_as` (`TestCarte`) — **OK**.
- [x] `test_valeur_carte_numerique` (`TestCarte`) — **OK**.
- [x] `test_valeur_figures` (`TestCarte`) — **OK**.
- [x] `test_deck_52_cartes` (`TestDeck`) — **OK**.
- [x] `test_tirer_carte_et_renouvellement` (`TestDeck`) — **OK**.

---

## 🔍 Analyse de l'échec (`test_blackjack_naturel_3_2`)

> [!bug] Détail de l'échec
> **Fichier & ligne :** `/home/vodahmin/Dev/Game-carte-V2/test_blackjack.py`, ligne `87` (`self.assertEqual(self.jeu.solde, 130)`)  
> **Valeur obtenue :** `80` (au lieu de `130`)

**Cause observée dans la sortie du test :**
* Le joueur a reçu `6 de Trèfle` et `2 de Coeur` (score `8`), tandis que la banque a reçu `As de Carreau` et `Dame de Trèfle` (Blackjack naturel `21`).
* La banque a remporté la manche et le joueur a perdu sa mise de `20 €`, amenant son solde à `80 €` (`100 - 20`).
* Pour tester un **Blackjack naturel du joueur** de manière fiable, il faut s'assurer que les cartes piochées par le joueur en premier sont bien un `As` et une carte de valeur `10` (`10`, `Valet`, `Dame` ou `Roi`) et que la banque n'ait pas de Blackjack naturel en face.
