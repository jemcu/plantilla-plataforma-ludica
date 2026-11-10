# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

Plantilla desplegada en Render. Se agregó `GET /api/version`, que devuelve la versión de
`app/proyecto.py`, con una prueba en `tests/test_inicio.py`. La prueba de `/salud` ahora
valida el estado `"Funcionando"`.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-09 | Usar la plantilla del curso con FastAPI | Es el stack definido para el
proyecto|
| 2026-11-10 | Agregar `GET /api/version` y devolver `"Funcionando"` en `/salud` | Exponer la versión centralizada y alinear la prueba de salud con la respuesta elegida |

## Siguiente paso

Ejecutar la suite completa de pruebas y definir la próxima funcionalidad del proyecto.