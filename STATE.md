# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

MVP del taller 9 implementado localmente: entrada y juego del niño, mecánica Racha Diaria,
autenticación del docente y reporte de progreso. La versión local es 1.0.0. La suite completa
terminó con 77 pruebas aprobadas y Ruff sin errores. La publicación de esta versión en Render
y la etiqueta `v1.0` aún están pendientes de integración y verificación.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-09 | Usar la plantilla del curso con FastAPI | Es el stack definido para el
proyecto|
| 2026-11-10 | Agregar `GET /api/version` y devolver `"Funcionando"` en `/salud` | Exponer la versión centralizada y alinear la prueba de salud con la respuesta elegida |
| 2026-12-03 | Proteger el reporte con la sesión del docente y agregar búsqueda por alias | El reporte contiene el progreso de todos los niños y debe limitarse al docente |
| 2026-12-03 | Establecer la versión local 1.0.0 y documentar las limitaciones de persistencia | Preparar el producto para su revisión y publicación |

## Siguiente paso

Ejecutar pruebas y Ruff, integrar los cambios mediante el flujo acordado, verificar las seis
historias en Render y crear la etiqueta `v1.0` después de confirmar el despliegue.