"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, Request, status
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.modelos import Actividad, Docente, Nino
from app.rutas.dependencias import SesionDep
from app.servicios import docentes, juego, mecanica, ninos, reporte

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter(include_in_schema=False)


@router.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return plantillas.TemplateResponse(
        request,
        "inicio.html",
        {
            "aprendiz": proyecto.APRENDIZ,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
            "version": proyecto.VERSION,
        },
    )


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )


@router.get("/entrar", response_class=HTMLResponse)
def pagina_entrar(request: Request):
    return plantillas.TemplateResponse(request, "entrar.html", {"error": None})


@router.post("/entrar")
def procesar_entrar(request: Request, codigo: Annotated[str, Form()]):
    codigo_limpio = codigo.strip().upper()
    if not codigo_limpio:
        return plantillas.TemplateResponse(
            request,
            "entrar.html",
            {"error": "Escribe el código de tu clase."},
        )
    return RedirectResponse(
        url=f"/entrar/{codigo_limpio}",
        status_code=status.HTTP_303_SEE_OTHER,
    )


@router.get("/entrar/{codigo}", response_class=HTMLResponse)
def pagina_elegir(request: Request, codigo: str, sesion: SesionDep):
    codigo_limpio = codigo.strip().upper()
    lista_ninos = ninos.listar_ninos_de_clase(sesion, codigo_limpio)
    if lista_ninos is None:
        return plantillas.TemplateResponse(
            request,
            "entrar.html",
            {"error": f"No existe una clase con el código {codigo_limpio}."},
        )
    return plantillas.TemplateResponse(
        request,
        "elegir.html",
        {
            "codigo": codigo_limpio,
            "ninos": lista_ninos,
            "avatares": ninos.AVATARES,
            "error": None,
        },
    )


@router.post("/entrar/{codigo}")
def procesar_elegir(
    request: Request,
    codigo: str,
    sesion: SesionDep,
    nino_id: Annotated[int, Form()],
    avatar: Annotated[str, Form()],
):
    codigo_limpio = codigo.strip().upper()
    lista_ninos = ninos.listar_ninos_de_clase(sesion, codigo_limpio)
    if lista_ninos is None:
        return plantillas.TemplateResponse(
            request,
            "entrar.html",
            {"error": f"No existe una clase con el código {codigo_limpio}."},
        )
    if avatar not in ninos.AVATARES:
        return plantillas.TemplateResponse(
            request,
            "elegir.html",
            {
                "codigo": codigo_limpio,
                "ninos": lista_ninos,
                "avatares": ninos.AVATARES,
                "error": "Elige uno de los 6 avatares disponibles.",
            },
        )
    nino = ninos.ingresar_nino(sesion, codigo_limpio, nino_id, avatar)
    if nino is None:
        return plantillas.TemplateResponse(
            request,
            "elegir.html",
            {
                "codigo": codigo_limpio,
                "ninos": lista_ninos,
                "avatares": ninos.AVATARES,
                "error": "El alias elegido no pertenece a esta clase.",
            },
        )
    request.session["nino_id"] = nino.id
    return RedirectResponse(url="/juego", status_code=status.HTTP_303_SEE_OTHER)


def _nino_en_sesion(request: Request, sesion: SesionDep) -> Nino | None:
    nino_id = request.session.get("nino_id")
    if nino_id is None:
        return None
    return sesion.get(Nino, nino_id)


@router.get("/juego", response_class=HTMLResponse)
def pagina_juego(request: Request, sesion: SesionDep):
    nino = _nino_en_sesion(request, sesion)
    if nino is None:
        return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)
    actividades = juego.listar_actividades_para_nino(sesion)
    estado = mecanica.progreso(sesion, nino.id)
    return plantillas.TemplateResponse(
        request,
        "juego.html",
        {"nino": nino, "actividades": actividades, "progreso": estado},
    )


@router.get("/juego/{actividad_id}", response_class=HTMLResponse)
def pagina_jugar(request: Request, actividad_id: int, sesion: SesionDep):
    nino = _nino_en_sesion(request, sesion)
    if nino is None:
        return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return RedirectResponse(url="/juego", status_code=status.HTTP_303_SEE_OTHER)
    return plantillas.TemplateResponse(
        request,
        "jugar.html",
        {"nino": nino, "actividad": actividad},
    )


@router.post("/salir")
def pagina_salir(request: Request):
    request.session.pop("nino_id", None)
    return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/docente/ingreso", response_class=HTMLResponse)
def pagina_docente_ingreso(request: Request):
    return plantillas.TemplateResponse(request, "docente_ingreso.html", {"error": None})


@router.post("/docente/ingreso")
def procesar_docente_ingreso(
    request: Request,
    sesion: SesionDep,
    usuario: Annotated[str, Form()],
    contrasena: Annotated[str, Form()],
):
    docente = docentes.autenticar(sesion, usuario.strip(), contrasena)
    if docente is None:
        return plantillas.TemplateResponse(
            request,
            "docente_ingreso.html",
            {"error": "Usuario o contraseña incorrectos."},
        )
    request.session["docente_id"] = docente.id
    return RedirectResponse(url="/docente/reporte", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/docente/reporte", response_class=HTMLResponse)
def pagina_docente_reporte(request: Request, sesion: SesionDep, alias: str = ""):
    docente_id = request.session.get("docente_id")
    docente = sesion.get(Docente, docente_id) if docente_id is not None else None
    if docente is None:
        request.session.pop("docente_id", None)
        return RedirectResponse(
            url="/docente/ingreso",
            status_code=status.HTTP_303_SEE_OTHER,
        )
    return plantillas.TemplateResponse(
        request,
        "reporte.html",
        {"reporte": reporte.generar_reporte(sesion, alias), "alias": alias},
    )


@router.post("/docente/salir")
def salir_docente(request: Request):
    request.session.pop("docente_id", None)
    return RedirectResponse(url="/docente/ingreso", status_code=status.HTTP_303_SEE_OTHER)
