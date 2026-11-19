# Ficha de la mecánica

## Nombre

Racha diaria

## Propósito

Motivar a los niños a practicar Lógica y Programación de manera constante mediante una
racha que representa días consecutivos con al menos una actividad completada.

## Participantes

- Niño: realiza actividades y observa el estado de su racha.
- Docente: puede consultar el seguimiento de las actividades relacionadas con la racha.

## Componentes

- Día actual.
- Último día en que el niño completó una actividad.
- Conteo de días consecutivos.
- Mejor racha alcanzada.
- Indicador visual del estado diario: completado o pendiente.

## Flujo básico

1. El niño inicia sesión en su clase con código y avatar.
2. El niño selecciona una actividad de Lógica y Programación.
3. Al completar correctamente la actividad, el sistema registra el avance del día.
4. Si existe una racha activa y el día siguiente mantiene la continuidad, el conteo aumenta.
5. Si pasa un día sin actividad, la racha actual se reinicia.
6. El sistema conserva la mejor racha alcanzada.

## Reglas propuestas

- Una actividad cuenta una sola vez por día para mantener la racha.
- Completar varias actividades el mismo día no aumenta la racha varias veces.
- Las repeticiones conservan el progreso existente.
- Si el niño repite una actividad completada, la mejor racha no disminuye.
- La racha se consulta usando el día local del niño.

## Retroalimentación

Al completar una actividad, la interfaz debe mostrar un mensaje claro y positivo. También debe
mostrar cuántos días lleva la racha y si ya completó la actividad del día.

## Límites del MVP

- No requiere base de datos ni cuentas personales.
- No incluye niveles premium, pagos ni datos personales.
- No incluye notificaciones externas.
- Puede usar datos en memoria para las pruebas iniciales.

## Criterios de aceptación

- El progreso completado en un día aparece como pendiente o completado.
- Una segunda actividad completada el mismo día no duplica la racha.
- Un nuevo día consecutivo aumenta la racha activa en una unidad.
- Un día perdido reinicia la racha actual a cero o al estado inicial acordado.
- La mejor racha nunca baja si el niño repite o abandona una actividad.