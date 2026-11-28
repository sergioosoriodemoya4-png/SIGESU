# Patrones de diseño

## 1. Repository

**Dónde:** `app/repositorios.py` (`UsuarioRepositorio`, `CategoriaRepositorio`, `SolicitudRepositorio`, `HistorialRepositorio`, `NotificacionRepositorio`).

**Qué resuelve:** el resto del sistema no escribe SQL. Pide cosas como `buscar_por_correo` o `listar_para(usuario)` y recibe objetos del modelo.

**Justificación:**
- Toda la SQL queda en un lugar, parametrizada, lo que reduce el riesgo de inyección SQL.
- Si cambia una consulta o una tabla, se modifica un archivo y no cada caso de uso.
- Los servicios se pueden entender sin leer SQL.

**Colaboración:** `SigesuServicio` crea un repositorio por entidad con la misma conexión, de modo que todos participan en la misma transacción.

## 2. Service Layer (capa de servicios)

**Dónde:** `app/servicios.py` (`SigesuServicio`).

**Qué resuelve:** cada caso de uso (`registrar`, `asignar`, `cambiar_estado`, `reporte`) es una operación del servicio. Allí se valida el rol, se aplican las reglas de negocio, se escribe en varias tablas dentro de una transacción y se generan las notificaciones.

**Justificación:**
- Las rutas quedan finas: reciben el formulario, llaman al servicio y muestran el resultado.
- Una operación que toca solicitud, historial y notificaciones es atómica: o se guarda todo o se revierte (`_transaccion`).
- Las reglas viven en un solo lugar, sin depender de cómo se presenta la información.

## 3. Application Factory (complementario)

**Dónde:** `create_app()` en `app/__init__.py`.

**Qué resuelve:** crea la aplicación con la configuración que se le indique. Las pruebas usan `ConfigPruebas` sin tocar la configuración normal.

## Nota sobre el patrón State

El README original menciona el patrón State. En el código, el ciclo de vida se implementa con una **tabla de transiciones** y funciones de validación en `app/dominio/estados.py`, no con clases de estado. Es una solución más simple y suficiente para siete estados; por eso no se presenta aquí como patrón de diseño.
