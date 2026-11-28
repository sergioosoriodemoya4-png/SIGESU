# Diseño de la base de datos relacional

Script: `schema.sql` (MySQL 8, motor InnoDB, juego de caracteres utf8mb4). Diagrama: `docs/02_analisis/diagramas/er.md`.

## 1. Decisiones de diseño

- **Roles en tabla propia:** permite agregar roles sin cambiar la estructura de usuarios.
- **Historial en tabla aparte:** una solicitud tiene muchos movimientos; guardarlos en la misma fila no permitiría conservarlos todos.
- **Claves foráneas en todas las relaciones:** la base rechaza, por ejemplo, una solicitud con una categoría que no existe (integridad).
- **Estado y prioridad como `ENUM`:** la base solo acepta los valores válidos.
- **Índices** en estado, solicitante, responsable y en el historial por solicitud, que son las búsquedas más frecuentes.
- **Desactivar en lugar de borrar:** usuarios y categorías tienen un campo `activo` o `activa` para conservar el historial.

## 2. Diccionario de datos

### roles

| Columna | Tipo | Restricciones | Descripción |
|---|---|---|---|
| id | INT | PK, autoincremental | Identificador |
| nombre | VARCHAR(30) | NOT NULL, UNIQUE | ADMINISTRADOR, ESTUDIANTE, FUNCIONARIO o SUPERVISOR |

### usuarios

| Columna | Tipo | Restricciones | Descripción |
|---|---|---|---|
| id | INT | PK, autoincremental | Identificador |
| nombre | VARCHAR(100) | NOT NULL | Nombre completo |
| correo | VARCHAR(120) | NOT NULL, UNIQUE | Correo usado para iniciar sesión |
| password_hash | VARCHAR(255) | NOT NULL | Hash de la contraseña |
| rol_id | INT | NOT NULL, FK a roles | Rol del usuario |
| activo | TINYINT(1) | NOT NULL, por defecto 1 | Si la cuenta puede iniciar sesión |
| creado_en | DATETIME | NOT NULL, por defecto la fecha actual | Fecha de creación |

### categorias

| Columna | Tipo | Restricciones | Descripción |
|---|---|---|---|
| id | INT | PK, autoincremental | Identificador |
| nombre | VARCHAR(80) | NOT NULL, UNIQUE | Nombre de la categoría |
| descripcion | VARCHAR(255) | Opcional | Explicación del tipo de solicitud |
| activa | TINYINT(1) | NOT NULL, por defecto 1 | Si se puede elegir al registrar |

### solicitudes

| Columna | Tipo | Restricciones | Descripción |
|---|---|---|---|
| id | INT | PK, autoincremental | Identificador |
| codigo | VARCHAR(20) | NOT NULL, UNIQUE | Código visible, por ejemplo SOL-000004 |
| fecha_registro | DATETIME | NOT NULL, por defecto la fecha actual | Cuándo se registró |
| solicitante_id | INT | NOT NULL, FK a usuarios | Estudiante que la registró |
| categoria_id | INT | NOT NULL, FK a categorias | Categoría |
| descripcion | TEXT | NOT NULL | Detalle de la solicitud |
| prioridad | ENUM | NOT NULL, por defecto MEDIA | BAJA, MEDIA, ALTA o URGENTE |
| responsable_id | INT | Opcional, FK a usuarios | Funcionario asignado |
| estado | ENUM | NOT NULL, por defecto REGISTRADA | REGISTRADA, ASIGNADA, EN_PROCESO, RESUELTA, CERRADA, RECHAZADA o REABIERTA |
| solucion | TEXT | Opcional | Solución aplicada |
| actualizado_en | DATETIME | NOT NULL, se actualiza sola | Última modificación |

### historial_estados

| Columna | Tipo | Restricciones | Descripción |
|---|---|---|---|
| id | INT | PK, autoincremental | Identificador |
| solicitud_id | INT | NOT NULL, FK a solicitudes | Solicitud afectada |
| estado_anterior | VARCHAR(20) | Opcional | Estado de origen (vacío en el registro) |
| estado_nuevo | VARCHAR(20) | NOT NULL | Estado de destino |
| usuario_id | INT | NOT NULL, FK a usuarios | Quién hizo el cambio |
| observacion | TEXT | NOT NULL | Observación o motivo |
| fecha | DATETIME | NOT NULL, por defecto la fecha actual | Cuándo ocurrió |

### notificaciones

| Columna | Tipo | Restricciones | Descripción |
|---|---|---|---|
| id | INT | PK, autoincremental | Identificador |
| usuario_id | INT | NOT NULL, FK a usuarios | Quién recibe el aviso |
| solicitud_id | INT | Opcional, FK a solicitudes | Solicitud relacionada |
| mensaje | VARCHAR(255) | NOT NULL | Texto del aviso |
| leida | TINYINT(1) | NOT NULL, por defecto 0 | Si ya se leyó |
| fecha | DATETIME | NOT NULL, por defecto la fecha actual | Cuándo se generó |

## 3. Datos iniciales

El script carga los cuatro roles y cinco categorías: Certificados, Matrícula, Biblioteca, Infraestructura y Soporte TI. No hay usuarios por defecto; el primer administrador se crea con `flask --app run crear-admin`.
