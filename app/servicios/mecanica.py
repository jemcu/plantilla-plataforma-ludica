"""Regla de negocio de la mecánica Racha diaria."""

from datetime import date

from sqlmodel import Session, select

from app.modelos import Intento
from app.servicios.fechas import hoy_colombia

PUNTOS_BASE = 10
INCREMENTO_DIARIO = 5
PUNTOS_MAXIMOS_DIA = 35


def puntos_del_dia(dia_de_racha: int) -> int:
    """Calcula los puntos obtenidos según el día consecutivo de racha."""
    if dia_de_racha < 1:
        return 0
    return min(PUNTOS_BASE + INCREMENTO_DIARIO * (dia_de_racha - 1), PUNTOS_MAXIMOS_DIA)


def estado_racha(sesion: Session, nino_id: int, hoy: date) -> dict[str, int]:
    """Calcula la racha actual, la racha más larga y los puntos acumulados del niño."""
    fechas = sesion.exec(select(Intento.fecha).where(Intento.nino_id == nino_id)).all()
    dias_unicos = sorted({fecha.date() for fecha in fechas if fecha.date() <= hoy})
    if not dias_unicos:
        return {"racha_actual": 0, "racha_mas_larga": 0, "puntos": 0}

    racha_corrida = 0
    racha_mas_larga = 0
    puntos = 0
    dia_anterior: date | None = None

    for dia in dias_unicos:
        if dia_anterior is not None and (dia - dia_anterior).days == 1:
            racha_corrida += 1
        else:
            racha_corrida = 1
        puntos += puntos_del_dia(racha_corrida)
        racha_mas_larga = max(racha_mas_larga, racha_corrida)
        dia_anterior = dia

    ultimo_dia = dias_unicos[-1]
    racha_actual = racha_corrida if (hoy - ultimo_dia).days <= 1 else 0

    return {
        "racha_actual": racha_actual,
        "racha_mas_larga": racha_mas_larga,
        "puntos": puntos,
    }


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    """Gancho ejecutado después de registrar un intento; Racha diaria se calcula desde Intento."""
    return None


def progreso(sesion: Session, nino_id: int) -> dict[str, int]:
    """Devuelve el estado actual de la racha del niño usando la fecha de Colombia."""
    return estado_racha(sesion, nino_id, hoy_colombia())
