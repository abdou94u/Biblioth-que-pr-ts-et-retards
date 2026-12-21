"""Couche API : reçoit les requêtes HTTP et renvoie les réponses (ADR-001).
Aucune règle métier ici : elles sont toutes dans le Service."""
import datetime

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.openapi.utils import get_openapi
from fastapi.responses import JSONResponse

from app.depot import Depot
from app.modeles import DemandePret, Erreur, Exemplaire, Lecteur, Ouvrage, Pret
from app.service import Conflit, RegleNonRespectee, ServicePret


def reponse_refus(description):
    """Une réponse d'erreur du contrat : un objet Erreur, avec sa description."""
    return {"model": Erreur, "description": description}


def creer_app(depot, aujourd_hui=datetime.date.today):
    service = ServicePret(depot, aujourd_hui)
    app = FastAPI(title="Bibliothèque - prêts et retards", version="1.0.0")

    @app.exception_handler(RequestValidationError)
    def demande_mal_ecrite(requete, erreur):
        return JSONResponse(status_code=400, content={
            "message": "Demande mal écrite : la carte du lecteur et le code de l'exemplaire sont obligatoires."})

    @app.post("/prets", summary="Enregistrer un prêt (US-02)", status_code=201,
              response_model=Pret,
              response_description="Prêt enregistré. La date de retour est calculée et imprimée "
                                   "sur le ticket (REQ-F-03, RM-02, RM-04, RM-08).",
              responses={400: reponse_refus("La demande est fausse et sera toujours refusée "
                                            "(exemplaire retiré RM-11, données mal écrites)."),
                         409: reponse_refus("La demande est correcte, mais la situation du lecteur "
                                            "l'empêche (limite RM-01 et RM-10, livre en retard RM-05, "
                                            "suspension RM-06).")})
    def enregistrer_pret(demande: DemandePret):
        try:
            return service.enregistrer_pret(demande.carte, demande.exemplaire)
        except RegleNonRespectee as refus:
            return JSONResponse(status_code=400, content={"message": str(refus)})
        except Conflit as refus:
            return JSONResponse(status_code=409, content={"message": str(refus)})

    app.openapi = lambda: contrat(app)
    return app


def contrat(app):
    """Le contrat affiché sur /docs. FastAPI y ajoute une réponse 422 que notre
    contrat n'a pas (une demande mal écrite reçoit 400) : on la retire."""
    if app.openapi_schema is None:
        schema = get_openapi(title=app.title, version=app.version, routes=app.routes)
        for operations in schema["paths"].values():
            for operation in operations.values():
                operation["responses"].pop("422", None)
        for nom in ("HTTPValidationError", "ValidationError"):
            schema["components"]["schemas"].pop(nom, None)
        app.openapi_schema = schema
    return app.openapi_schema


def depot_de_demonstration():
    """Une petite partie de la situation des exemples de US-02, pour essayer l'API
    sur /docs. Elle revient à chaque redémarrage."""
    depot = Depot()
    depot.ajouter_ouvrage(Ouvrage(code="L1", titre="Algorithmique"))
    depot.ajouter_ouvrage(Ouvrage(code="L3", titre="Bases de données"))
    depot.ajouter_ouvrage(Ouvrage(code="M1", titre="Manuel d'analyse", courteDuree=True))
    depot.ajouter_exemplaire(Exemplaire(code="L1-a", ouvrage="L1"))
    depot.ajouter_exemplaire(Exemplaire(code="L1-b", ouvrage="L1"))
    depot.ajouter_exemplaire(Exemplaire(code="L3-a", ouvrage="L3", retire=True))
    depot.ajouter_exemplaire(Exemplaire(code="M1-a", ouvrage="M1"))
    depot.ajouter_lecteur(Lecteur(numeroCarte="E-1001", nom="Sara", type="étudiant", anneeEtudes=2))
    depot.ajouter_lecteur(Lecteur(numeroCarte="E-1008", nom="Amine", type="étudiant", anneeEtudes=1))
    depot.ajouter_lecteur(Lecteur(numeroCarte="P-2001", nom="Mme Trabelsi", type="enseignant"))
    depot.enregistrer(Pret(lecteur="E-1008", exemplaire="L1-b", datePret=datetime.date(2026, 11, 17),
                           dateRetourPrevue=datetime.date(2026, 12, 1)))  # Amine est en retard
    return depot


# L'application lancée par : uvicorn app.main:app --reload
# Pour la démonstration, « aujourd'hui » est le vendredi 4 décembre 2026, comme dans les exemples.
app = creer_app(depot_de_demonstration(), aujourd_hui=lambda: datetime.date(2026, 12, 4))
