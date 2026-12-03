"""Pruebas de aceptación del reporte de progreso del docente."""

from sqlmodel import select

from app.modelos import Actividad, Intento, Nino


def registrar_intento(sesion, nino, actividad, duracion):
    sesion.add(
        Intento(
            nino_id=nino.id,
            actividad_id=actividad.id,
            aciertos=3,
            total=5,
            duracion_segundos=duracion,
        )
    )
    sesion.commit()


def test_reporte_requiere_sesion_de_docente(cliente):
    respuesta = cliente.get("/api/reporte")

    assert respuesta.status_code == 401


def test_reporte_resume_intentos_actividades_y_duracion(cliente_docente, sesion, clase):
    actividad_unica = sesion.exec(select(Actividad)).one()
    actividad_dos = Actividad(titulo="Otra actividad", orden=2)
    sesion.add(actividad_dos)
    sesion.flush()
    colibri = sesion.exec(select(Nino).where(Nino.alias == "Colibrí")).one()
    tortuga = sesion.exec(select(Nino).where(Nino.alias == "Tortuga")).one()
    registrar_intento(sesion, colibri, actividad_unica, 60)
    registrar_intento(sesion, colibri, actividad_unica, 40)
    registrar_intento(sesion, colibri, actividad_dos, 50)
    registrar_intento(sesion, tortuga, actividad_unica, 30)

    respuesta = cliente_docente.get("/api/reporte")

    assert respuesta.status_code == 200
    assert respuesta.json() == [
        {
            "nino_id": colibri.id,
            "alias": "Colibrí",
            "avatar": "colibri",
            "intentos": 3,
            "actividades_completadas": 2,
            "tiempo_juego_segundos": 150,
        },
        {
            "nino_id": tortuga.id,
            "alias": "Tortuga",
            "avatar": "tortuga",
            "intentos": 1,
            "actividades_completadas": 1,
            "tiempo_juego_segundos": 30,
        },
    ]


def test_reporte_incluye_ninos_sin_intentos(cliente_docente, clase):
    respuesta = cliente_docente.get("/api/reporte")

    assert respuesta.status_code == 200
    assert [fila["intentos"] for fila in respuesta.json()] == [0, 0]
    assert [fila["actividades_completadas"] for fila in respuesta.json()] == [0, 0]


def test_reporte_filtra_alias_sin_distinguir_mayusculas(
    cliente_docente, sesion, clase
):
    respuesta = cliente_docente.get("/api/reporte?alias=tOrT")

    assert respuesta.status_code == 200
    assert [fila["alias"] for fila in respuesta.json()] == ["Tortuga"]


def test_pagina_reporte_redirige_si_no_hay_docente(cliente, clase):
    respuesta = cliente.get("/docente/reporte", follow_redirects=False)

    assert respuesta.status_code == 303
    assert respuesta.headers["location"] == "/docente/ingreso"


def test_pagina_reporte_muestra_filtro_y_duracion_en_minutos(
    cliente_docente, sesion, clase
):
    actividad = sesion.exec(select(Actividad)).one()
    colibri = sesion.exec(select(Nino).where(Nino.alias == "Colibrí")).one()
    registrar_intento(sesion, colibri, actividad, 150)

    respuesta = cliente_docente.get("/docente/reporte?alias=col")

    assert respuesta.status_code == 200
    assert "Colibrí" in respuesta.text
    assert "2.5" in respuesta.text
    assert 'name="alias"' in respuesta.text
    assert 'action="/docente/salir"' in respuesta.text


def test_salir_del_reporte_cierra_sesion_y_redirige(cliente_docente):
    respuesta = cliente_docente.post("/docente/salir", follow_redirects=False)

    assert respuesta.status_code == 303
    assert respuesta.headers["location"] == "/docente/ingreso"
    assert cliente_docente.get("/api/reporte").status_code == 401
