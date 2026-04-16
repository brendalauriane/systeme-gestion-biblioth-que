# ==============================================================
# PARTIE 2 : CLASSE UTILISATEUR
# ==============================================================

class Utilisateur:
    """
    Represente un utilisateur (membre) de la bibliotheque.
    Attributs : nom, id_utilisateur, livres_empruntes
    """

    def __init__(self, nom, id_utilisateur):
        """
        Constructeur : initialise les attributs de l'utilisateur.
        La liste livres_empruntes est vide au depart.
        """
        self.nom = nom                       # Nom de l'utilisateur (string)
        self.id_utilisateur = id_utilisateur # Identifiant unique (int)
        self.livres_empruntes = []           # Liste des livres empruntes

    def __str__(self):
        """
        Retourne une chaine lisible avec les informations de l'utilisateur.
        """
        # On recupere le nombre de livres empruntes
        nb_livres = len(self.livres_empruntes)

        # On construit la liste des titres des livres empruntes
        if nb_livres == 0:
            liste_titres = "Aucun livre emprunte"
        else:
            titres = []
            for livre in self.livres_empruntes:
                titres.append(livre.titre)
            liste_titres = ", ".join(titres)  # On joint les titres avec une virgule

        return (f"ID utilisateur : {self.id_utilisateur}\n"
                f"Nom            : {self.nom}\n"
                f"Livres empruntes ({nb_livres}) : {liste_titres}")

    def emprunter_livre(self, livre):
        """
        Ajoute un livre a la liste des livres empruntes par l'utilisateur.
        """
        self.livres_empruntes.append(livre)  # Ajout du livre dans la liste

    def retourner_livre(self, livre):
        """
        Retire un livre de la liste des livres empruntes par l'utilisateur.
        Retourne True si le retour est possible, False sinon.
        """
        if livre in self.livres_empruntes:
            self.livres_empruntes.remove(livre)  # Suppression du livre de la liste
            return True
        else:
            return False  # Le livre n'etait pas dans la liste