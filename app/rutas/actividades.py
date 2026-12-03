"""Rutas HTTP del CRUD de actividades."""

from fastapi import APIRouter, HTTPException, status

from app.esquemas import ActividadEntrada, ActividadSalida
from app.rutas.dependencias import DocenteActualDep, SesionDep
from app.servicios import actividades

router = APIRouter(prefix="/api/actividades", tags=["Actividades"])


@router.get("", response_model=list[ActividadSalida])
def listar(sesion: SesionDep):
    return actividades.listar(sesion)


@router.post("", response_model=ActividadSalida, status_code=status.HTTP_201_CREATED)
def crear(datos: ActividadEntrada, docente: DocenteActualDep, sesion: SesionDep):
    return actividades.crear(sesion, datos)


@router.get("/{actividad_id}", response_model=ActividadSalida)
def obtener(actividad_id: int, sesion: SesionDep):
    resultado = actividades.obtener(sesion, actividad_id)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return resultado


@router.put("/{actividad_id}", response_model=ActividadSalida)
def actualizar(
    actividad_id: int,
    datos: ActividadEntrada,
    docente: DocenteActualDep,
    sesion: SesionDep,
):
    resultado = actividades.actualizar(sesion, actividad_id, datos)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return resultado


@router.delete("/{actividad_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(actividad_id: int, docente: DocenteActualDep, sesion: SesionDep):
    if not actividades.eliminar(sesion, actividad_id):
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
