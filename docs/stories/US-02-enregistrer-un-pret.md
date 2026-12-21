# US-02 — Enregistrer un prêt

En tant que bibliothécaire, je veux enregistrer le prêt d'un exemplaire à un
lecteur afin de savoir qui a le livre et quand il doit le rendre.

**Exigences liées :** REQ-F-03, REQ-F-08, RM-01, RM-02, RM-03, RM-04, RM-05,
RM-06, RM-08, RM-10, RM-11

## Exemples

Situation de départ : nous sommes le vendredi 4 décembre 2026.

Lecteurs :
- Sara (étudiante) : 1 prêt en cours, l'exemplaire L4-a.
- Youssef (étudiant) : 3 prêts en cours.
- Ines (étudiante de dernière année) : 4 prêts en cours.
- Omar (étudiant de dernière année) : 5 prêts en cours.
- Karim (étudiant) : 3 prêts en cours, dont le manuel « courte durée » M1-b.
- Sami (étudiant) : 1 prêt en cours, le manuel « courte durée » M2-b.
- Nour (étudiante) : 1 prêt à rendre aujourd'hui, le 4/12.
- Amine (étudiant) : 1 prêt en retard, à rendre le mardi 1/12.
- Lina (étudiante) : a rendu le lundi 30/11 un livre prévu pour le vendredi 27/11, avec 3 jours de retard. Elle peut emprunter de nouveau à partir du 6/12.
- Rim (étudiante) : a rendu le lundi 30/11 un livre prévu pour le samedi 28/11, avec 2 jours de retard. Elle peut emprunter de nouveau à partir du 4/12.
- Mme Trabelsi (enseignante) : 5 prêts en cours.
- M. Haddad (enseignant) : 6 prêts en cours.

Exemplaires :
- L1-a : livre normal, disponible.
- L3-a : exemplaire retiré (abîmé).
- L4-b : deuxième exemplaire de l'ouvrage L4, disponible. Sara a déjà L4-a.
- M1-a : manuel « courte durée », disponible.

Chaque demande part de cette situation : les demandes ne s'enchaînent pas.

| #  | Demande                   | Décision                            | Règle | Code HTTP |
|----|---------------------------|-------------------------------------|-------|-----------|
| 1  | Sara emprunte L1-a        | Acceptée, retour le vendredi 18/12  | RM-02 : 14 jours pour un étudiant | 201 |
| 2  | Mme Trabelsi emprunte L1-a | Acceptée, retour le lundi 4/01/2027 | RM-02, RM-04 : 30 jours, et le 3/01 est un dimanche | 201 |
| 3  | Sara emprunte M1-a        | Acceptée, retour le vendredi 11/12  | RM-08 : 7 jours | 201 |
| 4  | Mme Trabelsi emprunte M1-a | Acceptée, retour le vendredi 11/12 | RM-08 : 7 jours, enseignants compris | 201 |
| 5  | Youssef emprunte L1-a     | Refusée                             | RM-01 : déjà 3 livres | 409 |
| 6  | Ines emprunte L1-a        | Acceptée, retour le vendredi 18/12  | RM-01 : 5e livre autorisé en dernière année | 201 |
| 7  | Omar emprunte L1-a        | Refusée                             | RM-01 : déjà 5 livres en dernière année | 409 |
| 8  | M. Haddad emprunte L1-a   | Refusée                             | RM-01 : déjà 6 livres | 409 |
| 9  | Karim emprunte L1-a       | Refusée                             | RM-01 : déjà 3 livres, le manuel « courte durée » compte dans la limite (RM-10) | 409 |
| 10 | Sami emprunte M1-a        | Refusée                             | RM-10 : il a déjà un manuel « courte durée » | 409 |
| 11 | Nour emprunte L1-a        | Acceptée, retour le vendredi 18/12  | RM-03 : son prêt n'est pas encore en retard | 201 |
| 12 | Amine emprunte L1-a       | Refusée                             | RM-05 : il a un livre en retard | 409 |
| 13 | Lina emprunte L1-a        | Refusée                             | RM-06 : suspendue jusqu'au 5/12 inclus | 409 |
| 14 | Rim emprunte L1-a         | Acceptée, retour le vendredi 18/12  | RM-06 : elle peut emprunter de nouveau à partir d'aujourd'hui | 201 |
| 15 | Sara emprunte L3-a        | Refusée                             | RM-11 : exemplaire retiré | 400 |
| 16 | Sara emprunte L4-b        | À confirmer (hypothèse : acceptée, retour le vendredi 18/12) | Question ouverte : deux exemplaires du même ouvrage | 201 (hypothèse) |

400 : la demande elle-même est fausse (exemplaire retiré, données mal écrites). La renvoyer telle quelle donnera toujours 400.
409 : la demande est correcte, mais la situation actuelle du lecteur l'empêche (limite, retard, suspension). Elle pourra réussir plus tard.

## Critères d'acceptation

Chaque critère coché a son test : `tests/test_us02_criteres.py`. Chaque exemple a aussi ses deux tests : `tests/test_us02_exemples.py`.

- [x] Étant donné que nous sommes le vendredi 4 décembre et que Sara, étudiante,
  a 1 prêt en cours, quand le bibliothécaire enregistre le prêt de L1-a à Sara,
  alors le prêt est accepté et le ticket indique le vendredi 18 décembre comme
  date de retour.
- [x] Étant donné que nous sommes le vendredi 4 décembre et que Mme Trabelsi,
  enseignante, a 5 prêts en cours, quand le bibliothécaire enregistre le prêt de
  L1-a à Mme Trabelsi, alors le prêt est accepté et la date de retour est le
  lundi 4 janvier, car le 3 janvier est un dimanche.
- [x] Étant donné que M1-a est un manuel « courte durée », quand le bibliothécaire
  enregistre le prêt de M1-a à Mme Trabelsi le vendredi 4 décembre, alors le prêt
  est accepté et la date de retour est le vendredi 11 décembre.
- [x] Étant donné que Youssef, étudiant, a déjà 3 prêts en cours, quand le
  bibliothécaire enregistre le prêt de L1-a à Youssef, alors le prêt est refusé
  et un message indique que sa limite de 3 livres est atteinte.
- [x] Étant donné qu'Ines, étudiante de dernière année, a 4 prêts en cours, quand
  le bibliothécaire enregistre le prêt de L1-a à Ines, alors le prêt est accepté.
- [x] Étant donné que Sami a déjà le manuel « courte durée » M2-b, quand le
  bibliothécaire enregistre le prêt du manuel M1-a à Sami, alors le prêt est
  refusé et un message indique qu'il a déjà un ouvrage « courte durée ».
- [x] Étant donné qu'Amine devait rendre un livre le mardi 1er décembre et ne
  l'a pas rendu, quand le bibliothécaire enregistre le prêt de L1-a à Amine le
  vendredi 4 décembre, alors le prêt est refusé et un message indique qu'il a un
  livre en retard.
- [x] Étant donné que Lina peut emprunter de nouveau à partir du 6 décembre,
  quand le bibliothécaire enregistre le prêt de L1-a à Lina le vendredi
  4 décembre, alors le prêt est refusé et un message indique qu'elle est
  suspendue jusqu'au 5 décembre inclus.
- [x] Étant donné que L3-a est un exemplaire retiré, quand le bibliothécaire
  enregistre le prêt de L3-a à Sara, alors le prêt est refusé et un message
  indique que cet exemplaire ne se prête plus.

## Questions ouvertes
- Ligne 16 (Sara emprunte L4-b alors qu'elle a déjà L4-a) : les réponses du
  client ne disent pas si un lecteur peut avoir deux exemplaires du même
  ouvrage. On pose la question au client. Hypothèse en attendant : le prêt est
  accepté, car aucune règle ne l'interdit.
- Un exemplaire que le système croit encore prêté à un autre lecteur (son
  retour n'a pas été enregistré) : peut-on le prêter ? Les réponses du client
  ne le disent pas. Hypothèse en attendant : le bibliothécaire enregistre
  d'abord le retour (US-04). Ce cas n'est pas traité dans cette story.
