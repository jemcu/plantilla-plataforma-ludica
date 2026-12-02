# Especificación del MVP

## Contexto

La plataforma sirve a niños de 6 a 10 años y permite resolver actividades de Lógica y Programación mediante la mecánica Racha diaria. Los usuarios son el docente, que gestiona las actividades y consulta el progreso, y el niño, que entra con el código de clase, un alias y un avatar.

## Historias de usuario

### H1. El docente gestiona las actividades del curso

Como docente, quiero crear, consultar, actualizar y eliminar actividades, para mantener el curso organizado.

**Criterios de aceptación**

- Dado que no existen actividades, cuando el docente consulta la lista, entonces recibe 200 y una lista vacía.
- Dado que el docente registra una actividad con título y al menos 5 preguntas válidas, cuando la crea, entonces recibe 201 y el identificador de la actividad y de cada pregunta.
- Dado que una actividad existe, cuando el docente la consulta, actualiza o elimina, entonces recibe 200, 200 o 204 respectivamente.
- Dado que una actividad no existe, cuando el docente consulta, actualiza o elimina su identificador, entonces recibe 404.

### H2. La plataforma inicia con contenido del curso

Como usuario, quiero que la plataforma cargue contenido inicial, para usarla sin iniciar desde una base vacía.

**Criterios de aceptación**

- Dado que la base está vacía, cuando inicia la aplicación, entonces carga una clase, 3 niños ficticios y 3 actividades de Lógica y Programación.
- Dado que cada actividad inicial tiene 5 preguntas, cuando se consulta el contenido, entonces cada pregunta tiene de 3 a 4 opciones y una respuesta correcta incluida entre ellas.
- Dado que la base ya tiene una clase, cuando se reinicia la aplicación, entonces no duplica ni reemplaza los datos iniciales.

### H3. El niño entra con el código de la clase, su alias y un avatar

Como niño, quiero identificarme con mi clase y mi avatar, para ingresar sin datos personales.

**Criterios de aceptación**

- Dado que el niño escribe un código de clase válido, cuando elige su alias y uno de los 6 avatares, entonces ingresa con su perfil ficticio.
- Dado que los avatares disponibles son colibri, tortuga, delfin, jaguar, buho y rana, cuando el niño elige uno, entonces se guarda exactamente ese valor.

### H4. El niño resuelve una actividad y sabe de inmediato si acertó

Como niño, quiero recibir el resultado al responder, para continuar con retroalimentación inmediata.

**Criterios de aceptación**

- Dado que el niño responde una pregunta correctamente, cuando envía su respuesta, entonces la plataforma registra el acierto de inmediato.
- Dado que el niño responde una actividad completa, cuando termina el intento, entonces se registran aciertos, total de preguntas, duración y fecha.

### H5. La plataforma aplica la regla de Racha diaria

Como niño, quiero sumar puntos por los días en que juego y conservar mi racha, para sentir progreso continuo.

**Criterios de aceptación**

- Dado que el niño termina al menos una actividad el primer día jugado, cuando se actualiza su racha, entonces obtiene 10 puntos base y una racha actual de 1.
- Dado que el niño juega un día seguido, cuando termina al menos una actividad ese día, entonces obtiene 10 puntos base más 5 puntos por el segundo día de racha.
- Dado que el niño mantiene una racha de 3 días, cuando termina una actividad, entonces obtiene 20 puntos ese día.
- Dado que mantiene 6 o más días seguidos, cuando termina una actividad, entonces recibe 35 puntos como máximo.
- Dado que pasa un día sin jugar, cuando vuelve a jugar, entonces la racha vuelve a 1.
- Dado que juega varias veces el mismo día, cuando termina varios intentos, entonces no aumenta la racha ni suma puntos adicionales ese día.

### H6. El docente consulta el progreso de cada niño

Como docente, quiero ver los intentos y la racha de cada niño, para conocer su progreso.

**Criterios de aceptación**

- Dado que un niño tiene intentos registrados, cuando el docente consulta su progreso, entonces puede ver los aciertos y el total de cada intento.
- Dado que un niño ha jugado varios días, cuando el docente consulta su progreso, entonces puede ver la racha actual y la racha más larga.

## Requisitos funcionales

| Código | Requisito | Historia |
| --- | --- | --- |
| RF1 | Gestionar actividades y preguntas con operaciones CRUD | H1 |
| RF2 | Cargar datos iniciales de forma idempotente | H2 |
| RF3 | Permitir entrada con código de clase, alias y avatar | H3 |
| RF4 | Registrar aciertos y finalizar intentos | H4 |
| RF5 | Aplicar la regla de Racha diaria | H5 |
| RF6 | Consultar el progreso de los niños | H6 |

## Requisitos no funcionales

| Código | Requisito | Cómo se verifica |
| --- | --- | --- |
| RNF1 | Las respuestas invalidas de la API devuelven 422 | Pruebas de aceptación |
| RNF2 | Las actividades se ordenan por el campo orden | Prueba de listado |
| RNF3 | Los datos ficticios no incluyen nombres personales reales | Revisión del contenido inicial |

## Casos límite

- El título de una actividad no puede estar vacío.
- Una actividad debe tener al menos 5 preguntas.
- Cada pregunta debe tener de 3 a 4 opciones.
- La respuesta correcta debe existir entre las opciones.
- El progreso no debe contar varias veces los intentos del mismo día.

## Fuera de alcance

- Arrastrar elementos.
- Tocar mapas.
- Otros tipos de actividad distintos de preguntas con opciones.
- Autenticación por contraseña o correo electrónico.

## Criterios de terminado

- Las seis historias tienen criterios verificables Dado/Cuando/Entonces.
- Las pruebas de aceptación pasan.
- Las 15 preguntas iniciales fueron revisadas por una persona.
- El despliegue responde en /api/actividades.

## Dudas abiertas

| Duda | Supuesto |
| --- | --- |
| ¿La duración debe mostrarse en minutos o segundos? | Se guarda en duracion_segundos. |
| ¿La fecha del intento usa zona horaria local o Colombia? | Se usa la fecha de Colombia para la racha diaria. |
