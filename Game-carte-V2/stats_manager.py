import json
from datetime import datetime
from pathlib import Path

DEFAULT_STATS_FILE = Path("stats.json")


class StatsManager:
    def __init__(self, filepath=DEFAULT_STATS_FILE):
        self.filepath = Path(filepath)
        self.data = self._charger()

    def _default_data(self):
        return {
            "meilleur_solde": 100,
            "historique": [],
        }

    def _charger(self):
        if not self.filepath.exists():
            return self._default_data()
        try:
            with self.filepath.open("r", encoding="utf-8") as f:
                loaded = json.load(f)
            if not isinstance(loaded, dict):
                return self._default_data()
            loaded.setdefault("meilleur_solde", 100)
            loaded.setdefault("historique", [])
            return loaded
        except (json.JSONDecodeError, OSError):
            return self._default_data()

    def sauvegarder(self):
        with self.filepath.open("w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)

    def enregistrer_partie(self, jeu, solde_final, manches_jouees, resultat_final):
        if solde_final > self.data["meilleur_solde"]:
            self.data["meilleur_solde"] = solde_final

        entree = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "jeu": jeu,
            "solde_final": solde_final,
            "manches_jouees": manches_jouees,
            "resultat": resultat_final,
        }
        self.data["historique"].append(entree)
        self.sauvegarder()

    def afficher_resume(self):
        print("\n=== STATISTIQUES ===")
        print(f"Meilleur solde atteint : {self.data['meilleur_solde']} €")
        historique = self.data["historique"]
        if not historique:
            print("Aucune partie enregistrée pour le moment.")
            return

        print(f"Parties jouées : {len(historique)}")
        print("Dernières parties :")
        for item in historique[-5:]:
            print(
                f"  - [{item['date']}] {item['jeu']} | "
                f"Manches : {item['manches_jouees']} | "
                f"Solde final : {item['solde_final']} € ({item['resultat']})"
            )