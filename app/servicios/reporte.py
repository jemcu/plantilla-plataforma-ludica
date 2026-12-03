"""Consultas del reporte de progreso para el docente."""

from typing import TypedDict

from sqlmodel import Session, select

from app.modelos import Intento, Nino


class FilaReporte(TypedDict):
    nino_id: int
    alias: str
    avatar: str
    intentos: int
    actividades_completadas: int
    tiempo_juego_segundos: int


def generar_reporte(sesion: Session, alias: str | None = None) -> list[FilaReporte]:
    """Resume intentos por niño, incluyendo a quienes aún no han jugado."""
    ninos = list(sesion.exec(select(Nino).order_by(Nino.alias)).all())
    filtro = alias.strip().casefold() if alias and alias.strip() else ""
    if filtro:
        ninos = [nino for nino in ninos if filtro in nino.alias.casefold()]

    ids_ninos = [nino.id for nino in ninos]
    intentos = (
        sesion.exec(select(Intento).where(Intento.nino_id.in_(ids_ninos))).all()
        if ids_ninos
        else []
    )

    cantidad_intentos = {nino.id: 0 for nino in ninos}
    actividades = {nino.id: set() for nino in ninos}
    tiempo_total = {nino.id: 0 for nino in ninos}
    for intento in intentos:
        cantidad_intentos[intento.nino_id] += 1
        actividades[intento.nino_id].add(intento.actividad_id)
        tiempo_total[intento.nino_id] += intento.duracion_segundos

    return [
        {
            "nino_id": nino.id,
            "alias": nino.alias,
            "avatar": nino.avatar,
            "intentos": cantidad_intentos[nino.id],
            "actividades_completadas": len(actividades[nino.id]),
            "tiempo_juego_segundos": tiempo_total[nino.id],
        }
        for nino in ninos
    ]
