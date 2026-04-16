# ==============================================================
# PARTIE 3 : FONCTIONS DE GESTION DE LA BIBLIOTHEQUE
# ==============================================================

def ajouter_livre(bibliotheque, livre):
    """
    Ajoute un livre dans la bibliotheque (liste).
    Verifie d'abord que l'ISBN n'existe pas deja.
    """
    # On verifie si l'ISBN existe deja dans la bibliotheque
    for l in bibliotheque:
        if l.isbn == livre.isbn:
            print(f"Erreur : un livre avec l'ISBN '{livre.isbn}' existe deja.")
            return False  # On arrete la fonction sans ajouter

    bibliotheque.append(livre)  # Ajout du livre dans la liste
    print(f"Livre '{livre.titre}' ajoute avec succes.")
    return True


def supprimer_livre(bibliotheque, isbn):
    """
    Supprime un livre de la bibliotheque en utilisant son ISBN.
    Verifie que le livre existe et qu'il n'est pas emprunte.
    """
    for livre in bibliotheque:
        if livre.isbn == isbn:
            # On ne peut pas supprimer un livre emprunte
            if not livre.disponible:
                print("Erreur : impossible de supprimer un livre actuellement emprunte.")
                return False
            bibliotheque.remove(livre)  # Suppression du livre
            print(f"Livre '{livre.titre}' supprime avec succes.")
            return True

    # Si on arrive ici, le livre n'a pas ete trouve
    print(f"Erreur : aucun livre trouve avec l'ISBN '{isbn}'.")
    return False


def rechercher_par_titre(bibliotheque, titre):
    """
    Recherche des livres par titre (recherche partielle, sans tenir compte
    des majuscules/minuscules).
    Retourne une liste de livres correspondants.
    """
    resultats = []
    for livre in bibliotheque:
        # lower() convertit en minuscules pour ignorer la casse
        if titre.lower() in livre.titre.lower():
            resultats.append(livre)
    return resultats


def rechercher_par_auteur(bibliotheque, auteur):
    """
    Recherche des livres par auteur (recherche partielle, sans tenir compte
    des majuscules/minuscules).
    Retourne une liste de livres correspondants.
    """
    resultats = []
    for livre in bibliotheque:
        if auteur.lower() in livre.auteur.lower():
            resultats.append(livre)
    return resultats


def afficher_tous_les_livres(bibliotheque):
    """
    Affiche tous les livres de la bibliotheque.
    Affiche un message si la bibliotheque est vide.
    """
    if len(bibliotheque) == 0:
        print("La bibliotheque est vide.")
        return

    print(f"\n--- TOUS LES LIVRES ({len(bibliotheque)} livres) ---")
    for livre in bibliotheque:
        print(livre)               # Appelle __str__ automatiquement
        print("-" * 40)            # Ligne de separation


def afficher_livres_disponibles(bibliotheque):
    """
    Affiche uniquement les livres disponibles (non empruntes).
    """
    # On filtre les livres disponibles
    disponibles = [livre for livre in bibliotheque if livre.disponible]

    if len(disponibles) == 0:
        print("Aucun livre disponible pour le moment.")
        return

    print(f"\n--- LIVRES DISPONIBLES ({len(disponibles)}) ---")
    for livre in disponibles:
        print(livre)
        print("-" * 40)


def afficher_livres_empruntes(bibliotheque):
    """
    Affiche uniquement les livres empruntes (non disponibles).
    """
    # On filtre les livres empruntes
    empruntes = [livre for livre in bibliotheque if not livre.disponible]

    if len(empruntes) == 0:
        print("Aucun livre n'est actuellement emprunte.")
        return

    print(f"\n--- LIVRES EMPRUNTES ({len(empruntes)}) ---")
    for livre in empruntes:
        print(livre)
        print("-" * 40)


def statistiques(bibliotheque, utilisateurs):
    """
    Affiche des statistiques generales sur la bibliotheque :
    - Nombre total de livres
    - Nombre de livres disponibles et empruntes
    - Nombre d'utilisateurs
    - Nombre d'auteurs differents (utilisation d'un set)
    - L'utilisateur ayant le plus d'emprunts
    """
    print("\n--- STATISTIQUES ---")

    # Nombre total de livres
    total_livres = len(bibliotheque)
    print(f"Nombre total de livres    : {total_livres}")

    # Nombre de livres disponibles et empruntes
    nb_disponibles = len([l for l in bibliotheque if l.disponible])
    nb_empruntes   = len([l for l in bibliotheque if not l.disponible])
    print(f"Livres disponibles        : {nb_disponibles}")
    print(f"Livres empruntes          : {nb_empruntes}")

    # Nombre d'utilisateurs
    print(f"Nombre d'utilisateurs     : {len(utilisateurs)}")

    # Nombre d'auteurs differents grace a un set (pas de doublons)
    auteurs = set()
    for livre in bibliotheque:
        auteurs.add(livre.auteur)
    print(f"Auteurs differents        : {len(auteurs)}")

    # Utilisateur avec le plus grand nombre de livres empruntes
    if len(utilisateurs) > 0:
        meilleur_user = None
        max_emprunts  = 0
        for user in utilisateurs.values():
            if len(user.livres_empruntes) > max_emprunts:
                max_emprunts  = len(user.livres_empruntes)
                meilleur_user = user

        if meilleur_user and max_emprunts > 0:
            print(f"Plus grand emprunteur     : {meilleur_user.nom} ({max_emprunts} livres)")

    print("-" * 40)


