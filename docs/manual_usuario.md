# Manual de instalación y uso: SIGESU

## 1. Requisitos

- Windows 11 (también funciona en otros sistemas).
- Python 3.10 o superior.
- MySQL 8.
- Git (para clonar el repositorio).

## 2. Instalación

**1. Obtener el proyecto**

```powershell
git clone https://github.com/sergioosoriodemoya4-png/SIGESU.git
cd SIGESU
```

**2. Crear la base de datos.** En MySQL Workbench, abre `schema.sql` y ejecútalo, o desde la consola:

```powershell
mysql -u root -p < schema.sql
```

Crea un usuario para la aplicación (ejecutar en MySQL):

```sql
CREATE USER 'sigesu_app'@'localhost' IDENTIFIED BY 'una-clave-segura';
GRANT ALL PRIVILEGES ON sigesu.* TO 'sigesu_app'@'localhost';
FLUSH PRIVILEGES;
```

**3. Entorno virtual e instalación de dependencias**

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Si PowerShell bloquea la activación, ejecuta antes `Set-ExecutionPolicy -Scope Process Bypass`.

**4. Configuración.** Copia `.env.example` a `.env` y completa los valores:

```powershell
copy .env.example .env
```

| Variable | Qué poner |
|---|---|
| SIGESU_SECRET_KEY | Una clave larga y aleatoria. No dejes la de ejemplo |
| MYSQL_USER y MYSQL_PASSWORD | El usuario y la clave creados en el paso 2 |
| MYSQL_HOST, MYSQL_PORT, MYSQL_DATABASE | `localhost`, `3306` y `sigesu` si no los cambiaste |

**5. Crear el primer administrador** (no hay usuarios por defecto):

```powershell
flask --app run crear-admin
```

**6. Ejecutar**

```powershell
python run.py
```

Abre http://127.0.0.1:5000 en el navegador. El modo de depuración está activo: úsalo solo en tu equipo, no en una red.

## 3. Ejecutar las pruebas

```powershell
$env:SIGESU_TEST_MYSQL="1"
python -m pytest -v
```

## 4. Uso por rol

### Administrador

- **Usuarios:** en el recuadro *Nuevo usuario* escribe nombre, correo, contraseña (mínimo 8 caracteres) y rol, y pulsa *Crear*. En la tabla puedes cambiar el rol y activar o desactivar cuentas.
- **Categorías:** crea categorías nuevas y actívalas o desactívalas.
- **Solicitudes:** abre una solicitud, elige un funcionario, escribe el motivo y pulsa *Guardar* para asignarla. También puedes rechazar, cerrar o reabrir desde *Cambiar estado*.
- **Reportes:** agrupa las solicitudes por estado, prioridad, categoría, responsable o mes.

### Estudiante

1. Entra y pulsa **Nueva solicitud**.
2. Elige la categoría y la prioridad y escribe la descripción.
3. Pulsa **Registrar**. Recibirás un código como SOL-000004.
4. En **Solicitudes** ves solo las tuyas, con su estado y su historial. En **Notificaciones** ves los avisos.

### Funcionario

1. En **Solicitudes** ves las que te asignaron.
2. Abre una y, en *Cambiar estado*, elige EN_PROCESO y escribe una observación.
3. Al terminar, elige RESUELTA, escribe la observación y la solución aplicada (obligatoria).

### Supervisor

- En **Reportes** elige cómo agrupar y pulsa *Consultar*. Ves la cantidad, el porcentaje y el total de cada grupo.
- En **Solicitudes** puede ver todas las solicitudes, sin modificarlas.

## 5. Ciclo de vida de una solicitud

REGISTRADA → ASIGNADA → EN_PROCESO → RESUELTA → CERRADA. Además existen RECHAZADA (desde REGISTRADA, final) y REABIERTA (desde CERRADA). Cada cambio guarda fecha, usuario y observación.

## 6. Problemas frecuentes

| Problema | Causa y solución |
|---|---|
| Error de autenticación al conectar con MySQL 8 | Falta el paquete `cryptography`: ejecuta `pip install -r requirements.txt` |
| `ModuleNotFoundError: No module named 'app'` al correr `pytest` | Usa `python -m pytest` en lugar de `pytest` |
| No puedo iniciar sesión | Revisa que no haya mayúsculas ni espacios sobrantes y que la cuenta esté activa |
| No aparece una categoría al registrar | La categoría está desactivada; el administrador debe activarla |
