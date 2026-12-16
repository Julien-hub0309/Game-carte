---

kanban-plugin: board

---

## À faire

- [ ] **Stabiliser `test_blackjack_naturel_3_2`** — Contrôler l'aléatoire (`random.seed` ou paquet fixe sans mélange) pour éviter l'échec intermittent du test [[test_blackjack.py]]
- [ ] **Tests unitaires Bataille & Stats** — Ajouter des cas de test pour `BatailleDesCartes` et `StatsManager` [[bataille.py]] [[stats_manager.py]]
- [ ] **Option Partager (*Split*)** — Permettre de séparer une paire initiale au Blackjack [[black_jack.py]]
- [ ] **Gestion stats depuis le menu** — Ajouter une option pour réinitialiser l'historique `stats.json` [[stats_manager.py]] [[main.py]]

## En cours

- [ ] **Validation V2 de `Game-carte-V2`** — Vérifier le comportement complet du Blackjack V2, de la Bataille et de `stats.json` en exécution réelle

## Terminé

- [x] **Blackjack naturel (3:2)** — Paiement `2.5x` la mise totale sur un `As` + carte à `10` initial [[black_jack.py]]
- [x] **Action Doubler (`d`)** — Doubler la mise et tirer une carte si `solde >= mise` [[black_jack.py]]
- [x] **Bataille des cartes V2** — Implémentation complète avec mises, égalité/bataille et fin à `0 €` [[bataille.py]]
- [x] **Sauvegarde statistiques (`stats.json`)** — Persistance du meilleur solde et de l'historique des parties [[stats_manager.py]]
- [x] **Gestion `Ctrl+C` / `EOFError`** — Fermeture propre du CLI sans traceback brut [[main.py]]
- [x] **Suite de tests unitaires initiale** — Création de `test_blackjack.py` (10 tests) [[test_blackjack.py]]

%% kanban:settings
```json
{"kanban-plugin":"board"}
