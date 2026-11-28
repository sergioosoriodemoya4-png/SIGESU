# Historias de usuario: SIGESU

Formato: «Como [rol], quiero [acción], para [beneficio]». Cada historia se relaciona con un requisito funcional (RF) de `especificacion_requisitos.md`.

## HU01. Iniciar sesión (RF01)

**Como** usuario del sistema, **quiero** iniciar sesión con mi correo y contraseña, **para** acceder solo a las opciones de mi rol.

Criterios de aceptación:
- Con credenciales correctas se muestra el panel de mi rol.
- Con credenciales incorrectas se muestra un mensaje de error y no se entra.
- Un usuario desactivado no puede iniciar sesión.
- Si intento abrir una página que mi rol no permite, el sistema la rechaza.

## HU02. Gestionar usuarios y roles (RF02)

**Como** administrador, **quiero** crear usuarios, asignarles un rol y activarlos o desactivarlos, **para** controlar quién usa el sistema.

Criterios de aceptación:
- Puedo crear un usuario con nombre, correo, contraseña de mínimo 8 caracteres y rol.
- Puedo cambiar el rol de un usuario.
- Puedo activar o desactivar una cuenta.
- Limitación actual: no se pueden editar el nombre ni el correo de un usuario ya creado.

## HU03. Gestionar categorías (RF03)

**Como** administrador, **quiero** crear categorías de solicitud y activarlas o desactivarlas, **para** mantener organizados los tipos de servicio.

Criterios de aceptación:
- Puedo crear una categoría con nombre y descripción.
- Puedo activar o desactivar una categoría.
- Limitación actual: no se puede editar el nombre ni la descripción de una categoría ya creada.

## HU04. Registrar una solicitud (RF04)

**Como** estudiante, **quiero** registrar una solicitud con categoría, prioridad y descripción, **para** que la institución la atienda.

Criterios de aceptación:
- La solicitud recibe un código con numeración consecutiva, por ejemplo SOL-000004.
- Queda en estado REGISTRADA con mi nombre como solicitante y la fecha de registro.
- No se puede registrar sin categoría ni descripción.

## HU05. Consultar mis solicitudes (RF05)

**Como** estudiante, **quiero** ver mis solicitudes y su estado, **para** saber cómo avanza cada una sin preguntar por otros canales.

Criterios de aceptación:
- Solo veo las solicitudes que yo registré.
- Si intento abrir la solicitud de otro estudiante, el sistema me lo niega.

## HU06. Consultar solicitudes asignadas (RF06)

**Como** funcionario, **quiero** ver las solicitudes que me asignaron, **para** organizar mi trabajo.

Criterios de aceptación:
- Mi lista muestra solo las solicitudes en las que soy el responsable.

## HU07. Asignar un responsable (RF07)

**Como** administrador, **quiero** asignar o reasignar una solicitud a un funcionario, **para** que alguien se haga cargo de ella.

Criterios de aceptación:
- Elijo un funcionario activo y escribo el motivo de la asignación.
- La solicitud pasa a ASIGNADA y el funcionario aparece como responsable.
- Se genera una notificación y queda un registro en el historial.

## HU08. Actualizar el estado (RF07)

**Como** funcionario, **quiero** cambiar el estado de mi solicitud, **para** reflejar cómo avanza su atención.

Criterios de aceptación:
- Solo se ofrecen las transiciones permitidas por el ciclo de vida; no se puede saltar de ASIGNADA a RESUELTA.
- Cada cambio guarda fecha, usuario y observación.
- Una solicitud CERRADA no admite cambios, salvo una reapertura hecha por el administrador.

## HU09. Registrar la solución (RF08)

**Como** funcionario, **quiero** registrar la solución aplicada al resolver una solicitud, **para** dejar constancia de cómo se atendió.

Criterios de aceptación:
- No se puede marcar una solicitud como RESUELTA sin escribir la solución.
- La solución aparece en el detalle de la solicitud.
- Limitación actual: no se puede dejar una observación de avance sin cambiar el estado.

## HU10. Consultar el historial (RF09)

**Como** usuario con acceso a una solicitud, **quiero** ver su historial de cambios, **para** conocer qué pasó, cuándo y quién lo hizo.

Criterios de aceptación:
- El historial muestra cada cambio con estado anterior, estado nuevo, fecha, usuario y observación.

## HU11. Recibir notificaciones (RF10)

**Como** usuario, **quiero** recibir avisos internos sobre las solicitudes que me involucran, **para** enterarme sin tener que revisarlas constantemente.

Criterios de aceptación:
- Al registrarse una solicitud, los administradores activos reciben un aviso.
- Al asignarse una solicitud, el funcionario responsable y el estudiante solicitante reciben un aviso.
- Al cambiar el estado, el estudiante recibe un aviso y también el responsable, si no fue quien hizo el cambio.
- Las notificaciones aparecen en una lista dentro del sistema y cada aviso indica a qué solicitud corresponde.

## HU12. Consultar reportes (RF11)

**Como** supervisor, **quiero** ver reportes por estado, categoría, prioridad, responsable y mes, **para** medir cómo se atienden las solicitudes.

Criterios de aceptación:
- Puedo elegir la agrupación del reporte.
- Limitación actual: no se puede filtrar por un rango de fechas ni se muestra el tiempo de respuesta.