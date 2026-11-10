# Semana 1: endpoint de versión

## Objetivo

Agregar `GET /api/version` para devolver la versión configurada en
`app/proyecto.py`, cubrirlo con una prueba y dejar registrado el proceso.

## Herramienta y modelo

Copilot en VS Code. El modelo utilizado no aparece en el historial disponible.

## Prompt

> Lee AGENTS.md. Agrega el endpoint GET /api/version, que devuelva la versión definida
> en app/proyecto.py, con su prueba en tests/test_inicio.py. Antes de escribir código,
> explícame qué archivos vas a modificar y espera mi aprobación.

Después de aprobar los archivos propuestos, se pidió ayuda para resolver una prueba
fallida de `/salud`. La decisión fue conservar el texto `"Funcionando"` y adaptar la
prueba al comportamiento real.

## Resultado

Se agregó `GET /api/version` en `app/rutas/api.py`, devolviendo
`{"version": proyecto.VERSION}`, y una prueba correspondiente en `tests/test_inicio.py`.
La prueba del endpoint pasó y Ruff no reportó problemas.

En la primera ejecución de la prueba de `/salud`, la ruta devolvía `"Funcionando"` y
la prueba todavía esperaba `"ok"`. Se conservó `"Funcionando"`, se cambió la expectativa
de la prueba y se renombró a `test_salud_responde_funcionando`. La prueba actualizada
pasó y Ruff también pasó.

Al principio las herramientas globales `pytest` y `ruff` no estaban disponibles; se
ejecutaron correctamente desde `.venv`.