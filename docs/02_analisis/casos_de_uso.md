# Casos de uso: SIGESU

## 1. Lista de casos de uso por actor

| Actor | Casos de uso |
|---|---|
| Todos los roles | Iniciar sesión, cerrar sesión, ver notificaciones |
| Administrador | Gestionar usuarios, gestionar categorías, asignar o reasignar responsable, rechazar, cerrar y reabrir solicitudes, consultar reportes |
| Estudiante | Registrar solicitud, consultar mis solicitudes |
| Funcionario | Consultar solicitudes asignadas, cambiar estado a EN_PROCESO y a RESUELTA, registrar la solución |
| Supervisor | Consultar reportes y estadísticas |

Los tres casos descritos a continuación son CU01, CU02 y CU03.

## CU01. Registrar solicitud

| Elemento | Descripción |
|---|---|
| Actor | Estudiante |
| Requisito | RF04 |
| Precondiciones | El estudiante inició sesión. Existe al menos una categoría activa |
| Disparador | El estudiante elige «Nueva solicitud» |

**Flujo principal**

1. El sistema muestra el formulario con categoría, prioridad y descripción.
2. El estudiante elige la categoría y la prioridad (BAJA, MEDIA, ALTA o URGENTE) y escribe la descripción.
3. El estudiante pulsa «Registrar».
4. El sistema valida los datos.
5. El sistema crea la solicitud con estado REGISTRADA y le asigna un código con la forma SOL-000001.
6. El sistema guarda el primer movimiento en el historial con la observación «Solicitud registrada».
7. El sistema notifica a los administradores activos.
8. El sistema muestra el detalle de la solicitud.

**Flujos alternos**

- 4a. La descripción está vacía: el sistema muestra «La descripción es obligatoria» y no registra nada.
- 4b. La categoría no existe o está inactiva: el sistema muestra «Debe seleccionar una categoría válida».
- 4c. La prioridad no es válida: el sistema muestra «La prioridad no es válida».

**Postcondiciones:** la solicitud existe en estado REGISTRADA, con historial y notificaciones creados.

## CU02. Asignar y atender una solicitud

| Elemento | Descripción |
|---|---|
| Actores | Administrador y Funcionario |
| Requisitos | RF06, RF07, RF08, RF09, RF10 |
| Precondiciones | Existe una solicitud REGISTRADA y al menos un funcionario activo |
| Disparador | El administrador abre el detalle de una solicitud |

**Flujo principal**

1. El administrador elige un funcionario de la lista y escribe el motivo de la asignación.
2. El sistema pasa la solicitud a ASIGNADA, guarda el responsable y registra el movimiento en el historial.
3. El sistema notifica al funcionario y al estudiante.
4. El funcionario abre la solicitud desde su lista de asignadas y la cambia a EN_PROCESO con una observación.
5. Cuando termina, el funcionario cambia el estado a RESUELTA, escribe una observación y la solución aplicada.
6. El administrador cambia el estado a CERRADA con una observación.
7. En cada cambio el sistema guarda fecha, usuario y observación en el historial, y notifica al estudiante.

**Flujos alternos**

- 1a. No se escribe el motivo: el sistema muestra «La asignación requiere una observación o motivo».
- 1b. Se intenta asignar a un usuario inactivo o que no es funcionario: el sistema rechaza la asignación.
- 4a. Quien cambia el estado es un funcionario que no es el responsable: el sistema muestra «Solo el funcionario responsable puede cambiar esta solicitud».
- 4b. Se intenta una transición no permitida, como pasar de ASIGNADA a RESUELTA: el sistema muestra «Transición no permitida».
- 5a. La solución está vacía: el sistema muestra «Para marcar la solicitud como RESUELTA debe registrar la solución».
- 5b. La observación está vacía: el sistema muestra «Todo cambio de estado requiere una observación o motivo».
- 6a. Una solicitud RESUELTA también puede volver a EN_PROCESO.
- 6b. Una solicitud CERRADA solo puede reabrirse (REABIERTA) por el administrador; cualquier otro cambio se rechaza.
- 1c. Una solicitud REGISTRADA puede ser rechazada por el administrador (RECHAZADA, estado final).

**Postcondiciones:** la solicitud queda en el estado alcanzado, con historial y notificaciones de cada paso.

## CU03. Consultar reportes y estadísticas

| Elemento | Descripción |
|---|---|
| Actores | Supervisor (también puede el Administrador) |
| Requisito | RF11 |
| Precondición | El usuario inició sesión como supervisor o administrador |
| Disparador | El usuario elige «Reportes» |

**Flujo principal**

1. El sistema muestra la página de reportes con el agrupamiento por estado.
2. El usuario elige cómo agrupar: estado, prioridad, categoría, responsable o periodo (mes).
3. El usuario pulsa «Consultar».
4. El sistema muestra una tabla con cada grupo, la cantidad de solicitudes, el porcentaje y el total.

**Flujos alternos**

- 1a. Un usuario sin rol de supervisor ni administrador intenta entrar: el sistema le niega el acceso.
- 4a. No hay solicitudes registradas: el sistema muestra «Aún no hay solicitudes registradas».

**Limitación actual:** el reporte no permite filtrar por rango de fechas ni muestra el tiempo de respuesta.

**Postcondiciones:** ninguna. El caso de uso solo consulta información.