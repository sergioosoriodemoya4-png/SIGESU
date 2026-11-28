# Diagrama de estados del ciclo de vida de una solicitud

Las transiciones salen de la tabla `TRANSICIONES` de `app/dominio/estados.py`. Entre paréntesis se indica quién puede hacer cada cambio.

```mermaid
stateDiagram-v2
    [*] --> REGISTRADA : estudiante registra
    REGISTRADA --> ASIGNADA : asigna (administrador)
    REGISTRADA --> RECHAZADA : rechaza (administrador)
    ASIGNADA --> EN_PROCESO : atiende (funcionario responsable)
    EN_PROCESO --> RESUELTA : resuelve con solución (funcionario responsable)
    RESUELTA --> CERRADA : cierra (administrador)
    RESUELTA --> EN_PROCESO : retoma (funcionario responsable)
    CERRADA --> REABIERTA : reabre (administrador)
    REABIERTA --> EN_PROCESO : atiende (funcionario responsable)
    RECHAZADA --> [*]
```

## Notas

- RECHAZADA es un estado final: no admite transiciones.
- Una solicitud CERRADA solo admite la transición a REABIERTA.
- Reasignar el responsable no cambia el estado (en ASIGNADA, EN_PROCESO o REABIERTA), pero queda en el historial.
- La transición RESUELTA → EN_PROCESO no aparece en la guía del docente. Existe para retomar una solicitud cuya solución no fue satisfactoria. **El equipo debe confirmar esta justificación o retirar la transición del sistema.**
- Todo cambio exige una observación; pasar a RESUELTA exige además la solución.
