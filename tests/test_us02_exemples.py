"""US-02 — Enregistrer un prêt : un test par exemple de la story
(docs/stories/US-02-enregistrer-un-pret.md, tableau des exemples).
Chaque demande part de la situation de conftest.py : les demandes ne s'enchaînent pas."""
import pytest

from app.service import Conflit, RegleNonRespectee

EXEMPLES = [
    # n°  lecteur          exemplaire  décision                           code HTTP
    (1,  "Sara",          "L1-a",     "acceptée, retour le 2026-12-18",  201),
    (2,  "Mme Trabelsi",  "L1-a",     "acceptée, retour le 2027-01-04",  201),
    (3,  "Sara",          "M1-a",     "acceptée, retour le 2026-12-11",  201),
    (4,  "Mme Trabelsi",  "M1-a",     "acceptée, retour le 2026-12-11",  201),
    (5,  "Youssef",       "L1-a",     "RM-01",                           409),
    (6,  "Ines",          "L1-a",     "acceptée, retour le 2026-12-18",  201),
    (7,  "Omar",          "L1-a",     "RM-01",                           409),
    (8,  "M. Haddad",     "L1-a",     "RM-01",                           409),
    (9,  "Karim",         "L1-a",     "RM-01",                           409),
    (10, "Sami",          "M1-a",     "RM-10",                           409),
    (11, "Nour",          "L1-a",     "acceptée, retour le 2026-12-18",  201),
    (12, "Amine",         "L1-a",     "RM-05",                           409),
    (13, "Lina",          "L1-a",     "RM-06",                           409),
    (14, "Rim",           "L1-a",     "acceptée, retour le 2026-12-18",  201),
    (15, "Sara",          "L3-a",     "RM-11",                           400),
    (16, "Sara",          "L4-b",     "acceptée, retour le 2026-12-18",  201),  # hypothèse de la question ouverte
]

par_exemple = pytest.mark.parametrize(
    "n, lecteur, exemplaire, attendu, code", EXEMPLES,
    ids=[f"exemple {e[0]}" for e in EXEMPLES])


def decision(service, carte, exemplaire):
    """« acceptée, retour le … », ou le message de refus (qui cite la règle)."""
    try:
        pret = service.enregistrer_pret(carte, exemplaire)
        return f"acceptée, retour le {pret.dateRetourPrevue.isoformat()}"
    except (RegleNonRespectee, Conflit) as refus:
        return str(refus)


@par_exemple
def test_regle(service, cartes, n, lecteur, exemplaire, attendu, code):
    """Le Service, sans HTTP : la bonne décision, pour la bonne règle (et la bonne date de retour)."""
    assert attendu in decision(service, cartes[lecteur], exemplaire)


@par_exemple
def test_contrat(client, cartes, n, lecteur, exemplaire, attendu, code):
    """L'API : même demande, même code HTTP que dans la story."""
    reponse = client.post("/prets", json={"carte": cartes[lecteur], "exemplaire": exemplaire})
    assert reponse.status_code == code
