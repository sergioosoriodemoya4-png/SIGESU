"""Acceso a datos (patrón Repository) con SQL parametrizado sobre MySQL."""
import uuid

from app.dominio import Estado, Rol
from app.modelos import Categoria, HistorialEstado, Notificacion, Solicitud, Usuario


class _Repositorio:
    def __init__(self, db):
        self.db = db

    def _consultar(self, sql, params=()):
        with self.db.cursor() as cur:
            cur.execute(sql, params)
            return cur.fetchall()

    def _uno(self, sql, params=()):
        with self.db.cursor() as cur:
            cur.execute(sql, params)
            return cur.fetchone()

    def _ejecutar(self, sql, params=()):
        with self.db.cursor() as cur:
            cur.execute(sql, params)
            return cur.lastrowid


class UsuarioRepositorio(_Repositorio):
    _SELECT = """
        SELECT u.id, u.nombre, u.correo, u.password_hash, r.nombre AS rol, u.activo
        FROM usuarios u JOIN roles r ON r.id = u.rol_id
    """

    def _a_usuario(self, fila):
        if not fila:
            return None
        return Usuario(
            id=fila["id"], nombre=fila["nombre"], correo=fila["correo"],
            password_hash=fila["password_hash"], rol=Rol(fila["rol"]), activo=bool(fila["activo"]),
        )

    def buscar_por_id(self, usuario_id):
        return self._a_usuario(self._uno(self._SELECT + " WHERE u.id = %s", (usuario_id,)))

    def buscar_por_correo(self, correo):
        return self._a_usuario(self._uno(self._SELECT + " WHERE u.correo = %s", (correo,)))

    def listar(self):
        return [self._a_usuario(f) for f in self._consultar(self._SELECT + " ORDER BY u.nombre")]

    def listar_activos_por_rol(self, rol):
        filas = self._consultar(self._SELECT + " WHERE r.nombre = %s AND u.activo = 1", (rol.value,))
        return [self._a_usuario(f) for f in filas]

    def crear(self, nombre, correo, password_hash, rol):
        return self._ejecutar(
            """INSERT INTO usuarios (nombre, correo, password_hash, rol_id)
               VALUES (%s, %s, %s, (SELECT id FROM roles WHERE nombre = %s))""",
            (nombre, correo, password_hash, rol.value),
        )

    def cambiar_rol(self, usuario_id, rol):
        self._ejecutar(
            "UPDATE usuarios SET rol_id = (SELECT id FROM roles WHERE nombre = %s) WHERE id = %s",
            (rol.value, usuario_id),
        )

    def cambiar_activo(self, usuario_id, activo):
        self._ejecutar("UPDATE usuarios SET activo = %s WHERE id = %s", (int(activo), usuario_id))


class CategoriaRepositorio(_Repositorio):
    def _a_categoria(self, f):
        return Categoria(id=f["id"], nombre=f["nombre"], descripcion=f["descripcion"] or "", activa=bool(f["activa"]))

    def listar(self, solo_activas=False):
        sql = "SELECT id, nombre, descripcion, activa FROM categorias"
        if solo_activas:
            sql += " WHERE activa = 1"
        return [self._a_categoria(f) for f in self._consultar(sql + " ORDER BY nombre")]

    def buscar_por_id(self, categoria_id):
        fila = self._uno("SELECT id, nombre, descripcion, activa FROM categorias WHERE id = %s", (categoria_id,))
        return self._a_categoria(fila) if fila else None

    def crear(self, nombre, descripcion):
        return self._ejecutar("INSERT INTO categorias (nombre, descripcion) VALUES (%s, %s)", (nombre, descripcion))

    def cambiar_activa(self, categoria_id, activa):
        self._ejecutar("UPDATE categorias SET activa = %s WHERE id = %s", (int(activa), categoria_id))


class SolicitudRepositorio(_Repositorio):
    _SELECT = """
        SELECT s.id, s.codigo, s.fecha_registro, s.solicitante_id, s.categoria_id, s.descripcion,
               s.prioridad, s.responsable_id, s.estado, s.solucion,
               u.nombre AS solicitante_nombre, c.nombre AS categoria_nombre,
               r.nombre AS responsable_nombre
        FROM solicitudes s
        JOIN usuarios u ON u.id = s.solicitante_id
        JOIN categorias c ON c.id = s.categoria_id
        LEFT JOIN usuarios r ON r.id = s.responsable_id
    """

    # Solo estas columnas pueden usarse para agrupar en reportes (evita inyección SQL).
    CAMPOS_REPORTE = {
        "estado": "s.estado",
        "prioridad": "s.prioridad",
        "categoria": "c.nombre",
        "responsable": "COALESCE(r.nombre, 'Sin asignar')",
        "periodo": "DATE_FORMAT(s.fecha_registro, '%%Y-%%m')",
    }

    def _a_solicitud(self, f):
        if not f:
            return None
        return Solicitud(
            id=f["id"], codigo=f["codigo"], solicitante_id=f["solicitante_id"],
            categoria_id=f["categoria_id"], descripcion=f["descripcion"], prioridad=f["prioridad"],
            estado=Estado(f["estado"]), responsable_id=f["responsable_id"], solucion=f["solucion"],
            fecha_registro=f["fecha_registro"], solicitante_nombre=f["solicitante_nombre"],
            categoria_nombre=f["categoria_nombre"], responsable_nombre=f["responsable_nombre"] or "",
        )

    def insertar(self, solicitante_id, categoria_id, descripcion, prioridad):
        # Código temporal único (la columna es UNIQUE); el definitivo se asigna con el id.
        codigo_temporal = f"TMP-{uuid.uuid4().hex[:16]}"
        return self._ejecutar(
            """INSERT INTO solicitudes (codigo, solicitante_id, categoria_id, descripcion, prioridad)
               VALUES (%s, %s, %s, %s, %s)""",
            (codigo_temporal, solicitante_id, categoria_id, descripcion, prioridad),
        )

    def asignar_codigo(self, solicitud_id, codigo):
        self._ejecutar("UPDATE solicitudes SET codigo = %s WHERE id = %s", (codigo, solicitud_id))

    def buscar_por_id(self, solicitud_id):
        return self._a_solicitud(self._uno(self._SELECT + " WHERE s.id = %s", (solicitud_id,)))

    def listar_para(self, usuario):
        """Cada rol ve solo lo que le corresponde según las reglas de acceso."""
        if usuario.tiene_rol(Rol.ESTUDIANTE):
            filas = self._consultar(self._SELECT + " WHERE s.solicitante_id = %s ORDER BY s.id DESC", (usuario.id,))
        elif usuario.tiene_rol(Rol.FUNCIONARIO):
            filas = self._consultar(self._SELECT + " WHERE s.responsable_id = %s ORDER BY s.id DESC", (usuario.id,))
        else:
            filas = self._consultar(self._SELECT + " ORDER BY s.id DESC")
        return [self._a_solicitud(f) for f in filas]

    def actualizar(self, solicitud):
        self._ejecutar(
            "UPDATE solicitudes SET estado = %s, responsable_id = %s, solucion = %s WHERE id = %s",
            (solicitud.estado.value, solicitud.responsable_id, solicitud.solucion, solicitud.id),
        )

    def contar_por(self, campo):
        expresion = self.CAMPOS_REPORTE[campo]  # campo validado por la whitelist
        filas = self._consultar(
            f"""SELECT {expresion} AS grupo, COUNT(*) AS total
                FROM solicitudes s
                JOIN categorias c ON c.id = s.categoria_id
                LEFT JOIN usuarios r ON r.id = s.responsable_id
                GROUP BY grupo ORDER BY total DESC"""
        )
        return [(f["grupo"], f["total"]) for f in filas]


class HistorialRepositorio(_Repositorio):
    def insertar(self, solicitud_id, estado_anterior, estado_nuevo, usuario_id, observacion):
        self._ejecutar(
            """INSERT INTO historial_estados
               (solicitud_id, estado_anterior, estado_nuevo, usuario_id, observacion)
               VALUES (%s, %s, %s, %s, %s)""",
            (solicitud_id, estado_anterior, estado_nuevo, usuario_id, observacion),
        )

    def listar_de(self, solicitud_id):
        filas = self._consultar(
            """SELECT h.id, h.solicitud_id, h.estado_anterior, h.estado_nuevo, h.usuario_id,
                      h.observacion, h.fecha, u.nombre AS usuario_nombre
               FROM historial_estados h JOIN usuarios u ON u.id = h.usuario_id
               WHERE h.solicitud_id = %s ORDER BY h.fecha, h.id""",
            (solicitud_id,),
        )
        return [
            HistorialEstado(
                id=f["id"], solicitud_id=f["solicitud_id"], estado_anterior=f["estado_anterior"],
                estado_nuevo=f["estado_nuevo"], usuario_id=f["usuario_id"], observacion=f["observacion"],
                fecha=f["fecha"], usuario_nombre=f["usuario_nombre"],
            )
            for f in filas
        ]


class NotificacionRepositorio(_Repositorio):
    def crear(self, usuario_id, mensaje, solicitud_id=None):
        self._ejecutar(
            "INSERT INTO notificaciones (usuario_id, solicitud_id, mensaje) VALUES (%s, %s, %s)",
            (usuario_id, solicitud_id, mensaje[:255]),
        )

    def listar_de(self, usuario_id, limite=50):
        filas = self._consultar(
            """SELECT id, usuario_id, solicitud_id, mensaje, leida, fecha
               FROM notificaciones WHERE usuario_id = %s ORDER BY fecha DESC, id DESC LIMIT %s""",
            (usuario_id, limite),
        )
        return [
            Notificacion(id=f["id"], usuario_id=f["usuario_id"], solicitud_id=f["solicitud_id"],
                         mensaje=f["mensaje"], leida=bool(f["leida"]), fecha=f["fecha"])
            for f in filas
        ]

    def contar_no_leidas(self, usuario_id):
        fila = self._uno("SELECT COUNT(*) AS total FROM notificaciones WHERE usuario_id = %s AND leida = 0", (usuario_id,))
        return fila["total"]

    def marcar_leida(self, notificacion_id, usuario_id):
        self._ejecutar(
            "UPDATE notificaciones SET leida = 1 WHERE id = %s AND usuario_id = %s",
            (notificacion_id, usuario_id),
        )
