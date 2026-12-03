# Respuestas del cliente

Documento de definiciones del proyecto **Lógica y Programación** con la mecánica **Racha diaria**.

## Usuarios y acceso

- **Niño:** entra con el código de su clase (6 caracteres), elige su alias en la lista de la clase y selecciona uno de los 6 avatares disponibles (`colibri`, `tortuga`, `delfin`, `jaguar`, `buho`, `rana`). No usa correo ni contraseña.
- **Docente:** entra con usuario y contraseña (almacenada como hash PBKDF2-SHA256) para gestionar actividades y consultar el reporte de progreso.

## Contenido inicial

- Una clase inicial con código de 6 caracteres (`LOG123`).
- Tres niños ficticios sin datos personales reales.
- Tres actividades ordenadas de Lógica y Programación, cada una con 5 preguntas de 3 a 4 opciones y una respuesta correcta incluida en las opciones.

## Regla de la mecánica

La mecánica del proyecto es **Racha diaria**:

- El primer día en que el niño termina al menos una actividad obtiene **10 puntos** base y una **racha actual de 1**.
- Cada día consecutivo jugado suma puntos según su posición en la racha: `10 + 5 * (dia_de_racha - 1)`, con un máximo de **35 puntos** diarios (a partir del día 6 consecutivo).
- Jugar varias actividades el mismo día no aumenta la racha ni suma puntos adicionales ese mismo día.
- La racha actual sigue viva si el último día jugado es hoy o ayer (según la hora de Colombia, `UTC-5`). Si pasó más tiempo sin jugar, la racha actual se muestra como `0` hasta que vuelva a jugar, momento en que reinicia en `1`.
- Se conserva siempre la **racha más larga** alcanzada por el niño y el total acumulado de **puntos**.

## Reporte y fechas

- Los intentos guardan `duracion_segundos` y `fecha` en hora de Colombia (`UTC-5`, sin zona horaria).
- En la página del reporte del docente, el tiempo total de juego se muestra en minutos con un decimal.
