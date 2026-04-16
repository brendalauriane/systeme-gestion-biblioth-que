import json
import os
from livre import Livre
from utilisateur import Utilisateur

FICHIER = "biblio.json"


def sauvegarder_donnees(bibliotheque, utilisateurs):
    """
    Sauvegarde les livres et utilisateurs dans un fichier JSON
    """
    data = {
        "livres": [livre.__dict__ for livre in bibliotheque],
        "utilisateurs": [user.__dict__ for user in utilisateurs.values()]
    }

    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print("Donnees sauvegardees !")


def charger_donnees():
    """
    Charge les donnees depuis le fichier JSON
    """
    bibliotheque = []
    utilisateurs = {}

    if not os.path.exists(FICHIER):
        return bibliotheque, utilisateurs

    with open(FICHIER, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Charger les livres
    for l in data.get("livres", []):
        livre = Livre(
            l["titre"],
            l["auteur"],
            l["annee"],
            l["isbn"]
        )
        livre.disponible = l["disponible"]
        bibliotheque.append(livre)

    # Charger les utilisateurs
    for u in data.get("utilisateurs", []):
        user = Utilisateur(u["nom"], u["id_utilisateur"])
        utilisateurs[user.id_utilisateur] = user

    return bibliotheque, utilisateurs