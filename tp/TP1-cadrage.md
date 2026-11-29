# TP1 — Cadrage du projet

**Sujet N11 — Bibliothèque : prêts et retards** (dossier : bibliotheque-prets/)

**Équipe :** Mohamed Malik Jebabli, Mohamed Fares Ben Gharbeya, Abderahmen Amar

## 1. Vision

### Q1 — Problème métier

> *La gestion actuelle des prêts sur fiches ne permet pas à la bibliothèque de savoir en permanence qui détient quel ouvrage, ce qui rend impossibles le suivi des retards et la maîtrise des emprunts prolongés.*

### Q2 — Parties prenantes

**Citées explicitement dans la demande :**

| **Partie prenante**    | **Intérêt / attente**                                                                                                                                                                                                                                                                          |
|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Lecteurs               | Chercher un livre et connaître sa disponibilité (« les lecteurs doivent pouvoir chercher un livre et voir s'il est disponible »). *NB : la demande ne définit pas qui est « lecteur » — le contexte (6 000 étudiants, 300 enseignants) suggère les étudiants et les enseignants, à confirmer.* |
| Bibliothécaires (4)    | Gérer les prêts et le catalogue ; veulent que les manuels de cours reviennent plus vite.                                                                                                                                                                                                       |
| Bibliothécaire en chef | Suivre les retards (« le bibliothécaire en chef veut suivre les retards »).                                                                                                                                                                                                                    |
| Enseignants            | Souhaitent que leurs étudiants gardent les manuels du cours tout le semestre.                                                                                                                                                                                                                  |

**Non citées, mais concernées ou impactées :**

| **Partie prenante**                | **Intérêt / attente**                                                                                                       |
|------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| Étudiants, dont étudiants PFE      | Accéder aux ouvrages ; les étudiants de PFE attendent un quota élargi (« besoin de plus de livres que les autres »).        |
| Direction de la faculté            | Finance le projet et arbitre la tension enseignants / bibliothécaires (prêt des manuels un semestre vs retour plus rapide). |
| Service informatique de la faculté | Exploitation et maintenance de l'application (au titre de partie prenante possible, à confirmer).                           |

**À ne pas considérer comme acteurs confirmés :** lecteurs externes à la faculté, fournisseurs/éditeurs, service des acquisitions. Ils peuvent au mieux devenir des points ouverts.

### Q3 — Objectifs 

- **OBJ-01** — Réduire le temps nécessaire pour retrouver l'information « qui a quel ouvrage » de \[valeur actuelle à mesurer\] à \[valeur cible à valider\] d'ici \[délai à valider\]. *(source : « nous ne savons jamais vraiment qui a quoi »)*

- **OBJ-02** — Réduire le nombre moyen de jours de retard par prêt de \[valeur actuelle à mesurer\] à \[valeur cible à valider\] d'ici \[délai à valider\]. *(source : « suivre les retards », « limiter les abus »)*

- **OBJ-03** — Réduire la proportion de manuels de cours indisponible en rayon de \[valeur actuelle à mesurer\] à \[valeur cible à valider\] d'ici \[délai à valider\]. *(source : « ces manuels, jamais en rayon, reviennent plus vite »)*

**Rappel SMART** : Spécifique • Mesurable • Atteignable • Réaliste • Temporellement défini. Les valeurs non fournies par le client restent sous la forme \[à valider\] — elles précisent ce qu'il faudra demander au client, elles ne s'inventent pas.

### Q4 — Objectif le plus difficile à mesurer

**« Facile à prendre en main » (dernière phrase de la demande).** « Facile » est subjectif : il n'existe ni indicateur ni valeur cible. Pour le rendre mesurable il faudrait définir un indicateur — temps de formation nécessaire, nombre d'étapes pour enregistrer un prêt, taux d'erreurs de saisie lors d'un test — puis fixer une cible avec le client.

**Remarque complémentaire :** « limiter les abus » est également difficile à mesurer tant que le client n'a pas défini ce qu'est un « abus » (seuil de durée ? nombre d'ouvrages ?) et l'effet attendu de la limitation.

## 2. Périmètre

### Q5 — Tableau connu / inconnu

| **Élément**                                                                                   | **Catégorie**                 | **Source ou justification**                                                                           |
|-----------------------------------------------------------------------------------------------|-------------------------------|-------------------------------------------------------------------------------------------------------|
| Chercher un livre                                                                             | Dans le périmètre             | « Les lecteurs doivent pouvoir chercher un livre » — explicitement demandé                            |
| Voir la disponibilité d'un ouvrage                                                            | Dans le périmètre, à préciser | « …et voir s'il est disponible » — demandé, mais le sens de « disponible » est à préciser (voir Q12)  |
| Gérer les prêts (enregistrer prêts et retours)                                                | Dans le périmètre, à préciser | « Les bibliothécaires doivent gérer les prêts » — demandé, mais le verbe « gérer » est ambigu         |
| Gérer le catalogue                                                                            | Dans le périmètre, à préciser | « …et le catalogue » — demandé, mais le verbe « gérer » est ambigu                                    |
| Suivre les retards                                                                            | Dans le périmètre, à préciser | « Le bibliothécaire en chef veut suivre les retards » (consultation ? statistiques ? relances ?)      |
| Application facile à prendre en main                                                          | Contrainte (qualité, BNF)     | « L'application doit être facile à prendre en main » — explicite mais non mesurable en l'état         |
| Volumétrie : 12 000 ouvrages, 6 000 étudiants, 300 enseignants, 4 bibliothécaires + 1 en chef | Contrainte (contexte)         | En-tête de la demande                                                                                 |
| Quota élargi pour les étudiants PFE                                                           | Règle métier demandée         | « ont besoin de plus de livres que les autres » — le principe est demandé, les valeurs sont inconnues |
| Prêt longue durée des manuels du cours                                                        | Tension à arbitrer            | Enseignants : « tout le semestre » vs bibliothécaires : « reviennent plus vite »                      |
| Chaque ouvrage possède une cote / un identifiant unique                                       | Hypothèse                     | Non indiqué → à valider                                                                               |
| Les lecteurs sont identifiés par un compte ou une carte universitaire existante               | Hypothèse                     | Non indiqué → à valider                                                                               |
| Un lecteur peut emprunter plusieurs ouvrages simultanément                                    | Hypothèse                     | Non indiqué → à valider                                                                               |
| Durée maximale d'un prêt standard                                                             | Point ouvert                  | Non précisé                                                                                           |
| Nombre maximum d'ouvrages par lecteur                                                         | Point ouvert                  | Non précisé                                                                                           |
| Sanctions en cas de retard (relance, suspension, amende)                                      | Point ouvert                  | « Limiter les abus » est demandé sans préciser le moyen                                               |
| Réservation d'un ouvrage déjà emprunté (file d'attente)                                       | Point ouvert                  | Non précisé                                                                                           |
| Prolongation d'un prêt possible ? Par qui ?                                                   | Point ouvert                  | Non précisé                                                                                           |
| Définition exacte des « lecteurs » (étudiants, enseignants, personnel, externes)              | Point ouvert                  | Non précisé                                                                                           |
| La gestion des acquisitions (achats d'ouvrages, fournisseurs) est-elle incluse ?              | Point ouvert                  | Non précisé                                                                                           |

**Rappel —** Une hypothèse n'est jamais une exigence : tant qu'elle n'est pas confirmée par le client, elle doit apparaître aussi comme point ouvert.

### Q6 — Hors périmètre

La demande contient peu d'éléments permettant de déclarer avec certitude une fonctionnalité « hors périmètre ». Exemple d'élément que nous proposerions d'exclure : **la gestion des acquisitions** (achat de nouveaux ouvrages, relations fournisseurs, budget) — **aucune phrase de la demande ne justifie son inclusion** ; la formulation la plus rigoureuse reste « aucune information ne la justifie », donc nous la classons aussi en point ouvert (voir Q5).

De même, la numérisation des ouvrages (e-books), la réservation des salles de lecture et le paiement d'amendes en ligne ne sont mentionnés nulle part : ils ne peuvent pas être déclarés dans le périmètre, mais l'exclusion définitive relève du client.

## 3. Exigences

### Rappel BF / BNF / exigence

| **Notion**                   | **Question**                                         | **Exemple (notre sujet)** |
|------------------------------|------------------------------------------------------|---------------------------|
| Besoin fonctionnel (BF)      | Que doit faire le système ?                          | Enregistrer un prêt       |
| Besoin non fonctionnel (BNF) | Avec quelles qualités ou contraintes ?               | Facilité de prise en main |
| Exigence                     | Comment le formuler de façon précise et vérifiable ? | « Le système doit… »      |

### Q7 — Premières exigences (traçabilité vers la demande)

| **ID**    | **Exigence**                                                                                      | **Type (F / NF)** | **Source**                                             |
|-----------|---------------------------------------------------------------------------------------------------|-------------------|--------------------------------------------------------|
| REQ-F-01  | Le système doit permettre à un lecteur de rechercher un livre.                                    | F                 | « Les lecteurs doivent pouvoir chercher un livre… »    |
| REQ-F-02  | Le système doit permettre à un lecteur de consulter la disponibilité d'un ouvrage.                | F                 | « …et voir s'il est disponible. »                      |
| REQ-F-03  | Le système doit permettre à un bibliothécaire d'enregistrer un prêt d'un ouvrage pour un lecteur. | F                 | « Les bibliothécaires doivent gérer les prêts… »       |
| REQ-F-04  | Le système doit permettre à un bibliothécaire d'enregistrer le retour d'un ouvrage.               | F                 | « Les bibliothécaires doivent gérer les prêts… »       |
| REQ-F-05  | Le système doit permettre au bibliothécaire en chef de consulter la liste des prêts en retard.    | F                 | « Le bibliothécaire en chef veut suivre les retards. » |
| REQ-NF-01 | L'application doit être facile à prendre en main.                                                 | NF                | « L'application doit être facile à prendre en main. »  |

**Notes de rigueur :**

- REQ-F-01 et REQ-F-02 ne précisent pas les critères de recherche (titre, auteur, thème…) : les ajouter reviendrait à inventer une fonctionnalité — c'est un point ouvert.

- REQ-F-03 parle d'« un prêt d'un ouvrage » : la distinction ouvrage / exemplaire physique reste à confirmer (voir Q12).

- REQ-F-05 ne précise pas ce que « suivre les retards » recouvre au-delà de la consultation d'une liste : à préciser avec le client.

- REQ-NF-01 reprend la phrase du client telle quelle : elle n'est **pas vérifiable en l'état** et doit être raffinée (voir Q9).

**Vérification des critères de qualité :** chaque exigence commence par « Le système doit… », n'exprime qu'une seule idée et n'introduit aucune fonctionnalité non demandée par le client.

### Q8 — Critique des exigences d'une autre équipe (transposées à notre sujet)

**REQ-F-06 — « Le système doit permettre aux bibliothécaires de gérer les prêts et le catalogue. »**

- *Problèmes :* (1) le verbe « gérer » est ambigu — enregistrer un prêt ? un retour ? une prolongation ? ajouter, modifier ou supprimer une notice ? gérer les exemplaires ? (2) l'exigence contient **deux idées** (les prêts et le catalogue) : elle n'est pas atomique.

- *Réponse attendue :* ne pas inventer les opérations. Découper en exigences distinctes (cf. REQ-F-03/04/05) et transformer l'ambiguïté en questions client : « Quelles opérations composent la gestion des prêts ? Celles du catalogue ? »

**REQ-NF-02 — « L'application doit être accessible depuis un ordinateur et un smartphone. »**

- *Problème (relecture mot par mot) :* la demande du client ne mentionne **aucun support d'accès** — ni ordinateur, ni téléphone. Cette exigence invente une contrainte absente de la demande. (Dans le TP de référence, le client parlait d'« un ordinateur **ou** un téléphone » : l'équipe avait remplacé « ou » par « et » et « téléphone » par « smartphone » — deux altérations typiques d'une exigence mal tracée.)

- *Réponse attendue :* supprimer l'exigence ou la reformuler en point ouvert : « Sur quels supports l'application doit-elle être accessible ? »

### Q9 — « Facile à prendre en main » n'est pas vérifiable en l'état

**Pourquoi :** « facile » est subjectif, non quantifié, sans indicateur ni valeur cible : deux personnes peuvent juger la même application « facile » et « difficile ». On ne peut donc pas concevoir de test qui réussisse ou échoue.

**Questions à poser au client (sans inventer de valeur cible) :**

- Quel temps de prise en main (ou de formation) est acceptable pour un bibliothécaire ?

- Combien d'étapes maximum acceptez-vous pour enregistrer un prêt ?

- Un nouveau bibliothécaire doit-il être autonome sans formation ? En combien de temps ?

- Quel taux d'erreurs de saisie maximum acceptez-vous lors d'un test ?

- Les lecteurs doivent-ils pouvoir utiliser l'application sans assistance du personnel ?

## 4. Analyse critique assistée par IA

Démarche : analyse humaine d'abord (parties 1 à 3), puis sortie IA obtenue avec le prompt du TP (adapté à notre sujet) :

> *« Analyse cette demande client pour un système de gestion des prêts d'une bibliothèque universitaire. Identifie les ambiguïtés, les informations manquantes et les questions qui devraient être posées au client. N'invente pas de nouvelles exigences. »*

La sortie IA complète figure en **annexe**. Validation : IA → suggestion → validation humaine → décision.

### Q10 — Classement des propositions de l'IA

| **N°** | **Proposition IA**                                                                                                       | **Décision**               | **Justification (preuve dans la demande ?)**                                                          |
|--------|--------------------------------------------------------------------------------------------------------------------------|----------------------------|-------------------------------------------------------------------------------------------------------|
| 1      | Préciser la définition d'un « prêt en retard » et ce que « suivre les retards » recouvre (liste, statistiques, relances) | **Acceptée**               | Ambiguïté réelle, directement issue du texte (« suivre les retards », « limiter les abus »)           |
| 2      | Authentification des lecteurs via le compte/carte universitaire existant                                                 | **À valider**              | Plausible mais absente de la demande ; ne pas imposer de mécanisme                                    |
| 3      | Réservation d'un ouvrage déjà emprunté (file d'attente)                                                                  | **À valider**              | Plausible mais non demandée ; devient un point ouvert, pas une exigence                               |
| 4      | « Gérer le catalogue » : ajouter, modifier, supprimer des notices, gérer les exemplaires                                 | **Acceptée** (l'ambiguïté) | L'ambiguïté de « gérer » est dans le texte ; les opérations elles-mêmes restent à confirmer           |
| 5      | Notifications : rappel avant la date de retour et relance en cas de retard                                               | **Rejetée** comme exigence | Fonction et délais inventés ; peut au mieux devenir une question au client                            |
| 6      | Suspension automatique des droits d'emprunt après N jours de retard                                                      | **À valider**              | « Limiter les abus » est demandé sans préciser le moyen ; règle métier à confirmer, valeurs inconnues |
| 7      | Lecteur de codes-barres / scan d'ISBN au bureau de prêt                                                                  | **Rejetée**                | Choix technique non demandé par le client                                                             |
| 8      | Statut « étudiant PFE » administré (ex. par la scolarité) pour appliquer le quota élargi                                 | **À valider**              | Le besoin de quota élargi est justifié, pas le mécanisme d'identification des PFE                     |
| 9      | Recherche en plein texte dans le contenu des ouvrages                                                                    | **Rejetée**                | Hors sujet : la demande porte sur la disponibilité, pas l'accès au contenu                            |
| 10     | Quotas différenciés d'emprunt (étudiants / enseignants / PFE) avec des valeurs précises                                  | **À valider**              | Questions métier légitimes mais aucune valeur n'est fournie : ne pas inventer                         |
| 11     | Module d'amendes de retard avec paiement en ligne                                                                        | **Rejetée**                | Aucun support dans la demande                                                                         |
| 12     | « Facile à prendre en main » non mesurable : définir un indicateur et une cible avec le client                           | **Acceptée**               | Problème réel ; cf. Q9                                                                                |

### Q11 — Proposition plausible mais inventée

**Exemple privilégié : les notifications (rappel avant la date de retour + relance en cas de retard).**

- *Pourquoi elle est convaincante :* courante dans les vraies bibliothèques, utile en apparence, professionnelle, rien ne la rend absurde — elle « complète » naturellement le suivi des retards.

- *Pourquoi elle est dangereuse si acceptée sans vérification :* elle élargit le périmètre, introduit une infrastructure d'envoi d'e-mails, de nouvelles règles (délais, relances), des tests et des coûts, sans validation du client. Surtout, elle peut masquer le vrai besoin : « limiter les abus » pourrait être satisfait autrement (règles de prêt, sanctions au bureau). Une proposition plausible n'est pas automatiquement une exigence valide.

### Q12 — Ambiguïté détectée grâce à l'IA

**La notion de « disponible ».** L'IA a relevé que la demande ne distingue pas l'**ouvrage** (la notice bibliographique) de ses **exemplaires physiques** : pour un ouvrage possédé en plusieurs exemplaires, « disponible » signifie-t-il « au moins un exemplaire en rayon » ? Que voit le lecteur quand 3 exemplaires sur 4 sont sortis ?

Notre équipe n'avait pas identifié cette ambiguïté car nous pensions « livre » au singulier. Elle est critique : elle conditionne le modèle de données (ouvrage vs exemplaire), l'affichage de la disponibilité et toutes les règles de prêt.

## Annexe — Sortie IA fournie

Réponse obtenue avec le prompt de la partie 4 (adapté au sujet N11). Elle contient volontairement des propositions pertinentes, discutables et inventées — voir le classement en Q10.

> ***Analyse de la demande — système de gestion des prêts d'une bibliothèque universitaire***

>

> *1. **Définition d'un retard** : la demande demande de « suivre les retards » sans définir ce qu'est un retard (date de retour dépassée ?) ni ce que « suivre » recouvre (liste, statistiques, relances).*
>
> *2. **Authentification** : la demande ne précise pas comment les lecteurs s'identifient. Faut-il réutiliser le compte/carte universitaire existant ?*
>
> *3. **Réservation d'un ouvrage emprunté** : rien n'indique si un lecteur peut réserver un ouvrage déjà sorti (file d'attente) ni être prévenu de son retour.*
>
> *4. **Sens de « gérer le catalogue »** : s'agit-il d'ajouter, modifier, supprimer des notices, de gérer les exemplaires et les cotes, de retirer des ouvrages ?*
>
> *5. **Notifications** : le système devrait envoyer un rappel par e-mail avant la date de retour et une relance en cas de retard.*
>
> *6. **Sanctions** : « limiter les abus » pourrait se traduire par une suspension automatique des droits d'emprunt après N jours de retard, avec N à déterminer.*
>
> *7. **Code-barres** : il est recommandé d'équiper le bureau de prêt d'un lecteur de codes-barres pour scanner les ISBN.*
>
> *8. **Statut PFE** : pour appliquer le quota élargi, il faudrait un statut « étudiant PFE » validé par la scolarité.*
>
> *9. **Recherche plein texte** : la recherche pourrait porter aussi sur le contenu des ouvrages, pas seulement sur le catalogue.*
>
> *10. **Quotas différenciés** : quels nombres maximaux d'emprunts pour les étudiants, les enseignants et les étudiants PFE ? Quelle durée pour chaque catégorie ?*
>
> *11. **Amendes** : prévoir un module de calcul et de paiement en ligne des amendes de retard.*
>
> *12. **« Facile à prendre en main »** : critère non mesurable en l'état ; définir un indicateur (temps d'enregistrement d'un prêt, temps de formation) et une valeur cible à fixer avec le client.*
