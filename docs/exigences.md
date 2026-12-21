# Exigences — Bibliothèque : prêts et retards (version 2)

Mise à jour des exigences v1 du TP1 (`tp/TP1-cadrage.md`) à partir des réponses du client (`responses.md`, R1 à R14).

## Exigences fonctionnelles

- **REQ-F-01** — Le système doit permettre à un lecteur de rechercher un livre. *(inchangée)*
- **REQ-F-02** — Le système doit permettre à un lecteur de consulter la disponibilité d'un ouvrage. *(inchangée)*
- **REQ-F-03** — Le système doit permettre à un bibliothécaire d'enregistrer le prêt d'un exemplaire précis à un lecteur, avec sa carte. La date de retour est calculée au moment du prêt et imprimée sur un ticket. *(modifiée — R2)*
- **REQ-F-04** — Le système doit permettre à un bibliothécaire d'enregistrer le retour d'un exemplaire. *(modifiée — R2, R6)*
- **REQ-F-05** — Le système doit permettre au bibliothécaire en chef de consulter la liste des prêts en retard du jour. *(modifiée — R13)*
- **REQ-F-06** — Le système doit permettre à un bibliothécaire d'enregistrer la prolongation d'un prêt. *(nouvelle — R3, R6)*
- **REQ-F-07** — Le système doit permettre d'annuler, le jour même, un prêt ou un retour saisi par erreur, sans jamais le supprimer. *(nouvelle — R3)*
- **REQ-F-08** — Le système doit calculer les retards et appliquer les suspensions des lecteurs. *(nouvelle — R4, R11)*
- **REQ-F-09** — Le système doit permettre d'ajouter un ouvrage et ses exemplaires. *(nouvelle — R6)*
- **REQ-F-10** — Le système doit permettre de retirer un exemplaire abîmé, sans le supprimer de l'historique. *(nouvelle — R6)*
- **REQ-F-11** — Le système doit permettre à un lecteur de voir ses prêts. *(nouvelle — R12)*
- **REQ-F-12** — Le système doit permettre au bibliothécaire en chef de marquer un ouvrage « courte durée ». *(nouvelle — R12, R14)*
- **REQ-F-13** — Le système doit permettre au bibliothécaire en chef de lever une suspension. *(nouvelle — R12)*
- **REQ-F-14** — Le système doit permettre au bibliothécaire en chef de voir, pour chaque mois et par type de lecteur, le nombre de retours, le nombre de retours en retard et le taux de retard (retours en retard ÷ retours du mois). *(nouvelle — R13)*

## Règles métier

- **RM-01** — Un lecteur a au plus 3 livres en même temps s'il est étudiant, 5 s'il est étudiant de dernière année, 6 s'il est enseignant. *(nouvelle — R5, R10)*
- **RM-02** — Un prêt dure 14 jours pour un étudiant et 30 jours pour un enseignant. *(nouvelle — R4)*
- **RM-03** — Un prêt est en retard à partir du lendemain de sa date de retour. *(nouvelle — R4)*
- **RM-04** — Une date de retour qui tombe un dimanche passe au lundi. *(nouvelle — R5)*
- **RM-05** — Un lecteur qui a un livre en retard ne peut pas emprunter. *(nouvelle — R11)*
- **RM-06** — Au retour, chaque jour de retard, dimanches compris, donne 2 jours sans emprunter, à compter du jour du retour. *(nouvelle — R11)*
- **RM-07** — Un prêt se prolonge une seule fois, de sa durée normale, à partir de la date de retour prévue, au plus tard à cette date et s'il n'est pas en retard. *(nouvelle — R3)*
- **RM-08** — Un ouvrage « courte durée » se prête 7 jours à tous les lecteurs, enseignants compris. *(nouvelle — R14)*
- **RM-09** — Un prêt « courte durée » ne se prolonge pas. *(nouvelle — R14)*
- **RM-10** — Un lecteur n'a qu'un ouvrage « courte durée » à la fois, et il compte dans sa limite. *(nouvelle — R14)*
- **RM-11** — Un exemplaire retiré ne se prête plus. *(nouvelle — R6)*
- **RM-12** — Un prêt ou un retour saisi par erreur s'annule seulement le jour même. *(nouvelle — R3)*

## Exigences non fonctionnelles

- **REQ-NF-01** — L'application doit être facile à prendre en main. *(inchangée)*

## Hors périmètre v1

- Prêt aux visiteurs extérieurs et au personnel administratif : ils consultent sur place — R1
- Suppression d'un prêt, d'un retour ou d'un exemplaire : on annule ou on retire, on ne supprime jamais — R3, R6
- Réservation en ligne d'un livre déjà emprunté — R7 (gardée au backlog en Won't, US-14)
- Prêt accordé malgré un livre en retard ou au-delà de la limite, même par le bibliothécaire en chef — R12

## Questions ouvertes

- Amendes en argent pour les retards — R8 : le client n'a pas encore décidé.
- « Disponible » (REQ-F-02, notre question 18) : quand un ouvrage a plusieurs exemplaires, suffit-il qu'un exemplaire soit en rayon ? Hypothèse : oui, au moins un exemplaire en rayon et non retiré.
- « Facile à prendre en main » (REQ-NF-01, notre question 22) : pas encore de réponse, donc pas d'indicateur ni de valeur cible.
- Supports d'accès (notre question 3) : pas de réponse.
- Notifications de rappel ou de relance (notre question 15) : pas de réponse.
- Gestion des acquisitions (notre question 21) : pas de réponse.
- Import du catalogue, des étudiants et des enseignants (R9) : qui le fait, et sous quelle forme ? Hypothèse : une seule fois au démarrage, en dehors de l'application.
- « Dernière année » (R10) : comment le système le sait-il à partir de l'année d'études importée (R9) ? Hypothèse : l'année d'études indique si l'étudiant est en dernière année.
- Gestion du catalogue (R6, R12) : qui ajoute les ouvrages et retire les exemplaires, tous les bibliothécaires ou seulement le bibliothécaire en chef ? Hypothèse : le bibliothécaire.
- Un lecteur peut-il emprunter deux exemplaires du même ouvrage ? (question venue des exemples de US-02) Hypothèse : oui, aucune règle ne l'interdit.
- Un lecteur suspendu peut-il faire prolonger un prêt en cours ? (R3, R11) Hypothèse : oui, la suspension interdit d'emprunter, pas de prolonger.
- Un exemplaire que le système croit encore prêté à un autre lecteur (son retour n'a pas été enregistré) peut-il être prêté ? (question venue du code de US-02) Hypothèse : le bibliothécaire enregistre d'abord le retour (US-04).
