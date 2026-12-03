"""Lógica de negocio para la pantalla de juego y registro de intentos."""

from sqlmodel import Session, select

from app.modelos import Actividad, Intento, Pregunta
from app.servicios.fechas import ahora_colombia


def listar_actividades_para_nino(sesion: Session) -> list[Actividad]:
    """Devuelve las actividades ordenadas por el campo orden."""
    return list(sesion.exec(select(Actividad).order_by(Actividad.orden)).all())


def obtener_actividad_para_jugar(sesion: Session, actividad_id: int) -> dict | None:
    """Devuelve la actividad con sus preguntas sin incluir la respuesta correcta."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    preguntas = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad_id).order_by(Pregunta.id)
    ).all()
    return {
        "id": actividad.id,
        "titulo": actividad.titulo,
        "descripcion": actividad.descripcion,
        "preguntas": [
            {
                "id": pregunta.id,
                "enunciado": pregunta.enunciado,
                "opciones": pregunta.opciones,
            }
            for pregunta in preguntas
        ],
    }


def revisar_respuesta(
    sesion: Session,
    actividad_id: int,
    pregunta_id: int,
    respuesta: str,
) -> dict | None:
    """Comprueba si la respuesta dada coincide con la respuesta correcta de la pregunta."""
    pregunta = sesion.get(Pregunta, pregunta_id)
    if pregunta is None or pregunta.actividad_id != actividad_id:
        return None
    return {
        "correcta": respuesta == pregunta.respuesta_correcta,
        "respuesta_correcta": pregunta.respuesta_correcta,
    }


def registrar_intento(
    sesion: Session,
    nino_id: int,
    actividad_id: int,
    aciertos: int,
    total: int,
    duracion_segundos: int,
) -> dict | None:
    """Guarda un intento del niño en hora de Colombia y devuelve su resumen."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    intento = Intento(
        nino_id=nino_id,
        actividad_id=actividad_id,
        aciertos=aciertos,
        total=total,
        duracion_segundos=duracion_segundos,
        fecha=ahora_colombia(),
    )
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    porcentaje = round(intento.aciertos * 100 / intento.total)
    return {
        "id": intento.id,
        "actividad_id": intento.actividad_id,
        "aciertos": intento.aciertos,
        "total": intento.total,
        "porcentaje": porcentaje,
        "fecha": intento.fecha.isoformat(),
    }
