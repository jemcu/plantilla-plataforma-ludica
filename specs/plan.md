# Plan técnico

## Arquitectura

Capas: rutas, servicios, modelos y plantillas.

## Modelo de datos

```mermaid
erDiagram
    CLASE ||--o{ NINO : tiene
    ACTIVIDAD ||--o{ PREGUNTA : contiene
    NINO ||--o{ INTENTO : realiza
    ACTIVIDAD ||--o{ INTENTO : recibe

    CLASE {
        int id
        str nombre
        str codigo
    }
    NINO {
        int id
        str alias
        str avatar
        int clase_id
    }
    ACTIVIDAD {
        int id
        str titulo
        str descripcion
        int orden
    }
    PREGUNTA {
        int id
        str enunciado
        str opciones
        str respuesta_correcta
        int actividad_id
    }
    INTENTO {
        int id
        int nino_id
        int actividad_id
        int aciertos
        int total
        int duracion_segundos
        datetime fecha
    }
```

## Contrato de API

| Método | Ruta | Descripción | Respuesta |
| --- | --- | --- | --- |
| GET | /api/actividades | Lista actividades | 200 |
| POST | /api/actividades | Crea una actividad | 201 |
| GET | /api/actividades/{id} | Consulta una actividad | 200 o 404 |
| PUT | /api/actividades/{id} | Actualiza una actividad | 200 o 404 |
| DELETE | /api/actividades/{id} | Elimina una actividad | 204 o 404 |

## Decisiones

Cada decisión importante se registra como ADR en `specs/adr/`.
# Plan técnico

## Arquitectura

Capas: rutas, servicios, modelos y plantillas.

## Modelo de datos

```mermaid
erDiagram
```

## Contrato de API

| Método | Ruta | Descripción | Respuesta |
| --- | --- | --- | --- |
| GET | /salud | Estado del servicio | 200 |

## Decisiones

Cada decisión importante se registra como ADR en `specs/adr/`.
