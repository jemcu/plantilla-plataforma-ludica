"""Esquemas de entrada y salida de la API."""

from pydantic import BaseModel, Field, model_validator


class PreguntaEntrada(BaseModel):
    enunciado: str = Field(min_length=1)
    opciones: list[str]
    respuesta_correcta: str

    @model_validator(mode="after")
    def validar_opciones(self):
        if not 3 <= len(self.opciones) <= 4:
            raise ValueError("Cada pregunta debe tener de 3 a 4 opciones")
        if self.respuesta_correcta not in self.opciones:
            raise ValueError("La respuesta correcta debe estar entre las opciones")
        return self


class ActividadEntrada(BaseModel):
    titulo: str = Field(min_length=1)
    descripcion: str = ""
    orden: int = Field(default=1, ge=1)
    preguntas: list[PreguntaEntrada] = Field(min_length=5)


class PreguntaSalida(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]
    respuesta_correcta: str


class ActividadSalida(BaseModel):
    id: int
    titulo: str
    descripcion: str
    orden: int
    preguntas: list[PreguntaSalida]
