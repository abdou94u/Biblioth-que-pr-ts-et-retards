"""Couche Dépôt : lit et enregistre les données dans la base (ADR-001).
Chaque flèche vers le Dépôt du diagramme de séquence
(docs/modeles/sequence-enregistrer-pret.drawio.png) est une méthode de cette classe."""
import sqlite3

from app.modeles import Exemplaire, Lecteur, Ouvrage, Pret


class Depot:
    def __init__(self, fichier=":memory:"):
        self.base = sqlite3.connect(fichier, check_same_thread=False)
        self.base.row_factory = sqlite3.Row
        self.base.executescript("""
            CREATE TABLE IF NOT EXISTS lecteur (
                numeroCarte TEXT PRIMARY KEY, nom TEXT, type TEXT, anneeEtudes INTEGER,
                derniereAnnee INTEGER, dateReprise TEXT);
            CREATE TABLE IF NOT EXISTS ouvrage (
                code TEXT PRIMARY KEY, titre TEXT, courteDuree INTEGER);
            CREATE TABLE IF NOT EXISTS exemplaire (
                code TEXT PRIMARY KEY, ouvrage TEXT REFERENCES ouvrage(code), retire INTEGER);
            CREATE TABLE IF NOT EXISTS pret (
                id INTEGER PRIMARY KEY, lecteur TEXT REFERENCES lecteur(numeroCarte),
                exemplaire TEXT REFERENCES exemplaire(code), datePret TEXT,
                dateRetourPrevue TEXT, dateRetour TEXT, prolonge INTEGER, statut TEXT);
        """)

    # --- Ajouts : utilisés pour préparer les données (import, tests, démonstration) ---

    def ajouter_lecteur(self, lecteur):
        self.base.execute("INSERT INTO lecteur VALUES (?, ?, ?, ?, ?, ?)", (
            lecteur.numeroCarte, lecteur.nom, lecteur.type, lecteur.anneeEtudes,
            lecteur.derniereAnnee, _texte(lecteur.dateReprise)))
        self.base.commit()

    def ajouter_ouvrage(self, ouvrage):
        self.base.execute("INSERT INTO ouvrage VALUES (?, ?, ?)",
                          (ouvrage.code, ouvrage.titre, ouvrage.courteDuree))
        self.base.commit()

    def ajouter_exemplaire(self, exemplaire):
        self.base.execute("INSERT INTO exemplaire VALUES (?, ?, ?)",
                          (exemplaire.code, exemplaire.ouvrage, exemplaire.retire))
        self.base.commit()

    # --- Les messages du diagramme de séquence de US-02 ---

    def lire_exemplaire_et_ouvrage(self, code):
        """« lire l'exemplaire et son ouvrage » : (exemplaire, ouvrage), ou (None, None)."""
        ligne = self.base.execute("""
            SELECT e.code, e.ouvrage, e.retire, o.titre, o.courteDuree
            FROM exemplaire e JOIN ouvrage o ON o.code = e.ouvrage
            WHERE e.code = ?""", (code,)).fetchone()
        if ligne is None:
            return None, None
        exemplaire = Exemplaire(code=ligne["code"], ouvrage=ligne["ouvrage"], retire=bool(ligne["retire"]))
        ouvrage = Ouvrage(code=ligne["ouvrage"], titre=ligne["titre"], courteDuree=bool(ligne["courteDuree"]))
        return exemplaire, ouvrage

    def lire_lecteur_et_prets(self, carte):
        """« lire le lecteur et ses prêts » : (lecteur, prêts en cours), ou (None, [])."""
        ligne = self.base.execute("SELECT * FROM lecteur WHERE numeroCarte = ?", (carte,)).fetchone()
        if ligne is None:
            return None, []
        lecteur = Lecteur(numeroCarte=ligne["numeroCarte"], nom=ligne["nom"], type=ligne["type"],
                          anneeEtudes=ligne["anneeEtudes"], derniereAnnee=bool(ligne["derniereAnnee"]),
                          dateReprise=ligne["dateReprise"])
        lignes = self.base.execute("""
            SELECT p.*, o.courteDuree
            FROM pret p JOIN exemplaire e ON e.code = p.exemplaire JOIN ouvrage o ON o.code = e.ouvrage
            WHERE p.lecteur = ? AND p.statut = 'en cours'""", (carte,)).fetchall()
        return lecteur, [self._pret(l) for l in lignes]

    def enregistrer(self, pret):
        """« enregistrer le prêt »."""
        self.base.execute("""
            INSERT INTO pret (lecteur, exemplaire, datePret, dateRetourPrevue, dateRetour, prolonge, statut)
            VALUES (?, ?, ?, ?, ?, ?, ?)""", (
            pret.lecteur, pret.exemplaire, _texte(pret.datePret), _texte(pret.dateRetourPrevue),
            _texte(pret.dateRetour), pret.prolonge, pret.statut))
        self.base.commit()
        return pret

    def _pret(self, ligne):
        return Pret(lecteur=ligne["lecteur"], exemplaire=ligne["exemplaire"], datePret=ligne["datePret"],
                    dateRetourPrevue=ligne["dateRetourPrevue"], dateRetour=ligne["dateRetour"],
                    prolonge=bool(ligne["prolonge"]), statut=ligne["statut"],
                    courteDuree=bool(ligne["courteDuree"]))


def _texte(date):
    """Une date en texte « AAAA-MM-JJ » pour la base, ou None."""
    return date.isoformat() if date else None
