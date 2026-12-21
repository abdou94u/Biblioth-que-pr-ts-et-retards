"""US-02 — Enregistrer un prêt : un test par critère d'acceptation
(docs/stories/US-02-enregistrer-un-pret.md). Chaque critère passe par l'API,
comme le bibliothécaire au comptoir, et vérifie ce qu'il voit : le ticket ou le message.
Aujourd'hui : le vendredi 4 décembre 2026 (conftest.py)."""


def preter(client, cartes, lecteur, exemplaire):
    """Quand : le bibliothécaire enregistre le prêt de cet exemplaire à ce lecteur."""
    return client.post("/prets", json={"carte": cartes[lecteur], "exemplaire": exemplaire})


def test_critere_1_etudiant_14_jours(client, cartes):
    # Étant donné : Sara, étudiante, a 1 prêt en cours
    reponse = preter(client, cartes, "Sara", "L1-a")
    # Alors : le prêt est accepté et le ticket indique le vendredi 18 décembre
    assert reponse.status_code == 201
    assert reponse.json()["dateRetourPrevue"] == "2026-12-18"
    assert reponse.json()["statut"] == "en cours"


def test_critere_2_enseignant_30_jours_dimanche_passe_au_lundi(client, cartes):
    # Étant donné : Mme Trabelsi, enseignante, a 5 prêts en cours
    reponse = preter(client, cartes, "Mme Trabelsi", "L1-a")
    # Alors : le prêt est accepté, retour le lundi 4 janvier (le 3 janvier est un dimanche)
    assert reponse.status_code == 201
    assert reponse.json()["dateRetourPrevue"] == "2027-01-04"


def test_critere_3_courte_duree_7_jours_enseignant_compris(client, cartes):
    # Étant donné : M1-a est un manuel « courte durée »
    reponse = preter(client, cartes, "Mme Trabelsi", "M1-a")
    # Alors : le prêt est accepté, retour le vendredi 11 décembre
    assert reponse.status_code == 201
    assert reponse.json()["dateRetourPrevue"] == "2026-12-11"


def test_critere_4_limite_de_3_livres(client, cartes):
    # Étant donné : Youssef, étudiant, a déjà 3 prêts en cours
    reponse = preter(client, cartes, "Youssef", "L1-a")
    # Alors : le prêt est refusé, sa limite de 3 livres est atteinte
    assert reponse.status_code == 409
    assert "Limite atteinte" in reponse.json()["message"]
    assert "3 livres" in reponse.json()["message"]


def test_critere_5_derniere_annee_5_livres(client, cartes):
    # Étant donné : Ines, étudiante de dernière année, a 4 prêts en cours
    reponse = preter(client, cartes, "Ines", "L1-a")
    # Alors : le prêt est accepté
    assert reponse.status_code == 201


def test_critere_6_un_seul_courte_duree(client, cartes):
    # Étant donné : Sami a déjà le manuel « courte durée » M2-b
    reponse = preter(client, cartes, "Sami", "M1-a")
    # Alors : le prêt est refusé, il a déjà un ouvrage « courte durée »
    assert reponse.status_code == 409
    assert "déjà un ouvrage « courte durée »" in reponse.json()["message"]


def test_critere_7_livre_en_retard(client, cartes):
    # Étant donné : Amine devait rendre un livre le mardi 1er décembre et ne l'a pas rendu
    reponse = preter(client, cartes, "Amine", "L1-a")
    # Alors : le prêt est refusé, il a un livre en retard
    assert reponse.status_code == 409
    assert "livre en retard" in reponse.json()["message"]


def test_critere_8_suspension(client, cartes):
    # Étant donné : Lina peut emprunter de nouveau à partir du 6 décembre
    reponse = preter(client, cartes, "Lina", "L1-a")
    # Alors : le prêt est refusé, elle est suspendue jusqu'au 5 décembre inclus
    assert reponse.status_code == 409
    assert "suspendu jusqu'au 05/12/2026 inclus" in reponse.json()["message"]


def test_critere_9_exemplaire_retire(client, cartes):
    # Étant donné : L3-a est un exemplaire retiré
    reponse = preter(client, cartes, "Sara", "L3-a")
    # Alors : le prêt est refusé, cet exemplaire ne se prête plus
    assert reponse.status_code == 400
    assert "ne se prête plus" in reponse.json()["message"]
