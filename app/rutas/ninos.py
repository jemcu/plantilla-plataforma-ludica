"""Rutas de la API para la entrada y sesión de niños."""

from typing import Literal

from fastapi import APIRouter, HTTPException, Request, status
from pydantic import BaseModel

from app.rutas.dependencias import NinoActualDep, SesionDep
from app.servicios import ninos

router = APIRouter(tags=["Niños"])

AvatarValido = Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]


class NinoSalida(BaseModel):
    id: int
    alias: str
    avatar: str


class IngresoEntrada(BaseModel):
    codigo: str
    nino_id: int
    avatar: AvatarValido


@router.get("/api/clases/{codigo}/ninos", response_model=list[NinoSalida])
def listar_ninos(codigo: str, sesion: SesionDep):
    """Lista los niños de una clase por su código."""
    resultado = ninos.listar_ninos_de_clase(sesion, codigo)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Clase no encontrada")
    return resultado


@router.post("/api/ingreso", response_model=NinoSalida)
def ingresar(datos: IngresoEntrada, request: Request, sesion: SesionDep):
    """Guarda el avatar elegido y abre la sesión del niño."""
    nino = ninos.ingresar_nino(sesion, datos.codigo, datos.nino_id, datos.avatar)
    if nino is None:
        raise HTTPException(status_code=404, detail="Clase o niño no encontrado")
    request.session["nino_id"] = nino.id
    return nino


@router.get("/api/yo", response_model=NinoSalida)
def yo(nino: NinoActualDep):
    """Devuelve el niño autenticado en la sesión."""
    return nino


@router.post("/api/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir(request: Request):
    """Cierra la sesión del niño."""
    request.session.pop("nino_id", None)
