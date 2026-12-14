import random

COULEURS = ["Coeur", "Trèfle", "Carreau", "Pique"]
FORMES = [2, 3, 4, 5, 6, 7, 8, 9, 10, "Valet", "Dame", "Roi", "As"]

class Carte:
    def __init__(self, couleur, forme):
        self.couleur = couleur
        self.forme = forme
    
    def __str__(self):
        return f"{self.forme} de {self.couleur}"
    
    def valeur(self):
        if isinstance(self.forme, int):
            return self.forme
        elif self.forme in ["Valet", "Dame", "Roi"]:
            return 10
        else:
            return 11

class Deck:
    def __init__(self):
        self.cartes = [Carte(couleur, forme) for couleur in COULEURS for forme in FORMES]
    
    def melanger(self):
        random.shuffle(self.cartes)
    
    def tirer_carte(self):
        return self.cartes.pop()

class Blackjack(JeuDeCarte):
    def jouer(self):
        print("Bienvenue au Blackjack !")
        
        def calculer_score(cartes):
            score = sum(carte.valeur() for carte in cartes)
            as_count = sum(1 for carte in cartes if carte.forme == "As")
            while score > 21 and as_count:
                score -= 10
                as_count -= 1
            return score
        
        def afficher_main(cartes, label="Main du joueur"):
            print(f"{label}:")
            for carte in cartes:
                print(carte)
            print(f"Score : {calculer_score(cartes)}\n")
        
        main_joueur = [deck.tirer_carte(), deck.tirer_carte()]
        main_banque = [deck.tirer_carte(), deck.tirer_carte()]
        
        afficher_main(main_joueur, "Main du joueur")
        afficher_main([main_banque[0]], "Main de la banque")
        
        while True:
            action = input("Taper 't' pour tirer une carte, ou 'p' pour passer : ")
            if action.lower() == 't':
                main_joueur.append(deck.tirer_carte())
                afficher_main(main_joueur)
                if calculer_score(main_joueur) > 21:
                    print("Vous avez dépassé 21. Vous perdez.")
                    return
            elif action.lower() == 'p':
                break
            else:
                print("Action non reconnue. Appuyez simplement sur Entrée.")
        
        afficher_main(main_banque, "Main de la banque")
        score_joueur = calculer_score(main_joueur)
        score_banque = calculer_score(main_banque)
        
        if score_banque > 21:
            print("La banque a dépassé 21. Vous gagnez.")
        elif score_joueur == score_banque:
            print("Egalité !")
        elif score_joueur > score_banque:
            print("Vous avez un meilleur score. Vous gagnez !")
        else:
            print("La banque a un meilleur score. Vous perdez.")

if __name__ == "__main__":
    deck = Deck()
    deck.melanger()
    
    # Choix du jeu
    choix = input("Choisissez un jeu (BlackJack/BatailleDesCartes) : ")
    if choix.lower() == "blackjack":
        jeu = Blackjack(deck)
    elif choix.lower() == "batailledescartes":
        jeu = BatailleDesCartes(deck)
    else:
        print("Jeu non reconnu. Abandon...")
        exit()
    
    # Lancement du jeu
    jeu.jouer()
