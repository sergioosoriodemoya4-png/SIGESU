# Especificación de requisitos: SIGESU

## 1. Requisitos funcionales

| Código | Requisito | Estado en el sistema |
|---|---|---|
| RF01 | Permitir inicio de sesión y controlar el acceso según el rol | Implementado y probado |
| RF02 | Permitir al administrador gestionar usuarios y roles | Parcial: crea usuarios, cambia el rol y los activa o desactiva. No permite editar nombre ni correo |
| RF03 | Permitir gestionar las categorías de solicitudes | Parcial: crea categorías y las activa o desactiva. No permite editar nombre ni descripción |
| RF04 | Permitir a un estudiante registrar una solicitud | Implementado y probado |
| RF05 | Permitir al estudiante consultar sus solicitudes y estados | Implementado y probado |
| RF06 | Permitir al funcionario consultar las solicitudes asignadas | Implementado |
| RF07 | Permitir actualizar el estado respetando las reglas de negocio | Implementado y probado |
| RF08 | Permitir registrar observaciones y la solución aplicada | Parcial: la solución y la observación se registran al cambiar de estado, pero no hay una observación independiente del cambio de estado |
| RF09 | Conservar y consultar el historial de cambios | Implementado y probado |
| RF10 | Generar notificaciones internas ante eventos relevantes | Implementado |
| RF11 | Generar reportes y estadísticas para el supervisor | Parcial: reportes por estado, categoría, prioridad, responsable y mes. Falta filtro por rango de fechas y tiempo de respuesta |

Las mejoras pendientes de los requisitos parciales están registradas en `docs/01_inicio_planificacion/riesgos.md` y se resolverán o se documentarán como límite del alcance.

## 2. Requisitos no funcionales

| Atributo | Requisito | Cómo se atiende |
|---|---|---|
| Seguridad | Contraseñas y permisos gestionados de forma segura | Contraseñas con hash, consultas SQL con parámetros, control de rol en rutas y servicios. Pendiente: protección CSRF y clave secreta obligatoria |
| Usabilidad | Interfaces comprensibles y tareas frecuentes sencillas | Interfaz en español con Bootstrap. Aún no se han hecho pruebas con usuarios |
| Integridad | Información relacionada consistente | Claves foráneas en la base de datos y transacciones en los servicios. Pendiente: evitar solicitudes abiertas asignadas a usuarios desactivados |
| Disponibilidad | Servicio accesible en los periodos definidos | Los periodos deben definirlos los integrantes del equipo |
| Mantenibilidad | Arquitectura y código que faciliten modificaciones | Capas separadas: rutas, servicios, repositorios y dominio |
| Rendimiento | Consultas habituales en tiempos razonables | Sin mediciones realizadas todavía |

## 3. Datos de una solicitud

Código, fecha de registro, solicitante, categoría, descripción, prioridad, responsable asignado, estado actual y observaciones. Cada cambio de estado conserva fecha, usuario y observación o motivo en el historial.

## 4. Reglas de negocio

| Código | Regla |
|---|---|
| RN01 | Una solicitud solo puede ser registrada por un usuario autenticado |
| RN02 | Toda solicitud está asociada a una categoría |
| RN03 | El estado inicial es REGISTRADA |
| RN04 | Solo el administrador asigna o reasigna responsables |
| RN05 | Para marcar una solicitud como RESUELTA debe registrarse una solución |
| RN06 | Una solicitud CERRADA no puede modificarse, salvo mediante una reapertura autorizada |
| RN07 | Cada cambio de estado guarda fecha, usuario responsable y observación o motivo |
| RN08 | El estudiante solo puede consultar sus propias solicitudes |
| RN09 | El sistema valida los datos obligatorios y rechaza transiciones de estado no permitidas |

## 5. Ciclo de vida y permisos

REGISTRADA → ASIGNADA → EN_PROCESO → RESUELTA → CERRADA, con los estados adicionales RECHAZADA y REABIERTA.

| Acción | Quién puede hacerla |
|---|---|
| Registrar solicitud | Estudiante |
| Asignar o reasignar responsable | Administrador |
| Rechazar (desde REGISTRADA) | Administrador |
| Pasar a EN_PROCESO o RESUELTA | Funcionario responsable |
| Cerrar | Administrador |
| Reabrir (desde CERRADA) | Administrador |

## 6. Restricciones

- Aplicación web con base de datos relacional MySQL.
- Al menos cuatro roles: administrador, estudiante, funcionario y supervisor.
- Las notificaciones son internas; el correo electrónico no está implementado.
- El proyecto se ejecuta en un equipo local, no está pensado para producción.