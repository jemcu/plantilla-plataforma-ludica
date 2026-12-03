"""Pruebas de ejemplo de la plantilla."""

from html.parser import HTMLParser

from fastapi.testclient import TestClient

from app import proyecto
from app.main import app

cliente = TestClient(app)


class _BotonInstalarParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.visible = False

    def handle_starttag(self, tag, attrs):
        atributos = dict(attrs)
        if tag == "button" and atributos.get("id") == "boton-instalar":
            self.visible = "hidden" not in atributos


def test_inicio_muestra_los_datos_del_proyecto():
    respuesta = cliente.get("/")
    assert respuesta.status_code == 200
    assert proyecto.APRENDIZ in respuesta.text
    assert proyecto.CURSO in respuesta.text
    assert proyecto.MECANICA in respuesta.text


def test_boton_instalar_esta_disponible_desde_el_inicio():
    respuesta = cliente.get("/")
    parser = _BotonInstalarParser()
    parser.feed(respuesta.text)

    assert parser.visible
    assert 'id="ayuda-instalacion"' in respuesta.text


def test_inicio_tiene_un_enlace_directo_para_jugar():
    respuesta = cliente.get("/")

    assert 'id="enlace-jugar"' in respuesta.text
    assert 'href="/entrar/LOG123"' in respuesta.text


def test_salud_responde_funcionando():
    respuesta = cliente.get("/salud")
    assert respuesta.status_code == 200
    assert respuesta.json() == {"estado": "Funcionando"}


def test_api_devuelve_los_datos_del_proyecto():
    respuesta = cliente.get("/api/proyecto")
    assert respuesta.status_code == 200
    assert respuesta.json()["aprendiz"] == proyecto.APRENDIZ


def test_api_devuelve_la_version():
    respuesta = cliente.get("/api/version")
    assert respuesta.status_code == 200
    assert respuesta.json() == {"version": proyecto.VERSION}


def test_documentacion_disponible():
    assert cliente.get("/docs").status_code == 200


def test_manifest_de_la_pwa_es_valido():
    manifest = cliente.get("/static/manifest.json").json()
    assert manifest["display"] == "standalone"
    tamanos = {icono["sizes"] for icono in manifest["icons"]}
    assert {"192x192", "512x512"} <= tamanos
    for icono in manifest["icons"]:
        assert cliente.get(icono["src"]).status_code == 200


def test_service_worker_se_sirve_desde_la_raiz():
    respuesta = cliente.get("/sw.js")
    assert respuesta.status_code == 200
    assert "javascript" in respuesta.headers["content-type"]
