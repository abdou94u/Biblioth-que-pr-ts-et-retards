# ADR-001 — Architecture en couches

- **Statut :** acceptée
- **Concerne :** toute l'application de la bibliothèque (prêts et retards)

## Contexte
L'application sert une seule bibliothèque de faculté : 12 000 ouvrages, 6 000 étudiants et 300 enseignants,
une seule base de données, une équipe de 3 personnes. Les règles métier (RM-01 à RM-12) sont le cœur du
système : elles doivent être faciles à trouver et à tester.

## Décision
Un **monolithe en couches**. Une requête traverse toujours les couches dans le même ordre :

API → Service → Dépôt → Base de données

- **API :** reçoit les requêtes HTTP et renvoie les réponses (code, message). Aucune règle métier.
- **Service :** applique les règles métier.
- **Dépôt :** lit et enregistre les données.
- **Base de données :** stocke les lecteurs, les ouvrages, les exemplaires et les prêts.

Chaque couche n'appelle que la couche juste en dessous.

## Alternatives écartées
- **Microservices :** plusieurs applications à déployer et à faire communiquer. Trop lourd pour cette taille,
  sans bénéfice ici.
- **Tout dans l'API, sans couches :** les règles seraient mélangées avec le code HTTP, difficiles à tester
  et impossibles à réutiliser.

## Conséquences
- Les règles métier se testent sans serveur HTTP (TP4).
- Chaque couche a un rôle clair : on sait où chercher une règle ou une requête à la base.
- Un peu plus de fichiers qu'une application sans couches.
- Si l'application grandit beaucoup, on pourra découper plus tard.
