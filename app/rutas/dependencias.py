"""Dependencias compartidas de las rutas FastAPI."""

from typing import Annotated

from fastapi import Depends, HTTPException, Request, status
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Docente, Nino

SesionDep = Annotated[Session, Depends(obtener_sesion)]


def nino_actual(request: Request, sesion: SesionDep) -> Nino:
    """Devuelve el niño autenticado en la sesión o responde 401."""
    nino_id = request.session.get("nino_id")
    if nino_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Debes ingresar con tu clase y alias",
        )
    nino = sesion.get(Nino, nino_id)
    if nino is None:
        request.session.pop("nino_id", None)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Sesión de niño no válida",
        )
    return nino


def docente_actual(request: Request, sesion: SesionDep) -> Docente:
    """Devuelve el docente autenticado en la sesión o responde 401."""
    docente_id = request.session.get("docente_id")
    if docente_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Se requiere iniciar sesión como docente",
        )
    docente = sesion.get(Docente, docente_id)
    if docente is None:
        request.session.pop("docente_id", None)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Sesión de docente no válida",
        )
    return docente


NinoActualDep = Annotated[Nino, Depends(nino_actual)]
DocenteActualDep = Annotated[Docente, Depends(docente_actual)]
