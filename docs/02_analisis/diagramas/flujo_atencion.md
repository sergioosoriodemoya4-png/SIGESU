# Diagrama de actividad: atención de una solicitud

Muestra el flujo principal del sistema, desde que el estudiante registra la solicitud hasta su cierre, con las decisiones que imponen las reglas de negocio.

```mermaid
flowchart TD
    A([Inicio]) --> B[Estudiante inicia sesión]
    B --> C[Registra solicitud: categoría, prioridad, descripción]
    C --> D{¿Datos válidos?}
    D -- No --> C
    D -- Sí --> E[Estado REGISTRADA. Se crea código e historial]
    E --> F[Se notifica a los administradores]
    F --> G{¿Administrador acepta la solicitud?}
    G -- No --> H[Estado RECHAZADA, final]
    G -- Sí --> I[Administrador asigna un funcionario con motivo]
    I --> J[Estado ASIGNADA. Se notifica al funcionario y al estudiante]
    J --> K[Funcionario pasa a EN_PROCESO con observación]
    K --> L[Funcionario registra la solución]
    L --> M{¿Solución y observación completas?}
    M -- No --> L
    M -- Sí --> N[Estado RESUELTA. Se notifica al estudiante]
    N --> O{¿Administrador acepta la solución?}
    O -- No, se retoma --> K
    O -- Sí --> P[Estado CERRADA]
    P --> Q{¿Se requiere reapertura?}
    Q -- Sí --> R[Administrador reabre: REABIERTA]
    R --> K
    Q -- No --> S([Fin])
    H --> S
```
