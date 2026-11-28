# Responsabilidades y colaboraciones entre clases

## 1. Clases del modelo

| Clase | Responsabilidad | Colabora con |
|---|---|---|
| Usuario | Representar a una persona con un rol; guardar y verificar su contraseña con hash; indicar si tiene un rol | Rol, Solicitud, HistorialEstado, Notificacion |
| Categoria | Representar un tipo de solicitud y si está activa | Solicitud |
| Solicitud | Guardar los datos del caso; decidir si un usuario es su responsable y si puede verla | Usuario, Categoria, Estado, HistorialEstado, Notificacion |
| HistorialEstado | Conservar un cambio de estado con fecha, usuario y observación | Solicitud, Usuario |
| Notificacion | Representar un aviso interno para un usuario | Usuario, Solicitud |

## 2. Clases de comportamiento

| Clase o módulo | Responsabilidad | Colabora con |
|---|---|---|
| `SigesuServicio` | Ejecutar los casos de uso con validación de rol, reglas de negocio y transacciones | Repositorios, módulo de estados, modelos |
| Repositorios | Leer y escribir cada tabla con SQL parametrizado y devolver objetos del modelo | Conexión a MySQL, modelos |
| `dominio/estados.py` | Definir los estados, las transiciones permitidas, quién puede hacerlas y validar cada cambio | `SigesuServicio` |
| Rutas (blueprints) | Recibir la petición, exigir el rol y delegar en el servicio | `web.py`, `SigesuServicio`, plantillas |

## 3. Colaboración: registrar una solicitud

1. La ruta `solicitudes.nueva` exige el rol ESTUDIANTE y llama a `servicio.registrar`.
2. `registrar` valida la descripción, la prioridad y que la categoría esté activa.
3. `SolicitudRepositorio` inserta la solicitud y le asigna el código.
4. `HistorialRepositorio` guarda el primer movimiento.
5. `NotificacionRepositorio` crea un aviso para cada administrador activo.
6. El servicio confirma la transacción y la ruta muestra el detalle.

## 4. Colaboración: cambiar el estado

1. La ruta `solicitudes.estado` exige el rol ADMINISTRADOR o FUNCIONARIO y llama a `servicio.cambiar_estado`.
2. El servicio comprueba que el usuario puede ver la solicitud.
3. `validar_cambio_estado` revisa la transición, el rol, que el funcionario sea el responsable, la observación y la solución cuando es RESUELTA.
4. Si es válido, se actualiza la solicitud, se guarda el historial y se notifica al solicitante y al responsable.
5. Si no, se lanza `ReglaNegocioError` y no se guarda nada.
