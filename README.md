## Système de Gestion de Bibliothèque

## Description

Ce projet est une application Python en console qui permet de gérer une bibliothèque personnelle.
Les données ne sont pas stockées dans une base de données, mais dans un fichier JSON nommé `biblio.json`.
Cela permet de conserver les informations même après la fermeture du programme.

## Fonctionnalités

### Gestion des livres

- Ajouter un livre (titre, auteur, année, ISBN, catégorie)
- Supprimer un livre
- Rechercher un livre (titre, auteur, ISBN, catégorie)
- Afficher tous les livres
- Afficher les livres disponibles ou empruntés
- Afficher les livres par catégorie

### Gestion des utilisateurs

- Ajouter un utilisateur
- Afficher les utilisateurs
- Consulter l’historique des emprunts

### Gestion des emprunts

- Emprunter un livre
- Retourner un livre
- Limite de 3 livres empruntés par utilisateur
- Historique des emprunts avec dates

## Sauvegarde des données

Les données sont automatiquement sauvegardées dans le fichier `biblio.json`.
Elles sont également chargées au démarrage du programme.

## Structure du projet

```
systeme-gestion-bibliotheque/
│── main.py
│── bibliotheque.json
│── livre.py
│── utilisateur.py
│── README.md
```

## Exécution

Lancer le programme avec la commande :

```
python main.py
```

## Technologies utilisées

- Python
- JSON pour le stockage des données

## Remarques

Ce projet fonctionne entièrement en console et ne nécessite pas de base de données externe.
Il permet de mettre en pratique la programmation orientée objet et la gestion de fichiers en Python.

## Auteur

AGHOUKENG Brenda
EDIMA Nathalie
PETETY Keren
AKA Melodie
