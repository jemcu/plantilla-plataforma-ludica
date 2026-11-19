# Encargo del proyecto

## Curso

Lógica y Programación.

## Propósito

Crear una plataforma web lúdica que ayude a niños a aprender y practicar contenidos de
lógica y programación mediante actividades breves, motivadoras y fáciles de completar.

## Usuarios

- **Docente:** organiza y propone las actividades del curso, revisa el avance de los niños y
  acompaña el proceso de aprendizaje.
- **Niño:** participa con el código de su clase y un avatar, sin necesidad de correo electrónico
  ni contraseña personal.

## Alcance esperado

La plataforma debe permitir:

1. Mostrar la identidad del curso y el nombre del aprendiz en la interfaz.
2. Permitir el ingreso del niño mediante código de clase y selección de avatar.
3. Presentar actividades relacionadas con lógica y programación.
4. Registrar el progreso y los resultados obtenidos por cada niño.
5. Mostrar avances, puntajes o recompensas visuales de forma comprensible para niños.
6. Permitir al docente consultar el estado general de las actividades y del curso.

## Experiencia del niño

La interfaz debe ser clara, sencilla y accesible. Debe usar lenguaje directo, botones grandes,
mensajes positivos y poca carga de texto. El progreso debe ser visible y el niño debe recibir
confirmación inmediata al completar una actividad.

## Mecánica principal

La plataforma incorpora una mecánica de racha diaria: el niño mantiene o aumenta su racha
cuando completa una actividad dentro del periodo correspondiente al día.

## Requisitos generales

- Los datos personales reales no deben almacenarse ni mostrarse.
- Los datos de ejemplo deben ser ficticios.
- La aplicación debe funcionar en dispositivos móviles y de escritorio.
- Las rutas, plantillas y pruebas deben leer la identidad del curso desde
  `app/proyecto.py`.
- El sistema debe separar las rutas HTTP de la lógica de negocio.

## Criterios de terminado

- La aplicación inicia correctamente.
- La página principal muestra el curso, el aprendiz y la mecánica configurados.
- Las funcionalidades implementadas tienen pruebas verificables.
- Las pruebas y la revisión de estilo pasan.