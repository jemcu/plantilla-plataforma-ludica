"""Rutas de la API para el acceso y funciones del docente."""

from fastapi import APIRouter, HTTPException, Request, status
from pydantic import BaseModel

from app.rutas.dependencias import DocenteActualDep, SesionDep
from app.servicios import docentes, reporte

router = APIRouter(tags=["Docente"])


class DocenteIngresoEntrada(BaseModel):
    usuario: str
    contrasena: str


class DocenteSalida(BaseModel):
    usuario: str


class FilaReporteSalida(BaseModel):
    nino_id: int
    alias: str
    avatar: str
    intentos: int
    actividades_completadas: int
    tiempo_juego_segundos: int


@router.post("/api/docente/ingreso", response_model=DocenteSalida)
def ingresar_docente(datos: DocenteIngresoEntrada, request: Request, sesion: SesionDep):
    """Autentica al docente y abre su sesión."""
    docente = docentes.autenticar(sesion, datos.usuario, datos.contrasena)
    if docente is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas",
        )
    request.session["docente_id"] = docente.id
    return {"usuario": docente.usuario}


@router.get("/api/reporte", response_model=list[FilaReporteSalida])
def consultar_reporte(
    sesion: SesionDep,
    docente: DocenteActualDep,
    alias: str | None = None,
):
    """Devuelve el progreso resumido por niño para el docente autenticado."""
    return reporte.generar_reporte(sesion, alias)


@router.post("/api/docente/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir_docente(request: Request):
    """Cierra la sesión del docente."""
    request.session.pop("docente_id", None)
