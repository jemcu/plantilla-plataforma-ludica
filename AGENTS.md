# AGENTS.md

Contexto del proyecto para los agentes de IA. Léalo antes de cualquier cambio.

## Proyecto

Plataforma web lúdica de cursos para niños. Roles: docente y niño (el niño entra con código de clase y avatar, sin correo). Identidad del proyecto (aprendiz, curso, mecánica, URL pública, versión) vive solo en `app/proyecto.py` y de ahí la leen rutas, plantillas, pruebas y `entregar.py`.

## Stack

- Python >=3.11 (CI usa 3.13), FastAPI, Jinja2
- SQLModel con SQLite en desarrollo y PostgreSQL al publicar
- pytest con TestClient, Ruff, pre-commit
- GitHub Actions para CI y Render para despliegue

## Comandos

- Entorno: `python -m venv .venv`; activar (Windows `.venv\Scripts\activate`, Unix `source .venv/bin/activate`); `pip install -r requirements-dev.txt`
- Ejecutar: `uvicorn app.main:app --reload` (http://127.0.0.1:8000; docs en /docs; salud en /salud)
- Pruebas todas: `pytest -v`
- Una prueba: `pytest tests/test_inicio.py::test_salud_responde_ok -v` (o `pytest -k "salud" -v`)
- Estilo: `ruff check .`
- Pre-commit: `pre-commit install`; los hooks ejecutan `ruff check` y `pytest -q`
- Entrega: copiar `entregas/plantilla.md` a `entregas/semana-N.md`, responder y `python entregar.py N`
- Producción (Render): build `pip install -r requirements.txt`; arranque `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

## Estructura

- `app/main.py`: punto de entrada; monta `/static`, incluye los routers de páginas, API, actividades, juego, niños y docente
- `app/proyecto.py`: fuente única de identidad del proyecto
- `app/rutas/`: reciben la petición y llaman a los servicios; sin regla de negocio
- `app/servicios/`: reglas de negocio, incluida la mecánica y el reporte de progreso
- `app/modelos/`: tablas de SQLModel
- `app/templates/` y `app/static/`: interfaz y PWA
- `tests/`: pruebas (pythonpath `.`); `tests/aceptacion/`: criterios de `specs/spec.md`, archivos `test_<historia>.py`
- `specs/`: especificación, plan, flujo, tareas y ADR en `specs/adr/`
- `prompts/`: prompts versionados como `semana-N-tema.md`

## Convenciones

- Nombres en español, claros y completos.
- Cambios pequeños, una tarea por rama y prueba antes del código.
- Identidad del proyecto solo en `app/proyecto.py`; no duplicar valores.
- Pruebas de aceptación en `tests/aceptacion/test_<historia>.py` alineadas a `specs/spec.md`.
- Prompts con cuatro partes: objetivo, herramienta/modelo, prompt, resultado.
- Al iniciar cada sesión, leer STATE.md.

## Quirks y gotchas

- La dependencia de desarrollo es `httpx2`, no `httpx`; el TestClient funciona con ella. No "corregir".
- El service worker se sirve desde la raíz `/sw.js` (FileResponse sin caché) por su alcance; no moverlo a `/static`.
- Ruff: line-length 100, target py311, reglas `E,F,B,I`.
- pytest usa pythonpath `["."]`: ejecutar siempre desde la raíz del repo.
- Copiar `.env.example` a `.env` (SECRET_KEY y DATABASE_URL); `.env` está en `.gitignore`. Nunca subir secretos.
- Base de datos: SQLite en desarrollo (`sqlite:///./plataforma.db`), PostgreSQL en Render. No hay herramienta de migraciones configurada todavía.
- Render usa `autoDeployTrigger: checksPass`; el CI (Ruff, pytest y arranque en `/salud`) debe pasar.
- `entregar.py` extrae la sección `## Lecciones aprendidas` de este archivo para el PDF: mantener ese encabezado.
- `app/proyecto.py` se importa al arrancar; valores inválidos rompen la app y las pruebas.
- Las páginas de niño y docente usan sesiones; protege `/api/reporte` con `docente_actual` y redirige las páginas HTML del docente si no hay sesión válida.
- La aplicación inicializa el docente solo si `DOCENTE_CONTRASENA` está definida; no guardar esa clave en archivos versionados.

## Qué no hacer

- No escribir claves ni contraseñas en el código: se leen de variables de entorno.
- No instalar dependencias sin verificar que existen en pypi.org.
- No modificar ni borrar pruebas para que pasen.
- No usar datos personales reales.
- No mezclar dependencias de runtime (`requirements.txt`) con las de desarrollo (`requirements-dev.txt`).
- No hacer commit ni push: los hace el
desarrollador.

## Lecciones aprendidas

Especificar y analizar antes de programar, cuidar el modelo de datos como base del sistema,
dirigir y auditar al agente correctamente y pensar en el ciclo de vida y el despliegue real.
Las consultas de reportes deben incluir a quienes no tienen intentos, contar actividades sin
duplicarlas y mantenerse detrás de la autorización del docente.
Los campos `datetime` se declaran con `sa_column=Column(DateTime)` y se guardan en hora de
Colombia, porque SQLModel rechaza fechas sin zona horaria en otras columnas.