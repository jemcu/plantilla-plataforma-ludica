"""Rutas de la API para jugar actividades y registrar intentos."""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field, model_validator

from app.rutas.dependencias import NinoActualDep, SesionDep
from app.servicios import juego, mecanica

router = APIRouter(tags=["Juego"])


class PreguntaJuegoSalida(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]


class ActividadJuegoSalida(BaseModel):
    id: int
    titulo: str
    descripcion: str
    preguntas: list[PreguntaJuegoSalida]


class RespuestaEntrada(BaseModel):
    pregunta_id: int
    respuesta: str


class RespuestaSalida(BaseModel):
    correcta: bool
    respuesta_correcta: str


class IntentoEntrada(BaseModel):
    actividad_id: int
    aciertos: int = Field(ge=0)
    total: int = Field(ge=1)
    duracion_segundos: int = Field(ge=0)

    @model_validator(mode="after")
    def validar_aciertos(self):
        if self.aciertos > self.total:
            raise ValueError("Los aciertos no pueden superar el total de preguntas")
        return self


class IntentoSalida(BaseModel):
    id: int
    actividad_id: int
    aciertos: int
    total: int
    porcentaje: int
    fecha: str


@router.get("/api/actividades/{actividad_id}/jugar", response_model=ActividadJuegoSalida)
def jugar_actividad(actividad_id: int, nino: NinoActualDep, sesion: SesionDep):
    """Entrega la actividad y sus preguntas sin revelar la respuesta correcta."""
    datos = juego.obtener_actividad_para_jugar(sesion, actividad_id)
    if datos is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return datos


@router.post("/api/actividades/{actividad_id}/respuestas", response_model=RespuestaSalida)
def responder_pregunta(
    actividad_id: int,
    datos: RespuestaEntrada,
    nino: NinoActualDep,
    sesion: SesionDep,
):
    """Evalúa una respuesta enviada por el niño y devuelve retroalimentación inmediata."""
    resultado = juego.revisar_respuesta(sesion, actividad_id, datos.pregunta_id, datos.respuesta)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Pregunta no encontrada en esta actividad")
    return resultado


@router.post("/api/intentos", response_model=IntentoSalida, status_code=status.HTTP_201_CREATED)
def crear_intento(datos: IntentoEntrada, nino: NinoActualDep, sesion: SesionDep):
    """Registra el intento terminado por el niño de la sesión."""
    resultado = juego.registrar_intento(
        sesion,
        nino_id=nino.id,
        actividad_id=datos.actividad_id,
        aciertos=datos.aciertos,
        total=datos.total,
        duracion_segundos=datos.duracion_segundos,
    )
    if resultado is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    mecanica.al_registrar_intento(sesion, nino.id)
    return resultado


@router.get("/api/progreso")
def obtener_progreso(nino: NinoActualDep, sesion: SesionDep):
    """Devuelve el progreso de la mecánica Racha diaria para el niño en sesión."""
    return mecanica.progreso(sesion, nino.id)
