# ==============================================================
# CLASSE LIVRE
# ==============================================================

class Livre:
    """
    Représente un livre dans la bibliothèque.
    Attributs : titre, auteur, annee, isbn, disponible
    """

    def __init__(self, titre, auteur, annee, isbn):
        """
        Constructeur : initialise les attributs du livre.
        Par défaut, un livre est disponible (disponible = True).
        """
        self.titre = titre          # Titre du livre (string)
        self.auteur = auteur        # Nom de l'auteur (string)
        self.annee = annee          # Annee de publication (int)
        self.isbn = isbn            # Numero unique du livre (string)
        self.disponible = True      # True = disponible, False = emprunte

    def __str__(self):
        """
        Retourne une chaine lisible avec les informations du livre.
        Appele automatiquement par print(livre).
        """
        statut = "Disponible" if self.disponible else "Emprunte"
        return (f"Titre   : {self.titre}\n"
                f"Auteur  : {self.auteur}\n"
                f"Annee   : {self.annee}\n"
                f"ISBN    : {self.isbn}\n"
                f"Statut  : {statut}")

    def emprunter(self):
        """
        Marque le livre comme indisponible (emprunte).
        Retourne True si l'emprunt est possible, False sinon.
        """
        if self.disponible:
            self.disponible = False  # On change le statut du livre
            return True              # Emprunt reussi
        else:
            return False             # Livre deja emprunte

    def retourner(self):
        """
        Marque le livre comme disponible (retourne).
        Retourne True si le retour est possible, False sinon.
        """
        if not self.disponible:
            self.disponible = True   # On remet le livre disponible
            return True              # Retour reussi
        else:
            return False             # Le livre etait deja disponible
