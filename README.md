# SIGESU — Sistema de Gestión de Servicios y Solicitudes Universitarias

Aplicación web en **Python + Flask + MySQL** (HTML, CSS y Bootstrap en las vistas) para registrar,
asignar, atender y consultar solicitudes universitarias, según la *Guía de desarrollo del proyecto
de Ingeniería de Software*.

## Estructura

```
SIGESU/
├── run.py                  # punto de entrada (python run.py)
├── config.py               # configuración (lee .env)
├── schema.sql              # esquema MySQL + datos iniciales (roles y categorías)
├── requirements.txt
├── .env.example            # plantilla de variables de entorno
├── app/
│   ├── __init__.py         # fábrica create_app() y comando crear-admin
│   ├── db.py               # conexión MySQL por petición
│   ├── modelos.py          # clases: Usuario, Categoria, Solicitud, HistorialEstado, Notificacion
│   ├── dominio/estados.py  # reglas de negocio del ciclo de vida (sin base de datos)
│   ├── repositorios.py     # acceso a datos (patrón Repository, SQL parametrizado)
│   ├── servicios.py        # casos de uso y transacciones
│   ├── web.py              # sesión, control de acceso por rol, mensajes flash
│   ├── rutas/              # blueprints: auth, inicio, solicitudes, admin, reportes
│   ├── templates/          # vistas Jinja2 + Bootstrap
│   └── static/
└── tests/                  # pruebas de reglas de negocio y de la aplicación
```

Clases principales del modelo OO: `Rol` (enum), `Usuario`, `Categoria`, `Solicitud`,
`HistorialEstado`, `Notificacion`. Patrones de diseño usados: **Repository** (`repositorios.py`),
**Service Layer** (`servicios.py`). Las transiciones del ciclo de vida se implementan con una tabla de reglas en `dominio/estados.py`.

## Ciclo de vida de una solicitud

```
REGISTRADA → ASIGNADA → EN_PROCESO → RESUELTA → CERRADA → REABIERTA → EN_PROCESO …
     └──→ RECHAZADA (final)
```

| Acción | Quién puede hacerla |
|---|---|
| Registrar solicitud | Estudiante |
| Asignar o reasignar responsable | Administrador |
| Rechazar (desde REGISTRADA) | Administrador |
| Pasar a EN_PROCESO / RESUELTA | Funcionario responsable |
| Cerrar | Administrador |
| Reabrir (desde CERRADA) | Administrador |

Todo cambio guarda fecha, usuario y observación. RESUELTA exige una solución. Una solicitud CERRADA
no se modifica salvo reapertura autorizada.

## Puesta en marcha

Requisitos: Python 3.10 o superior y MySQL 8.

**1. Crear la base de datos** (MySQL Workbench o consola):

```bash
mysql -u root -p < schema.sql
```

Crear un usuario para la aplicación:

```sql
CREATE USER 'sigesu_app'@'localhost' IDENTIFIED BY 'una-clave-segura';
GRANT ALL PRIVILEGES ON sigesu.* TO 'sigesu_app'@'localhost';
FLUSH PRIVILEGES;
```

**2. Entorno virtual e instalación:**

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**3. Configuración:** copie `.env.example` a `.env` y ajuste los valores (clave secreta, usuario y
contraseña de MySQL).

**4. Crear el primer administrador** (no existe ningún usuario por defecto):

```bash
flask --app run crear-admin
```

**5. Ejecutar:**

```bash
python run.py
```

Abra http://127.0.0.1:5000 e inicie sesión con el administrador. Desde **Usuarios** cree a los
estudiantes, funcionarios y supervisores; desde **Categorías** revise las categorías iniciales.

## Pruebas

```bash
pytest
```

Las pruebas de reglas de negocio no necesitan MySQL. Las pruebas de flujos completos con base de
datos (registro, asignación, cambios de estado) se ejecutan con `SIGESU_TEST_MYSQL=1` (en PowerShell: `$env:SIGESU_TEST_MYSQL="1"`) y `python -m pytest -v`. Guarda la salida como evidencia en `docs/04_pruebas/evidencias/`.

## Notas de diseño

- Las contraseñas se guardan con hash (`werkzeug.security`), nunca en texto plano.
- Todas las consultas usan parámetros (`%s`); los campos de reporte se validan con una lista blanca.
- Los reportes se agrupan por estado, prioridad, categoría, responsable y periodo (mes).
- Las notificaciones son internas. El correo electrónico no está implementado (opcional según la guía).


