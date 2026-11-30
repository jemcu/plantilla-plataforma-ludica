"""Lógica de negocio para actividades."""

from sqlmodel import Session, select

from app.esquemas import ActividadEntrada, ActividadSalida
from app.modelos import Actividad, Pregunta


def actividad_a_salida(sesion: Session, actividad: Actividad) -> ActividadSalida:
    preguntas = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad.id)
    ).all()
    return ActividadSalida(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        orden=actividad.orden,
        preguntas=[
            {
                "id": pregunta.id,
                "enunciado": pregunta.enunciado,
                "opciones": pregunta.opciones,
                "respuesta_correcta": pregunta.respuesta_correcta,
            }
            for pregunta in preguntas
        ],
    )


def listar(sesion: Session) -> list[ActividadSalida]:
    actividades = sesion.exec(select(Actividad).order_by(Actividad.orden)).all()
    return [actividad_a_salida(sesion, actividad) for actividad in actividades]


def crear(sesion: Session, datos: ActividadEntrada) -> ActividadSalida:
    actividad = Actividad(
        titulo=datos.titulo,
        descripcion=datos.descripcion,
        orden=datos.orden,
    )
    sesion.add(actividad)
    sesion.commit()
    sesion.refresh(actividad)

    for datos_pregunta in datos.preguntas:
        pregunta = Pregunta(
            enunciado=datos_pregunta.enunciado,
            opciones=datos_pregunta.opciones,
            respuesta_correcta=datos_pregunta.respuesta_correcta,
            actividad_id=actividad.id,
        )
        sesion.add(pregunta)
    sesion.commit()
    sesion.refresh(actividad)
    return actividad_a_salida(sesion, actividad)


def obtener(sesion: Session, actividad_id: int) -> ActividadSalida | None:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    return actividad_a_salida(sesion, actividad)


def actualizar(
    sesion: Session,
    actividad_id: int,
    datos: ActividadEntrada,
) -> ActividadSalida | None:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None

    actividad.titulo = datos.titulo
    actividad.descripcion = datos.descripcion
    actividad.orden = datos.orden

    anteriores = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad_id)
    ).all()
    for pregunta in anteriores:
        sesion.delete(pregunta)

    sesion.commit()
    for datos_pregunta in datos.preguntas:
        sesion.add(
            Pregunta(
                enunciado=datos_pregunta.enunciado,
                opciones=datos_pregunta.opciones,
                respuesta_correcta=datos_pregunta.respuesta_correcta,
                actividad_id=actividad_id,
            )
        )

    sesion.commit()
    sesion.refresh(actividad)
    return actividad_a_salida(sesion, actividad)


def eliminar(sesion: Session, actividad_id: int) -> bool:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return False

    preguntas = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad_id)
    ).all()
    for pregunta in preguntas:
        sesion.delete(pregunta)
    sesion.delete(actividad)
    sesion.commit()
    return True
