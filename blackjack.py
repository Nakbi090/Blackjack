import random

VALEURS = {'Deux': 2, 'Trois': 3, 'Quatre': 4, 'Cinq': 5, 'Six': 6, 'Sept': 7, 'Huit': 8, 'Neuf': 9,
           'Dix': 10, 'Valet': 10, 'Dame': 10, 'Roi': 10, 'As': 11}
COULEURS = ['Coeur', 'Carreau', 'Trèfle', 'Pique']

MISE_DEFAUT = 10
MISE_MIN = 1
MISE_MAX = 500  

class Carte:
    def __init__(self, valeur, couleur):
        self.valeur = valeur
        self.couleur = couleur
    def __str__(self):
        return f"{self.valeur} de {self.couleur}"

class Blackjack:
    def __init__(self):
        self.solde_joueur = 1000
        self.mise_courante = MISE_DEFAUT
        self._nouveau_paquet()
        self.main_joueur = []
        self.main_croupier = []

    def _nouveau_paquet(self):
        self.paquet = [Carte(v, c) for v in VALEURS for c in COULEURS]
        random.shuffle(self.paquet)

    def reset_manche(self):
        self._nouveau_paquet()
        self.main_joueur = []
        self.main_croupier = []

    def _piocher(self):
        return self.paquet.pop()

    def distribuer_cartes(self):
        for _ in range(2):
            self.main_joueur.append(self._piocher())
            self.main_croupier.append(self._piocher())

    def afficher_main(self, joueur, reveler=False):
        if joueur == 'joueur':
            print("Main du joueur:")
            for carte in self.main_joueur:
                print(carte)
            print(f"Total: {self.valeur_main(self.main_joueur)}")
        elif joueur == 'croupier':
            print("Main du croupier:")
            if reveler:
                for carte in self.main_croupier:
                    print(carte)
                print(f"Total: {self.valeur_main(self.main_croupier)}")
            else:
                print(self.main_croupier[0])
                print("Carte cachée")
                print(f"Total visible: {VALEURS[self.main_croupier[0].valeur]}")

    def valeur_main(self, main):
        valeur = sum(VALEURS[c.valeur] for c in main)
        nb_as = sum(1 for c in main if c.valeur == 'As')
        while valeur > 21 and nb_as:
            valeur -= 10
            nb_as -= 1
        return valeur

    def choisir_mise(self):
        """Demande une mise valide au joueur et la retourne."""
        while True:
            try:
                entree = input(f"Misez ({MISE_MIN}-{min(MISE_MAX, self.solde_joueur)}), "
                               f"ou Enter pour {MISE_DEFAUT}: ").strip()
                if entree == "":
                    mise = min(MISE_DEFAUT, self.solde_joueur)
                else:
                    mise = int(entree)
                if mise < MISE_MIN:
                    print(f"Minimum {MISE_MIN}.")
                    continue
                if mise > MISE_MAX:
                    print(f"Maximum {MISE_MAX}.")
                    continue
                if mise > self.solde_joueur:
                    print("Mise supérieure au solde.")
                    continue
                return mise
            except ValueError:
                print("Entrée invalide. Tape un nombre entier.")

    def tour_joueur(self):
        while True:
            choix = input("Voulez-vous prendre une carte (c) ou rester (r) ? ").strip().lower()
            if choix == 'c':
                self.main_joueur.append(self._piocher())
                self.afficher_main('joueur')
                if self.valeur_main(self.main_joueur) > 21:
                    print("Vous avez dépassé 21. C'est perdu.")
                    return 'perdu'
            elif choix == 'r':
                return 'continuer'
            else:
                print("Choix invalide.")

    def tour_croupier(self):
        while self.valeur_main(self.main_croupier) < 17:
            self.main_croupier.append(self._piocher())

    def resultat(self):
        self.afficher_main('joueur', reveler=True)
        self.afficher_main('croupier', reveler=True)

        vj = self.valeur_main(self.main_joueur)
        vc = self.valeur_main(self.main_croupier)

        if vj > 21:
            return 'perdu'
        if vc > 21:
            return 'gagné'
        if vj > vc:
            return 'gagné'
        if vj < vc:
            return 'perdu'
        return 'égalité'

    def gestion_argent(self, res):
        if res == 'gagné':
            self.solde_joueur += self.mise_courante
            print(f"Vous avez gagné {self.mise_courante} $. Solde: {self.solde_joueur} $")
        elif res == 'perdu':
            self.solde_joueur -= self.mise_courante
            print(f"Vous avez perdu {self.mise_courante} $. Solde: {self.solde_joueur} $")
        else:
            print(f"Égalité. Mise rendue. Solde: {self.solde_joueur} $")

def jouer_blackjack():
    jeu = Blackjack()
    while True:
        if jeu.solde_joueur < MISE_MIN:
            print("Solde insuffisant. Fin de partie.")
            break

        print(f"\nSolde: {jeu.solde_joueur} $")
        jeu.mise_courante = jeu.choisir_mise()

        jeu.reset_manche()
        jeu.distribuer_cartes()
        print("\n--- Début de la manche ---")
        print(f"Mise: {jeu.mise_courante} $")
        jeu.afficher_main('joueur')
        jeu.afficher_main('croupier')

        res = jeu.tour_joueur()
        if res != 'perdu':
            print("\n--- Tour du croupier ---")
            jeu.tour_croupier()
            resultat = jeu.resultat()
            jeu.gestion_argent(resultat)
            print(f"Résultat: {resultat}")
        else:
            jeu.gestion_argent('perdu')

        if jeu.solde_joueur < MISE_MIN:
            print("Solde insuffisant. Fin de partie.")
            break

        rejouer = input("Voulez-vous rejouer ? (o/n) ").strip().lower()
        if rejouer != 'o':
            print("Merci d'avoir joué !")
            break

if __name__ == "__main__":
    jouer_blackjack()
