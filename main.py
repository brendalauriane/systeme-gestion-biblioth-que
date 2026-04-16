# ==============================================================
# PARTIE 4 : MENU INTERACTIF (Programme principal)
# ==============================================================

# --- Importation des modules créés ---
from sauvegarde import charger_donnees, sauvegarder_donnees
from livre import Livre
from utilisateur import Utilisateur
from bibliotheque import (
    ajouter_livre,
    supprimer_livre,
    rechercher_par_titre,
    rechercher_par_auteur,
    afficher_tous_les_livres,
    afficher_livres_disponibles,
    afficher_livres_empruntes,
    statistiques
)


# Initialisation des structures de donnees
#bibliotheque = []    # Liste qui contient les objets Livre
#utilisateurs = {}    # Dictionnaire {id_utilisateur : objet Utilisateur}
bibliotheque, utilisateurs = charger_donnees()

# Boucle principale du menu
while True:

    # Affichage du menu
    print("\n BIBLIOTHEQUE NUMERIQUE ")
    print("1.  Ajouter un livre")
    print("2.  Supprimer un livre")
    print("3.  Rechercher un livre")
    print("4.  Afficher tous les livres")
    print("5.  Afficher les livres disponibles")
    print("6.  Afficher les livres empruntes")
    print("7.  Ajouter un utilisateur")
    print("8.  Afficher tous les utilisateurs")
    print("9.  Emprunter un livre")
    print("10. Retourner un livre")
    print("11. Statistiques")
    print("12. Quitter")

    choix = input("Entrez votre choix : ").strip()

    # --------------------------------------------------
    # Option 1 : Ajouter un livre
    # --------------------------------------------------
    if choix == "1":
        titre  = input("Titre   : ").strip()
        auteur = input("Auteur  : ").strip()

        # Validation de l'annee : doit etre un entier
        while True:
            try:
                annee = int(input("Annee   : "))
                break  # Si pas d'erreur, on sort de la boucle
            except ValueError:
                print("Erreur : veuillez entrer une annee valide (nombre entier).")

        isbn = input("ISBN    : ").strip()

        # Verification que les champs ne sont pas vides
        if not titre or not auteur or not isbn:
            print("Erreur : tous les champs sont obligatoires.")
        else:
            livre = Livre(titre, auteur, annee, isbn)
            ajouter_livre(bibliotheque, livre)
            sauvegarder_donnees(bibliotheque, utilisateurs)

    # --------------------------------------------------
    # Option 2 : Supprimer un livre
    # --------------------------------------------------
    elif choix == "2":
        isbn = input("ISBN du livre a supprimer : ").strip()
        if not isbn:
            print("Erreur : l'ISBN ne peut pas etre vide.")
        else:
            supprimer_livre(bibliotheque, isbn)

    # --------------------------------------------------
    # Option 3 : Rechercher un livre
    # --------------------------------------------------
    elif choix == "3":
        print("Rechercher par :")
        print("1. Titre")
        print("2. Auteur")
        sous_choix = input("Votre choix : ").strip()

        if sous_choix == "1":
            titre = input("Titre : ").strip()
            resultats = rechercher_par_titre(bibliotheque, titre)
            if resultats:
                print(f"{len(resultats)} resultat(s) trouve(s) :")
                for r in resultats:
                    print(r)
                    print("-" * 40)
            else:
                print(f"Aucun livre trouve pour '{titre}'.")

        elif sous_choix == "2":
            auteur = input("Auteur (ou partie) : ").strip()
            resultats = rechercher_par_auteur(bibliotheque, auteur)
            if resultats:
                print(f"{len(resultats)} resultat(s) trouve(s) :")
                for r in resultats:
                    print(r)
                    print("-" * 40)
            else:
                print(f"Aucun livre trouve pour l'auteur '{auteur}'.")
        else:
            print("Choix invalide.")

    # --------------------------------------------------
    # Option 4 : Afficher tous les livres
    # --------------------------------------------------
    elif choix == "4":
        afficher_tous_les_livres(bibliotheque)

    # --------------------------------------------------
    # Option 5 : Afficher les livres disponibles
    # --------------------------------------------------
    elif choix == "5":
        afficher_livres_disponibles(bibliotheque)
        break

    # --------------------------------------------------
    # Option 6 : Afficher les livres empruntes
    # --------------------------------------------------
    elif choix == "6":
        afficher_livres_empruntes(bibliotheque)

    # --------------------------------------------------
    # Option 7 : Ajouter un utilisateur
    # --------------------------------------------------
    elif choix == "7":
        nom = input("Nom de l'utilisateur : ").strip()
        if not nom:
            print("Erreur : le nom ne peut pas etre vide.")
        else:
            # L'ID est calcule automatiquement
            id_user = len(utilisateurs) + 1
            utilisateurs[id_user] = Utilisateur(nom, id_user)
            sauvegarder_donnees(bibliotheque, utilisateurs)
            print(f"Utilisateur '{nom}' ajoute avec l'ID {id_user}.")

    # --------------------------------------------------
    # Option 8 : Afficher tous les utilisateurs
    # --------------------------------------------------
    elif choix == "8":
        if len(utilisateurs) == 0:
            print("Aucun utilisateur enregistre.")
        else:
            print(f"\n--- UTILISATEURS ({len(utilisateurs)}) ---")
            for user in utilisateurs.values():
                print(user)
                print("-" * 40)

    # --------------------------------------------------
    # Option 9 : Emprunter un livre
    # --------------------------------------------------
    elif choix == "9":
        # Verification qu'il y a des livres et des utilisateurs
        if len(bibliotheque) == 0:
            print("Aucun livre dans la bibliotheque.")
        elif len(utilisateurs) == 0:
            print("Aucun utilisateur enregistre.")
        else:
            isbn = input("ISBN du livre a emprunter : ").strip()

            # Validation de l'ID utilisateur
            try:
                id_user = int(input("ID de l'utilisateur : "))
            except ValueError:
                print("Erreur : l'ID doit etre un nombre entier.")
                id_user = None

            if id_user is not None:
                # Verification que l'utilisateur existe
                if id_user not in utilisateurs:
                    print(f"Erreur : aucun utilisateur avec l'ID {id_user}.")
                else:
                    # Recherche du livre par ISBN
                    livre_trouve = None
                    for livre in bibliotheque:
                        if livre.isbn == isbn:
                            livre_trouve = livre
                            break

                    if livre_trouve is None:
                        print(f"Erreur : aucun livre avec l'ISBN '{isbn}'.")
                    elif not livre_trouve.disponible:
                        print(f"Erreur : le livre '{livre_trouve.titre}' est deja emprunte.")
                    else:
                        # Emprunt du livre
                        livre_trouve.emprunter()
                        utilisateurs[id_user].emprunter_livre(livre_trouve)
                        print(f"Livre '{livre_trouve.titre}' emprunte par {utilisateurs[id_user].nom}.")

    # --------------------------------------------------
    # Option 10 : Retourner un livre
    # --------------------------------------------------
    elif choix == "10":
        isbn = input("ISBN du livre a retourner : ").strip()

        # Validation de l'ID utilisateur
        try:
            id_user = int(input("ID de l'utilisateur : "))
        except ValueError:
            print("Erreur : l'ID doit etre un nombre entier.")
            id_user = None

        if id_user is not None:
            # Verification que l'utilisateur existe
            if id_user not in utilisateurs:
                print(f"Erreur : aucun utilisateur avec l'ID {id_user}.")
            else:
                # Recherche du livre par ISBN
                livre_trouve = None
                for livre in bibliotheque:
                    if livre.isbn == isbn:
                        livre_trouve = livre
                        break

                if livre_trouve is None:
                    print(f"Erreur : aucun livre avec l'ISBN '{isbn}'.")
                else:
                    # Retour du livre
                    if livre_trouve.retourner():
                        utilisateurs[id_user].retourner_livre(livre_trouve)
                        sauvegarder_donnees(bibliotheque, utilisateurs)
                        print(f"Livre '{livre_trouve.titre}' retourne avec succes.")
                    else:
                        print(f"Erreur : le livre '{livre_trouve.titre}' n'etait pas emprunte.")

    # --------------------------------------------------
    # Option 11 : Statistiques
    # --------------------------------------------------
    elif choix == "11":
        statistiques(bibliotheque, utilisateurs)

    # --------------------------------------------------
    # Option 12 : Quitter
    # --------------------------------------------------
    elif choix == "12":
        sauvegarder_donnees(bibliotheque, utilisateurs)
        print("Au revoir !")
        break  # On sort de la boucle while

    # --------------------------------------------------
    # Choix invalide
    # --------------------------------------------------
    else:
        print("Choix invalide. Veuillez entrer un nombre entre 1 et 12.")