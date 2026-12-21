"""Les classes du modèle du domaine (docs/modeles/domaine.drawio.png).
Elles servent aussi de schémas au contrat d'API (docs/api/openapi.yaml).
Les noms des attributs sont ceux du modèle du domaine et du contrat."""
import datetime
from typing import Literal, Optional

from pydantic import BaseModel, Field


class Lecteur(BaseModel):
    numeroCarte: str
    nom: str
    type: Literal["étudiant", "enseignant"]
    anneeEtudes: Optional[int] = None
    # Hypothèse de la question ouverte sur R10 : l'import de la scolarité (R9)
    # indique si l'étudiant est en dernière année.
    derniereAnnee: bool = False
    # Date à partir de laquelle le lecteur peut emprunter de nouveau (RM-06).
    dateReprise: Optional[datetime.date] = None


class Ouvrage(BaseModel):
    code: str  # identifiant de l'ouvrage, par exemple « L1 »
    titre: str
    courteDuree: bool = False


class Exemplaire(BaseModel):
    code: str  # par exemple « L1-a »
    ouvrage: str  # le code de l'ouvrage auquel il appartient
    retire: bool = False


class Pret(BaseModel):
    lecteur: str  # le numéro de carte du lecteur
    exemplaire: str
    datePret: datetime.date
    dateRetourPrevue: datetime.date
    dateRetour: Optional[datetime.date] = None  # vide tant que l'exemplaire n'est pas rendu
    prolonge: bool = False
    statut: Literal["en cours", "rendu", "annulé"] = "en cours"
    # L'ouvrage prêté est-il « courte durée » ? Utile au Service (RM-10),
    # absent des réponses, comme dans le contrat.
    courteDuree: bool = Field(default=False, exclude=True)


class DemandePret(BaseModel):
    """Ce que le bibliothécaire envoie avec POST /prets."""
    carte: str = Field(min_length=1)
    exemplaire: str = Field(min_length=1)

    model_config = {"json_schema_extra": {"examples": [
        {"carte": "E-1042", "exemplaire": "L1-a"}]}}


class Erreur(BaseModel):
    message: str
