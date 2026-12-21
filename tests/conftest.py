"""Les données de départ de chaque test. pytest les recrée avant chaque test.
C'est la situation des exemples de US-02 (docs/stories/US-02-enregistrer-un-pret.md)."""
import datetime

import pytest
from fastapi.testclient import TestClient

from app.depot import Depot
from app.main import creer_app
from app.modeles import Exemplaire, Lecteur, Ouvrage, Pret
from app.service import ServicePret

AUJOURD_HUI = datetime.date(2026, 12, 4)  # le vendredi 4 décembre 2026

# Le numéro de carte de chaque lecteur des exemples.
CARTES = {
    "Sara": "E-1001", "Youssef": "E-1002", "Ines": "E-1003", "Omar": "E-1004",
    "Karim": "E-1005", "Sami": "E-1006", "Nour": "E-1007", "Amine": "E-1008",
    "Lina": "E-1009", "Rim": "E-1010",
    "Mme Trabelsi": "P-2001", "M. Haddad": "P-2002",
}


def le(jour, mois):
    """Une date de l'automne 2026 : le(4, 12) est le 4 décembre 2026."""
    return datetime.date(2026, mois, jour)


class Situation:
    """Aide à remplir le dépôt : crée l'ouvrage et l'exemplaire d'un prêt s'ils n'existent pas."""

    def __init__(self, depot):
        self.depot = depot
        self.ouvrages = set()
        self.exemplaires = set()

    def exemplaire(self, code, courte_duree=False, retire=False):
        ouvrage = code.split("-")[0]  # « L4-b » appartient à l'ouvrage « L4 »
        if ouvrage not in self.ouvrages:
            self.depot.ajouter_ouvrage(Ouvrage(code=ouvrage, titre=f"Ouvrage {ouvrage}",
                                               courteDuree=courte_duree))
            self.ouvrages.add(ouvrage)
        if code not in self.exemplaires:
            self.depot.ajouter_exemplaire(Exemplaire(code=code, ouvrage=ouvrage, retire=retire))
            self.exemplaires.add(code)

    def lecteur(self, nom, type="étudiant", derniere_annee=False, date_reprise=None):
        self.depot.ajouter_lecteur(Lecteur(
            numeroCarte=CARTES[nom], nom=nom, type=type,
            anneeEtudes=None if type == "enseignant" else (3 if derniere_annee else 2),
            derniereAnnee=derniere_annee, dateReprise=date_reprise))

    def pret(self, nom, code, date_pret, retour_prevu, courte_duree=False, rendu_le=None):
        self.exemplaire(code, courte_duree=courte_duree)
        self.depot.enregistrer(Pret(
            lecteur=CARTES[nom], exemplaire=code, datePret=date_pret, dateRetourPrevue=retour_prevu,
            dateRetour=rendu_le, statut="rendu" if rendu_le else "en cours"))

    def prets_en_cours(self, nom, nombre, prefixe):
        """Des prêts en cours, pas en retard : empruntés le jeudi 26/11, à rendre le jeudi 10/12
        (14 jours) pour un étudiant ; le vendredi 20/11, à rendre le lundi 21/12 (30 jours,
        le 20/12 est un dimanche) pour un enseignant."""
        enseignant = nom in ("Mme Trabelsi", "M. Haddad")
        debut, fin = (le(20, 11), le(21, 12)) if enseignant else (le(26, 11), le(10, 12))
        for i in range(1, nombre + 1):
            self.pret(nom, f"{prefixe}{i}-a", debut, fin)


@pytest.fixture
def depot():
    """Étant donné : la situation des exemples de US-02, le vendredi 4 décembre 2026."""
    depot = Depot()
    s = Situation(depot)

    # Exemplaires
    s.exemplaire("L1-a")                       # livre normal, disponible
    s.exemplaire("L3-a", retire=True)          # exemplaire retiré (abîmé)
    s.exemplaire("L4-a")                       # premier exemplaire de L4 : Sara l'a
    s.exemplaire("L4-b")                       # deuxième exemplaire de L4, disponible
    s.exemplaire("M1-a", courte_duree=True)    # manuel « courte durée », disponible
    s.exemplaire("M1-b", courte_duree=True)    # Karim l'a
    s.exemplaire("M2-b", courte_duree=True)    # Sami l'a

    # Lecteurs
    s.lecteur("Sara")
    s.lecteur("Youssef")
    s.lecteur("Ines", derniere_annee=True)
    s.lecteur("Omar", derniere_annee=True)
    s.lecteur("Karim")
    s.lecteur("Sami")
    s.lecteur("Nour")
    s.lecteur("Amine")
    s.lecteur("Lina", date_reprise=le(6, 12))  # 3 jours de retard : 6 jours sans emprunter
    s.lecteur("Rim", date_reprise=le(4, 12))   # 2 jours de retard : 4 jours sans emprunter
    s.lecteur("Mme Trabelsi", type="enseignant")
    s.lecteur("M. Haddad", type="enseignant")

    # Prêts
    s.pret("Sara", "L4-a", le(26, 11), le(10, 12))                        # 1 prêt
    s.prets_en_cours("Youssef", 3, "Y")                                    # 3 prêts
    s.prets_en_cours("Ines", 4, "I")                                       # 4 prêts
    s.prets_en_cours("Omar", 5, "O")                                       # 5 prêts
    s.prets_en_cours("Karim", 2, "K")                                      # 3 prêts, dont…
    s.pret("Karim", "M1-b", le(1, 12), le(8, 12), courte_duree=True)       # … le manuel M1-b
    s.pret("Sami", "M2-b", le(2, 12), le(9, 12), courte_duree=True)        # le manuel M2-b
    s.pret("Nour", "N1-a", le(20, 11), le(4, 12))                          # à rendre aujourd'hui
    s.pret("Amine", "A1-a", le(17, 11), le(1, 12))                         # en retard depuis le 2/12
    s.pret("Lina", "L5-a", le(13, 11), le(27, 11), rendu_le=le(30, 11))    # rendu avec 3 jours de retard
    s.pret("Rim", "L8-a", le(14, 11), le(28, 11), rendu_le=le(30, 11))     # rendu avec 2 jours de retard
    s.prets_en_cours("Mme Trabelsi", 5, "T")                               # 5 prêts
    s.prets_en_cours("M. Haddad", 6, "H")                                  # 6 prêts
    return depot


@pytest.fixture
def cartes():
    """Le numéro de carte de chaque lecteur, par son nom."""
    return CARTES


@pytest.fixture
def service(depot):
    """Le Service seul, sans HTTP. Aujourd'hui : le vendredi 4 décembre 2026."""
    return ServicePret(depot, aujourd_hui=lambda: AUJOURD_HUI)


@pytest.fixture
def client(depot):
    """Un client qui envoie de vraies requêtes HTTP à l'API. Aujourd'hui : le vendredi 4 décembre 2026."""
    return TestClient(creer_app(depot, aujourd_hui=lambda: AUJOURD_HUI))
