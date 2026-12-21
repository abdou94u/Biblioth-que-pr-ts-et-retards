"""Couche Service : applique les règles métier (ADR-001)."""
import datetime

from app.modeles import Pret


class RegleNonRespectee(Exception):
    """La demande elle-même est fausse : code 400."""


class Conflit(Exception):
    """La demande est correcte, mais la situation actuelle du lecteur l'empêche : code 409."""


# RM-01 : combien de livres en même temps ?
LIMITE_ETUDIANT = 3
LIMITE_DERNIERE_ANNEE = 5
LIMITE_ENSEIGNANT = 6

# RM-02 et RM-08 : combien de jours dure un prêt ?
DUREE_ETUDIANT = 14
DUREE_ENSEIGNANT = 30
DUREE_COURTE = 7

DIMANCHE = 6  # date.weekday() : 0 = lundi … 6 = dimanche


def limite(lecteur):
    """RM-01 : le nombre de livres que ce lecteur peut avoir en même temps, et qui il est."""
    if lecteur.type == "enseignant":
        return LIMITE_ENSEIGNANT, "un enseignant"
    if lecteur.derniereAnnee:
        return LIMITE_DERNIERE_ANNEE, "un étudiant de dernière année"
    return LIMITE_ETUDIANT, "un étudiant"


def date_de_retour(date_pret, lecteur, ouvrage):
    """RM-02, RM-08 : la durée du prêt ; RM-04 : un dimanche passe au lundi."""
    if ouvrage.courteDuree:
        duree = DUREE_COURTE
    elif lecteur.type == "enseignant":
        duree = DUREE_ENSEIGNANT
    else:
        duree = DUREE_ETUDIANT
    retour = date_pret + datetime.timedelta(days=duree)
    if retour.weekday() == DIMANCHE:
        retour += datetime.timedelta(days=1)
    return retour


def jj_mm_aaaa(date):
    return date.strftime("%d/%m/%Y")


class ServicePret:
    def __init__(self, depot, aujourd_hui=datetime.date.today):
        self.depot = depot
        # Une fonction qui donne la date du jour. Les tests la fixent au
        # vendredi 4 décembre 2026, la situation des exemples de US-02.
        self.aujourd_hui = aujourd_hui

    def enregistrer_pret(self, carte, code_exemplaire):
        """US-02 — plan : docs/modeles/sequence-enregistrer-pret.drawio.png"""
        aujourd_hui = self.aujourd_hui()

        # 1. Lire l'exemplaire et son ouvrage. Exemplaire retiré ?
        exemplaire, ouvrage = self.depot.lire_exemplaire_et_ouvrage(code_exemplaire)
        if exemplaire is None:
            raise RegleNonRespectee(f"L'exemplaire {code_exemplaire} n'existe pas.")
        if exemplaire.retire:
            raise RegleNonRespectee(
                f"L'exemplaire {exemplaire.code} est retiré, il ne se prête plus (RM-11).")

        # 2. Lire le lecteur et ses prêts. Retard ou suspension ?
        lecteur, prets = self.depot.lire_lecteur_et_prets(carte)
        if lecteur is None:
            raise RegleNonRespectee(f"Aucun lecteur n'a la carte {carte}.")
        if any(pret.dateRetourPrevue < aujourd_hui for pret in prets):
            raise Conflit("Le lecteur a un livre en retard (RM-05).")
        if lecteur.dateReprise and aujourd_hui < lecteur.dateReprise:
            dernier_jour = lecteur.dateReprise - datetime.timedelta(days=1)
            raise Conflit(f"Le lecteur est suspendu jusqu'au {jj_mm_aaaa(dernier_jour)} inclus (RM-06).")

        # 3. Limite atteinte ?
        maximum, qui = limite(lecteur)
        if len(prets) >= maximum:
            message = f"Limite atteinte : {qui} a au plus {maximum} livres en même temps (RM-01)."
            if any(pret.courteDuree for pret in prets):
                message += " Son ouvrage « courte durée » compte dans la limite (RM-10)."
            raise Conflit(message)
        if ouvrage.courteDuree and any(pret.courteDuree for pret in prets):
            raise Conflit("Le lecteur a déjà un ouvrage « courte durée » : un seul à la fois (RM-10).")

        # 4. Calculer la date de retour, imprimée sur le ticket (REQ-F-03), puis enregistrer le prêt.
        return self.depot.enregistrer(Pret(
            lecteur=lecteur.numeroCarte, exemplaire=exemplaire.code, datePret=aujourd_hui,
            dateRetourPrevue=date_de_retour(aujourd_hui, lecteur, ouvrage),
            statut="en cours", courteDuree=ouvrage.courteDuree))
