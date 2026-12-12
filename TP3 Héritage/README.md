# TP 3 — Héritage en Python

Ce TP présente l’héritage et la spécialisation de classes à travers deux exemples : les employés d’une entreprise et les documents d’une bibliothèque.

## Exercices

### Exercice 1 — Gestion des employés

`Employe` fournit les données et le comportement communs. `Manager` et `Developpeur` héritent de cette classe et redéfinissent `salaire_total()`. Le programme principal illustre également le polymorphisme en traitant les trois types d’employés dans une même liste.

### Exercice 2 — Bibliothèque

`Document` représente les informations communes. `Livre` et `Magazine` spécialisent l’affichage. Une classe `Bibliotheque` rassemble une collection mixte, permet de rechercher un titre et peut exporter les documents en JSON.

