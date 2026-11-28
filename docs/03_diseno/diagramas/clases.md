# Diagrama de clases

Las clases corresponden a `app/modelos.py` y `app/dominio/estados.py`. Las clases de datos (`Usuario`, `Categoria`, `Solicitud`, `HistorialEstado`, `Notificacion`) más el enumerado `Rol` forman las seis clases principales del modelo orientado a objetos.

```mermaid
classDiagram
    class Rol {
        <<enumeration>>
        ADMINISTRADOR
        ESTUDIANTE
        FUNCIONARIO
        SUPERVISOR
    }
    class Estado {
        <<enumeration>>
        REGISTRADA
        ASIGNADA
        EN_PROCESO
        RESUELTA
        CERRADA
        RECHAZADA
        REABIERTA
    }
    class Usuario {
        +int id
        +str nombre
        +str correo
        +str password_hash
        +Rol rol
        +bool activo
        +generar_hash(password) str
        +verificar_password(password) bool
        +tiene_rol(roles) bool
    }
    class Categoria {
        +int id
        +str nombre
        +str descripcion
        +bool activa
    }
    class Solicitud {
        +int id
        +str codigo
        +int solicitante_id
        +int categoria_id
        +str descripcion
        +str prioridad
        +Estado estado
        +int responsable_id
        +str solucion
        +datetime fecha_registro
        +es_responsable(usuario) bool
        +puede_ver(usuario) bool
    }
    class HistorialEstado {
        +int id
        +int solicitud_id
        +str estado_anterior
        +str estado_nuevo
        +int usuario_id
        +str observacion
        +datetime fecha
    }
    class Notificacion {
        +int id
        +int usuario_id
        +str mensaje
        +int solicitud_id
        +bool leida
        +datetime fecha
    }

    Usuario "1" --> "1" Rol : tiene
    Solicitud "1" --> "1" Estado : está en
    Usuario "1" -- "0..*" Solicitud : registra como solicitante
    Usuario "0..1" -- "0..*" Solicitud : atiende como responsable
    Categoria "1" -- "0..*" Solicitud : clasifica
    Solicitud "1" *-- "1..*" HistorialEstado : conserva
    Usuario "1" -- "0..*" HistorialEstado : realiza
    Usuario "1" -- "0..*" Notificacion : recibe
    Solicitud "0..1" -- "0..*" Notificacion : origina
```

## Multiplicidades

- Toda solicitud tiene un solicitante y una categoría; el responsable es opcional hasta que se asigna.
- Toda solicitud tiene al menos un movimiento en el historial (el de su registro).
- Una notificación puede no estar ligada a una solicitud.
