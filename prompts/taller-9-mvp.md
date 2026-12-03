# Registro de prompts — Taller 9

## Nota de trazabilidad

Las conversaciones originales de las actividades 1 a 4 no estaban registradas en este archivo.
Sus secciones son síntesis reconstruidas a partir de los criterios de la guía y del código
existente; no son transcripciones literales. Las actividades 5 y 6 documentan el trabajo de
esta sesión. No se incluyen credenciales ni datos personales.

## Actividad 1 — Entrada del niño

**Objetivo:** permitir que el niño encuentre su clase por código, seleccione un alias y un avatar
válido, y mantenga su identidad en una sesión.

**Herramienta y modelo:** Copilot en VS Code; modelo no registrado.

**Prompt resumido:** implementar el flujo de entrada infantil con código de clase, validación de
alias/avatar y sesión; conservar los datos ficticios y cubrir los criterios de aceptación.

**Resultado registrado:** flujo web y API de entrada, listado de niños, sesión y pruebas de
aceptación disponibles.

## Actividad 2 — Pantalla de juego

**Objetivo:** presentar preguntas, evaluar cada respuesta en el servidor y guardar el intento
completo del niño.

**Herramienta y modelo:** Copilot en VS Code; modelo no registrado.

**Prompt resumido:** agregar juego de preguntas con retroalimentación inmediata; no enviar la
respuesta correcta a la pantalla de juego y registrar aciertos, duración y fecha.

**Resultado registrado:** pantalla de juego, validación de respuestas y registro de intentos
disponibles con pruebas de aceptación.

## Actividad 3 — Regla de Racha Diaria

**Objetivo:** aplicar la regla propia del curso en un servicio aislado y exponer su progreso.

**Herramienta y modelo:** Copilot en VS Code; modelo no registrado.

**Prompt resumido:** calcular puntos diarios, racha actual y racha más larga sin contar dos
veces las partidas del mismo día; usar la fecha de Colombia y mostrar el progreso al niño.

**Resultado registrado:** servicio de mecánica, API de progreso y panel del niño con pruebas.

## Actividad 4 — Acceso del docente

**Objetivo:** autenticar al docente y limitar las operaciones de gestión a su sesión.

**Herramienta y modelo:** Copilot en VS Code; modelo no registrado.

**Prompt resumido:** almacenar contraseñas mediante hash con sal, leer la contraseña inicial
desde `DOCENTE_CONTRASENA` y proteger las operaciones de gestión.

**Resultado registrado:** autenticación, cierre de sesión y rutas de gestión protegidas con
pruebas de aceptación.

## Actividad 5 — Reporte de progreso

**Objetivo:** entregar a cada docente autenticado un resumen por niño de intentos, actividades
distintas completadas y duración total, con filtro por alias.

**Herramienta y modelo:** Copilot en VS Code; modelo no registrado.

**Prompt aplicado:** implementar `GET /api/reporte` con las claves `nino_id`, `alias`, `avatar`,
`intentos`, `actividades_completadas` y `tiempo_juego_segundos`; incluir niños sin intentos,
ordenar por alias, contar cada actividad una sola vez y filtrar sin distinguir mayúsculas.
Proteger el API con `docente_actual`. Crear `/docente/reporte` con tiempo en minutos a un
decimal, búsqueda por alias y salida del docente con redirección 303. Añadir pruebas sin cambiar
las pruebas existentes ni las dependencias.

**Resultado registrado:** siete pruebas de aceptación nuevas cubren autorización, agregación,
niños sin actividad, filtro, presentación y cierre de sesión.

## Actividad 6 — Versión 1.0

**Objetivo:** documentar el producto, identificar la versión local y preparar su revisión.

**Herramienta y modelo:** Copilot en VS Code; modelo no registrado.

**Prompt aplicado:** documentar las seis historias del MVP y el uso local, pruebas y despliegue
en Render. Actualizar la versión a 1.0.0, el estado del proyecto, las lecciones aprendidas y
este registro. Describir las limitaciones reales de SQLite temporal, el endpoint público de
actividades y los puntajes enviados por el cliente. No publicar secretos ni afirmar un
despliegue que no se haya verificado.

**Resultado registrado:** README de ocho secciones, versión local 1.0.0, estado y lecciones
actualizados, y pendientes de integración/Render anotados.
