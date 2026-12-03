# Plataforma lúdica de cursos para niños

## Descripción

Aplicación web para que niños de 6 a 10 años practiquen Lógica y Programación. El curso usa
la mecánica Racha Diaria, que reconoce los días consecutivos de juego con puntos.

- **Aprendiz:** Gemima Beatriz Cerpa Urango
- **Curso y mecánica:** Lógica y Programación — Racha Diaria

El proyecto se distribuye bajo la licencia MIT.

## Funcionalidades

- **H1 — Gestión de actividades:** el docente autenticado crea, consulta, actualiza y elimina
  actividades con preguntas.
- **H2 — Contenido inicial:** al iniciar con una base vacía, se cargan la clase, los perfiles
  ficticios y tres actividades del curso.
- **H3 — Entrada del niño:** el niño ingresa con el código de su clase, elige su alias y uno
  de los avatares disponibles.
- **H4 — Juego y retroalimentación:** el niño responde preguntas y recibe el resultado de cada
  respuesta; los intentos guardan aciertos, duración y fecha.
- **H5 — Racha Diaria:** la aplicación calcula puntos, racha actual y racha más larga.
- **H6 — Reporte docente:** el docente consulta intentos, actividades completadas y tiempo de
  juego por niño, con búsqueda por alias.

## Requisitos

- Python 3.11 o posterior.
- `pip` y PowerShell en Windows.
- Git para clonar el repositorio y contribuir.

## Ejecución local

Desde PowerShell, en la carpeta del proyecto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
$env:SECRET_KEY = python -c "import secrets; print(secrets.token_urlsafe(32))"
$secreta = Read-Host "Contraseña inicial del docente" -AsSecureString
$env:DOCENTE_CONTRASENA = [System.Net.NetworkCredential]::new("", $secreta).Password
python -m uvicorn app.main:app --reload
```

La aplicación queda disponible en `http://127.0.0.1:8000`. La documentación interactiva de la
API está en `http://127.0.0.1:8000/docs`. Si no se define `DATABASE_URL`, se usa SQLite local
en `plataforma.db`.

## Pruebas

Desde la raíz del proyecto:

```powershell
python -m pytest -v
ruff check .
```

El flujo de integración continua de GitHub Actions ejecuta Ruff, las pruebas y una comprobación
de arranque en `/salud` con Python 3.13.

## Despliegue

`render.yaml` configura el servicio web de Render, el comando de inicio y la comprobación de
salud. `SECRET_KEY` se genera en Render. En el panel del servicio se debe definir
`DOCENTE_CONTRASENA` con una contraseña inventada para la cuenta inicial del docente; no se
debe guardar esa contraseña en el repositorio. Render despliega cuando los checks configurados
para el repositorio pasan.

## Dirección pública

La dirección configurada en `app/proyecto.py` es
[`https://plataforma-ludica-tgcf.onrender.com/`](https://plataforma-ludica-tgcf.onrender.com/).

## Instalar en el teléfono

En Android, abre la aplicación en Chrome o Edge y pulsa **Instalar la aplicación**. Si el navegador
no ofrece el aviso automático, el botón muestra cómo instalarla desde el menú del navegador.
En iPhone o iPad, abre el sitio en Safari, pulsa **Compartir** y luego **Agregar a pantalla de
inicio**; iOS no permite que una página web abra directamente ese aviso.

## Limitaciones conocidas

- En la configuración actual, Render usa SQLite en el sistema de archivos temporal del servicio;
  no se configura un disco persistente. En el plan gratuito el servicio puede suspenderse por
  inactividad y ese almacenamiento se pierde al desplegar de nuevo o reactivar el servicio.
  Los intentos se pierden; al iniciar, el contenido inicial y el docente se crean de nuevo
  si corresponde. Para conservar datos se requiere una base de datos persistente.
- `GET /api/actividades` es público y, por compatibilidad con el contrato actual, incluye las
  respuestas correctas. La API de juego omite esa respuesta y el servidor revisa cada selección.
- Al finalizar una partida, el navegador envía el número de aciertos. El servidor valida que el
  valor sea posible, pero un cliente modificado podría alterar el puntaje comunicado.
- No hay herramienta de migraciones de base de datos configurada.
