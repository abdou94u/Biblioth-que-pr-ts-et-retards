# Product Backlog

| ID    | Titre                                     | Exigences          | Priorité | Prêt ? |
|-------|-------------------------------------------|--------------------|----------|--------|
| US-02 | Enregistrer un prêt                       | REQ-F-03, REQ-F-08 | Must     | Oui    |
| US-04 | Enregistrer un retour                     | REQ-F-04, REQ-F-08 | Must     | Oui    |
| US-01 | Chercher un livre                         | REQ-F-01, REQ-F-02 | Should   | Non    |
| US-03 | Voir mes prêts                            | REQ-F-11           | Should   | Non    |
| US-05 | Prolonger un prêt                         | REQ-F-06           | Should   | Non    |
| US-06 | Annuler un prêt saisi par erreur          | REQ-F-07           | Should   | Non    |
| US-07 | Annuler un retour saisi par erreur        | REQ-F-07           | Should   | Non    |
| US-09 | Retirer un exemplaire abîmé               | REQ-F-10           | Should   | Non    |
| US-10 | Marquer un ouvrage « courte durée »       | REQ-F-12           | Should   | Non    |
| US-12 | Voir les prêts en retard du jour          | REQ-F-05           | Should   | Oui    |
| US-08 | Ajouter un ouvrage et ses exemplaires     | REQ-F-09           | Could    | Non    |
| US-11 | Lever une suspension                      | REQ-F-13           | Could    | Non    |
| US-13 | Voir les statistiques de retard du mois   | REQ-F-14           | Could    | Non    |
| US-14 | Réserver en ligne un livre déjà emprunté  | R7                 | Won't    | Non    |

Non couvertes : aucune. Chaque exigence fonctionnelle (REQ-F-01 à REQ-F-14) est liée à au moins une story.

## Priorités

- **Must** (2 stories sur 14) : d'après R9, l'essentiel est d'enregistrer les prêts et les retours en appliquant les durées, les limites et les suspensions.
- **Should** : utiles dès le début, mais la première version peut démarrer sans elles.
- **Could** : « Ajouter un ouvrage » parce que le catalogue sera importé depuis l'ancien fichier (R9) ; « Lever une suspension » et les statistiques ne sont pas nécessaires au démarrage.
- **Won't** : la réservation en ligne n'est pas dans la première version (R7).

## Stories prêtes

US-02, US-04 et US-12 sont prêtes : elles ont une priorité, au moins 2 critères d'acceptation et aucune question qui bloque. Pour US-02, la question de la ligne 16 ne bloque pas : on avance avec l'hypothèse.

Les autres stories ne sont pas encore prêtes : il leur manque leurs critères d'acceptation. US-01, US-05, US-08 et US-09 ont aussi une question ouverte (voir leur fichier).
