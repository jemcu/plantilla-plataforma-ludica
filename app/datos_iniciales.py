"""Carga de datos iniciales para el curso Lógica y Programación."""

import os

from sqlmodel import Session, select

from app.modelos import Actividad, Clase, Docente, Nino, Pregunta
from app.servicios.docentes import crear_docente

ACTIVIDADES_INICIALES = [
    {
        "titulo": "Secuencias y pasos",
        "descripcion": "Ordena acciones paso a paso como en un algoritmo.",
        "orden": 1,
        "preguntas": [
            {
                "enunciado": "¿Qué es un algoritmo?",
                "opciones": [
                    "Una lista ordenada de pasos para resolver un problema",
                    "Un dibujo sin orden",
                    "Un tipo de teclado",
                ],
                "respuesta_correcta": "Una lista ordenada de pasos para resolver un problema",
            },
            {
                "enunciado": "Para cepillarte los dientes, ¿qué paso va primero?",
                "opciones": [
                    "Poner crema en el cepillo",
                    "Guardar el cepillo seco",
                    "Enjuagar la taza vacía",
                ],
                "respuesta_correcta": "Poner crema en el cepillo",
            },
            {
                "enunciado": (
                    "Si un robot está mirando al norte y gira una vez a la derecha, "
                    "¿hacia dónde mira?"
                ),
                "opciones": ["Este", "Oeste", "Sur"],
                "respuesta_correcta": "Este",
            },
            {
                "enunciado": "En la secuencia 2, 4, 6, 8, ¿qué número sigue?",
                "opciones": ["10", "9", "12"],
                "respuesta_correcta": "10",
            },
            {
                "enunciado": "¿Por qué importa el orden en una secuencia de instrucciones?",
                "opciones": [
                    "Porque cambiar el orden puede cambiar el resultado",
                    "Porque las computadoras solo leen números rojos",
                    "No importa, siempre da lo mismo",
                ],
                "respuesta_correcta": "Porque cambiar el orden puede cambiar el resultado",
            },
        ],
    },
    {
        "titulo": "Condiciones y decisiones",
        "descripcion": "Elige qué camino seguir según la condición.",
        "orden": 2,
        "preguntas": [
            {
                "enunciado": (
                    "SI está lloviendo ENTONCES llevo paraguas. Hoy está lloviendo, ¿qué hago?"
                ),
                "opciones": [
                    "Llevo paraguas",
                    "Salgo en patineta sin abrigo",
                    "Duermo todo el día",
                ],
                "respuesta_correcta": "Llevo paraguas",
            },
            {
                "enunciado": (
                    "SI tienes más de 5 puntos ganas estrella. Si tienes 3 puntos, "
                    "¿ganas estrella?"
                ),
                "opciones": ["No", "Sí", "Solo los martes"],
                "respuesta_correcta": "No",
            },
            {
                "enunciado": "En un semáforo, SI la luz está en verde ENTONCES...",
                "opciones": ["Puedes avanzar", "Debes frenar", "Apagas el motor"],
                "respuesta_correcta": "Puedes avanzar",
            },
            {
                "enunciado": (
                    "SI el cofre está cerrado Y tengo la llave ENTONCES lo abro. "
                    "No tengo la llave, ¿qué pasa?"
                ),
                "opciones": [
                    "El cofre sigue cerrado",
                    "El cofre se abre solo",
                    "La llave aparece",
                ],
                "respuesta_correcta": "El cofre sigue cerrado",
            },
            {
                "enunciado": (
                    "¿Qué palabra usamos en programación para tomar una decisión "
                    "según una condición?"
                ),
                "opciones": ["SI (if)", "FIN", "BORRAR"],
                "respuesta_correcta": "SI (if)",
            },
        ],
    },
    {
        "titulo": "Ciclos y patrones",
        "descripcion": "Descubre qué se repite y completa el patrón.",
        "orden": 3,
        "preguntas": [
            {
                "enunciado": (
                    "Si repites 'dar 1 paso' 4 veces seguidas, "
                    "¿cuántos pasos diste en total?"
                ),
                "opciones": ["4 pasos", "1 paso", "8 pasos"],
                "respuesta_correcta": "4 pasos",
            },
            {
                "enunciado": "En el patrón estrella, luna, estrella, luna, ¿qué figura sigue?",
                "opciones": ["Estrella", "Sol", "Nube"],
                "respuesta_correcta": "Estrella",
            },
            {
                "enunciado": "¿Para qué sirve un ciclo (repetición) en un programa?",
                "opciones": [
                    "Para repetir instrucciones sin escribirlas muchas veces",
                    "Para apagar la pantalla",
                    "Para borrar todas las variables",
                ],
                "respuesta_correcta": "Para repetir instrucciones sin escribirlas muchas veces",
            },
            {
                "enunciado": "Un robot repite 3 veces: avanzar 2 cuadros. ¿Cuántos cuadros avanza?",
                "opciones": ["6 cuadros", "5 cuadros", "2 cuadros"],
                "respuesta_correcta": "6 cuadros",
            },
            {
                "enunciado": "En la serie A, B, C, A, B, C, A, B, ¿qué letra falta para completar?",
                "opciones": ["C", "A", "B"],
                "respuesta_correcta": "C",
            },
        ],
    },
]


def cargar_datos_iniciales(sesion: Session) -> None:
    """Carga la clase, niños y actividades iniciales si la base está vacía."""
    if sesion.exec(select(Clase)).first() is not None:
        return

    clase = Clase(nombre="Lógica y Programación", codigo="LOG123")
    sesion.add(clase)
    sesion.flush()

    for alias, avatar in [
        ("Colibrí", "colibri"),
        ("Tortuga", "tortuga"),
        ("Jaguar", "jaguar"),
    ]:
        sesion.add(Nino(alias=alias, avatar=avatar, clase_id=clase.id))

    for datos_act in ACTIVIDADES_INICIALES:
        actividad = Actividad(
            titulo=datos_act["titulo"],
            descripcion=datos_act["descripcion"],
            orden=datos_act["orden"],
        )
        sesion.add(actividad)
        sesion.flush()
        for datos_preg in datos_act["preguntas"]:
            sesion.add(
                Pregunta(
                    enunciado=datos_preg["enunciado"],
                    opciones=datos_preg["opciones"],
                    respuesta_correcta=datos_preg["respuesta_correcta"],
                    actividad_id=actividad.id,
                )
            )

    sesion.commit()


def crear_docente_inicial(sesion: Session) -> None:
    """Crea el docente inicial desde DOCENTE_CONTRASENA si no existe ninguno."""
    contrasena = os.getenv("DOCENTE_CONTRASENA")
    if not contrasena:
        return
    if sesion.exec(select(Docente)).first() is not None:
        return
    crear_docente(sesion, "docente", contrasena)
