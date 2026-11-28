# Modelo entidad-relación

Corresponde al script `schema.sql`. El detalle de cada columna está en `docs/03_diseno/base_datos.md`.

```mermaid
erDiagram
    ROLES ||--o{ USUARIOS : "tiene"
    USUARIOS ||--o{ SOLICITUDES : "registra (solicitante)"
    USUARIOS |o--o{ SOLICITUDES : "atiende (responsable)"
    CATEGORIAS ||--o{ SOLICITUDES : "clasifica"
    SOLICITUDES ||--o{ HISTORIAL_ESTADOS : "registra cambios"
    USUARIOS ||--o{ HISTORIAL_ESTADOS : "realiza"
    USUARIOS ||--o{ NOTIFICACIONES : "recibe"
    SOLICITUDES |o--o{ NOTIFICACIONES : "origina"

    ROLES {
        int id PK
        varchar nombre UK
    }
    USUARIOS {
        int id PK
        varchar nombre
        varchar correo UK
        varchar password_hash
        int rol_id FK
        tinyint activo
        datetime creado_en
    }
    CATEGORIAS {
        int id PK
        varchar nombre UK
        varchar descripcion
        tinyint activa
    }
    SOLICITUDES {
        int id PK
        varchar codigo UK
        datetime fecha_registro
        int solicitante_id FK
        int categoria_id FK
        text descripcion
        enum prioridad
        int responsable_id FK
        enum estado
        text solucion
        datetime actualizado_en
    }
    HISTORIAL_ESTADOS {
        int id PK
        int solicitud_id FK
        varchar estado_anterior
        varchar estado_nuevo
        int usuario_id FK
        text observacion
        datetime fecha
    }
    NOTIFICACIONES {
        int id PK
        int usuario_id FK
        int solicitud_id FK
        varchar mensaje
        tinyint leida
        datetime fecha
    }
```
