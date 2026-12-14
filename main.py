import tkinter as tk
from tkinter import messagebox, Button
from deck import Deck
from carte import Carte
from black_jack import Blackjack

class MainApp(tk.Tk):
    def __init__(self, deck):
        super().__init__()
        self.deck = deck
        self.title("Jeux de Cartes")
        self.geometry("300x200")
        
        self.blackjack_button = Button(self, text="Blackjack", command=self.start_blackjack)
        self.bataille_descartes_button = Button(self, text="Bataille des cartes", command=self.start_bataille_descartes)
        
        self.blackjack_button.pack(pady=10)
        self.bataille_descartes_button.pack(pady=10)

    def start_blackjack(self):
        if not hasattr(self, 'blackjack_game'):
            self.blackjack_game = Blackjack(self.deck)
        else:
            messagebox.showinfo("Erreur", "Un jeu est déjà en cours.")
        
    def start_bataille_descartes(self):
        if not hasattr(self, 'bataille_descartes_game'):
            # Implémentation de Bataille des cartes ici
            messagebox.showinfo("Non implémenté", "Bataille des cartes n'est pas encore implémentée.")
        else:
            messagebox.showinfo("Erreur", "Un jeu est déjà en cours.")

if __name__ == "__main__":
    deck = Deck()
    deck.melanger()
    
    app = MainApp(deck)
    app.mainloop()
