# Diagrama de casos de uso

Mermaid no tiene un tipo de diagrama de casos de uso; se representa con un diagrama de flujo donde los actores son nodos redondeados y los casos de uso son óvalos. Los casos de uso detallados están en `docs/02_analisis/casos_de_uso.md`.

```mermaid
flowchart LR
    ADM([Administrador])
    EST([Estudiante])
    FUN([Funcionario])
    SUP([Supervisor])

    subgraph SIGESU
        UC1((Iniciar sesión))
        UC2((Gestionar usuarios y roles))
        UC3((Gestionar categorías))
        UC4((Registrar solicitud))
        UC5((Consultar mis solicitudes))
        UC6((Asignar o reasignar responsable))
        UC7((Rechazar, cerrar o reabrir solicitud))
        UC8((Consultar solicitudes asignadas))
        UC9((Cambiar estado y registrar solución))
        UC10((Consultar historial))
        UC11((Ver notificaciones))
        UC12((Consultar reportes))
    end

    ADM --- UC1 & UC2 & UC3 & UC6 & UC7 & UC10 & UC11 & UC12
    EST --- UC1 & UC4 & UC5 & UC10 & UC11
    FUN --- UC1 & UC8 & UC9 & UC10 & UC11
    SUP --- UC1 & UC10 & UC11 & UC12
```
