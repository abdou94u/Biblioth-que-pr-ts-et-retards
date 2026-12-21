# Bibliothèque : prêts et retards

Projet de Génie Logiciel, sujet N11.

Équipe LIBIS 2 · G1 : Mohamed Malik Jebabli, Mohamed Fares Ben Gharbeya, Abderahmen Amar

## Le projet

Une application pour la bibliothèque de la faculté. Au comptoir, le bibliothécaire enregistre les prêts, les prolongations et les retours, et le système applique les durées, les limites et les suspensions. Le lecteur cherche les livres et voit ses prêts. Le bibliothécaire en chef suit les retards.

**Story principale : US-02 « Enregistrer un prêt »** (`docs/stories/US-02-enregistrer-un-pret.md`). Elle porte la règle centrale du sujet : au moment du prêt, le système applique ensemble les limites (RM-01, RM-10), les retards et les suspensions (RM-05, RM-06), les exemplaires retirés (RM-11) et le calcul de la date de retour (RM-02, RM-04, RM-08).

## Organisation du dépôt

| Emplacement | Contenu |
|-------------|---------|
| `responses.md` | Les réponses du client à nos questions (R1 à R14) |
| `docs/exigences.md` | Exigences (version 2), règles métier, hors périmètre et questions ouvertes |
| `docs/backlog.md` | Product Backlog : priorités et stories prêtes |
| `docs/stories/` | Les User Stories, une par fichier |
| `docs/modeles/` | Les diagrammes draw.io (`.drawio.png`) : cas d'utilisation, modèle du domaine, séquences |
| `docs/api/openapi.yaml` | Le contrat d'API (à ouvrir dans Swagger Editor) |
| `docs/adr/` | ADR-001 : l'architecture en couches |
| `app/main.py` | API : la route `POST /prets` du contrat |
| `app/service.py` | Service : les règles métier de US-02 |
| `app/depot.py` | Dépôt : lit et enregistre dans la base |
| `app/modeles.py` | Les classes du modèle du domaine |
| `tests/` | Les tests automatisés (pytest) : un test par exemple et par critère de US-02 |
| `.github/workflows/tests.yml` | L'intégration continue : GitHub lance les tests à chaque envoi |
| `.github/pull_request_template.md` | Le modèle de pull request (Definition of Done) |
| `tp/` | Nos réponses aux questions des TP : `TP1-cadrage.md` et `TP1-questions-client.md` |

## Lancer les tests

1. Sur la page du dépôt : **Code** → onglet **Codespaces** → **Create codespace**.
2. Dans le terminal, `pytest` lance tous les tests.
3. Pour essayer l'API : `uvicorn app.main:app --reload`, puis ouvrez le port 8000 et ajoutez `/docs` à la fin de l'adresse. Pour la démonstration, « aujourd'hui » est le vendredi 4 décembre 2026, comme dans les exemples.

À chaque `git push`, GitHub lance tous les tests. Le résultat s'affiche dans l'onglet **Actions** et sur la pull request : une coche verte si tous les tests passent, une croix rouge sinon.

## Avancement

- **TP1** : cadrage du projet, exigences v1 et questions au client (dans `tp/`).
- **TP2** : exigences v2, User Stories, exemples, critères d'acceptation et backlog.
- **TP3** : diagramme de cas d'utilisation, modèle du domaine, contrat d'API et diagrammes de séquence pour US-02, US-04 et US-12.
- **TP4** : US-02 codée et testée, sur la branche `tp4-us02-enregistrer-un-pret` : 16 exemples (deux tests chacun : la règle dans le Service, le code HTTP de l'API) et 9 critères d'acceptation, soit 41 tests. Pull request vers `main`, relue par l'enseignant.
