"""Casos de uso de SIGESU: aplican las reglas de dominio y guardan en transacciones."""
from collections import Counter

from app.dominio import (
    ESTADOS_ASIGNABLES,
    TRANSICIONES,
    Estado,
    ReglaNegocioError,
    Rol,
    transicion_permitida,
    validar_asignacion,
    validar_cambio_estado,
    validar_prioridad,
)
from app.modelos import Usuario
from app.repositorios import (
    CategoriaRepositorio,
    HistorialRepositorio,
    NotificacionRepositorio,
    SolicitudRepositorio,
    UsuarioRepositorio,
)

MIN_PASSWORD = 8


class AccesoDenegadoError(Exception):
    """El usuario autenticado no tiene permiso para la operación."""


class NoEncontradoError(Exception):
    """El recurso solicitado no existe."""


def _requerido(texto, mensaje):
    if not texto or not str(texto).strip():
        raise ReglaNegocioError(mensaje)


def _enum(clase, valor, mensaje):
    try:
        return clase(valor)
    except ValueError:
        raise ReglaNegocioError(mensaje) from None


class SigesuServicio:
    def __init__(self, db):
        self.db = db
        self.usuarios = UsuarioRepositorio(db)
        self.categorias = CategoriaRepositorio(db)
        self.solicitudes = SolicitudRepositorio(db)
        self.historial = HistorialRepositorio(db)
        self.notificaciones = NotificacionRepositorio(db)

    # ---------- utilidades internas ----------

    def _transaccion(self, operacion):
        try:
            resultado = operacion()
            self.db.commit()
            return resultado
        except Exception:
            self.db.rollback()
            raise

    def _exigir(self, usuario, *roles):
        if not usuario.tiene_rol(*roles):
            raise AccesoDenegadoError("No tiene permiso para realizar esta operación")

    def _obtener_solicitud(self, solicitud_id):
        solicitud = self.solicitudes.buscar_por_id(solicitud_id)
        if solicitud is None:
            raise NoEncontradoError("La solicitud no existe")
        return solicitud

    def _notificar(self, usuario_id, mensaje, solicitud_id=None):
        self.notificaciones.crear(usuario_id, mensaje, solicitud_id)

    # ---------- autenticación ----------

    def autenticar(self, correo, password):
        usuario = self.usuarios.buscar_por_correo((correo or "").strip().lower())
        if usuario is None or not usuario.activo or not usuario.verificar_password(password or ""):
            return None
        return usuario

    # ---------- administración: usuarios y categorías ----------

    def listar_usuarios(self, admin):
        self._exigir(admin, Rol.ADMINISTRADOR)
        return self.usuarios.listar()

    def crear_usuario(self, admin, nombre, correo, password, rol):
        self._exigir(admin, Rol.ADMINISTRADOR)
        _requerido(nombre, "El nombre es obligatorio")
        _requerido(correo, "El correo es obligatorio")
        if len(password or "") < MIN_PASSWORD:
            raise ReglaNegocioError(f"La contraseña debe tener al menos {MIN_PASSWORD} caracteres")
        correo = correo.strip().lower()
        rol = _enum(Rol, rol, "El rol no es válido")
        if self.usuarios.buscar_por_correo(correo) is not None:
            raise ReglaNegocioError("Ya existe un usuario con ese correo")
        self._transaccion(
            lambda: self.usuarios.crear(nombre.strip(), correo, Usuario.generar_hash(password), rol)
        )

    def cambiar_rol(self, admin, usuario_id, rol):
        self._exigir(admin, Rol.ADMINISTRADOR)
        usuario = self.usuarios.buscar_por_id(usuario_id)
        if usuario is None:
            raise NoEncontradoError("El usuario no existe")
        rol = _enum(Rol, rol, "El rol no es válido")
        if usuario.id == admin.id and rol != Rol.ADMINISTRADOR:
            raise ReglaNegocioError("No puede quitarse a sí mismo el rol de administrador")
        self._transaccion(lambda: self.usuarios.cambiar_rol(usuario.id, rol))

    def alternar_activo_usuario(self, admin, usuario_id):
        self._exigir(admin, Rol.ADMINISTRADOR)
        usuario = self.usuarios.buscar_por_id(usuario_id)
        if usuario is None:
            raise NoEncontradoError("El usuario no existe")
        if usuario.id == admin.id:
            raise ReglaNegocioError("No puede desactivar su propia cuenta")
        self._transaccion(lambda: self.usuarios.cambiar_activo(usuario.id, not usuario.activo))

    def listar_categorias(self, usuario, solo_activas=False):
        return self.categorias.listar(solo_activas=solo_activas)

    def crear_categoria(self, admin, nombre, descripcion=""):
        self._exigir(admin, Rol.ADMINISTRADOR)
        _requerido(nombre, "El nombre de la categoría es obligatorio")
        self._transaccion(lambda: self.categorias.crear(nombre.strip(), (descripcion or "").strip()))

    def alternar_categoria(self, admin, categoria_id):
        self._exigir(admin, Rol.ADMINISTRADOR)
        categoria = self.categorias.buscar_por_id(categoria_id)
        if categoria is None:
            raise NoEncontradoError("La categoría no existe")
        self._transaccion(lambda: self.categorias.cambiar_activa(categoria.id, not categoria.activa))

    # ---------- solicitudes ----------

    def registrar(self, solicitante, categoria_id, descripcion, prioridad):
        """RF04: solo el estudiante registra solicitudes. Estado inicial: REGISTRADA."""
        self._exigir(solicitante, Rol.ESTUDIANTE)
        _requerido(descripcion, "La descripción es obligatoria")
        validar_prioridad(prioridad)
        categoria = self.categorias.buscar_por_id(categoria_id)
        if categoria is None or not categoria.activa:
            raise ReglaNegocioError("Debe seleccionar una categoría válida")

        def operacion():
            sid = self.solicitudes.insertar(solicitante.id, categoria.id, descripcion.strip(), prioridad)
            codigo = f"SOL-{sid:06d}"
            self.solicitudes.asignar_codigo(sid, codigo)
            self.historial.insertar(sid, None, Estado.REGISTRADA.value, solicitante.id, "Solicitud registrada")
            for admin in self.usuarios.listar_activos_por_rol(Rol.ADMINISTRADOR):
                self._notificar(admin.id, f"Nueva solicitud {codigo} ({categoria.nombre}, {prioridad})", sid)
            return sid

        sid = self._transaccion(operacion)
        return self._obtener_solicitud(sid)

    def asignar(self, admin, solicitud_id, responsable_id, observacion):
        """RF07 / reglas: solo el administrador asigna o reasigna responsables."""
        self._exigir(admin, Rol.ADMINISTRADOR)
        solicitud = self._obtener_solicitud(solicitud_id)
        responsable = self.usuarios.buscar_por_id(responsable_id)
        if responsable is None or not responsable.activo:
            raise ReglaNegocioError("El responsable seleccionado no existe o está inactivo")
        validar_asignacion(solicitud.estado, admin.rol, responsable.rol)
        _requerido(observacion, "La asignación requiere una observación o motivo")

        anterior = solicitud.estado
        nuevo = Estado.ASIGNADA if anterior == Estado.REGISTRADA else anterior
        solicitud.responsable_id = responsable.id
        solicitud.estado = nuevo

        def operacion():
            self.solicitudes.actualizar(solicitud)
            self.historial.insertar(
                solicitud.id, anterior.value, nuevo.value, admin.id,
                f"{observacion.strip()} (responsable: {responsable.nombre})",
            )
            self._notificar(responsable.id, f"Se le asignó la solicitud {solicitud.codigo}", solicitud.id)
            self._notificar(
                solicitud.solicitante_id,
                f"Su solicitud {solicitud.codigo} fue asignada a {responsable.nombre}",
                solicitud.id,
            )

        self._transaccion(operacion)

    def cambiar_estado(self, usuario, solicitud_id, nuevo_estado, observacion, solucion=None):
        """RF07 y RF08: cambia el estado respetando las reglas de negocio y guarda el historial."""
        self._exigir(usuario, Rol.ADMINISTRADOR, Rol.FUNCIONARIO)
        solicitud = self._obtener_solicitud(solicitud_id)
        if not solicitud.puede_ver(usuario):
            raise AccesoDenegadoError("Esta solicitud no está asignada a usted")
        nuevo = _enum(Estado, nuevo_estado, "El estado no es válido")
        if nuevo == Estado.ASIGNADA:
            raise ReglaNegocioError("Para asignar un responsable use la opción de asignación")
        validar_cambio_estado(
            solicitud.estado, nuevo, usuario.rol, solicitud.es_responsable(usuario), observacion, solucion
        )

        anterior = solicitud.estado
        solicitud.estado = nuevo
        if solucion and solucion.strip():
            solicitud.solucion = solucion.strip()

        def operacion():
            self.solicitudes.actualizar(solicitud)
            self.historial.insertar(solicitud.id, anterior.value, nuevo.value, usuario.id, observacion.strip())
            self._notificar(
                solicitud.solicitante_id,
                f"Su solicitud {solicitud.codigo} cambió a estado {nuevo.value}",
                solicitud.id,
            )
            if solicitud.responsable_id and solicitud.responsable_id != usuario.id:
                self._notificar(
                    solicitud.responsable_id,
                    f"La solicitud {solicitud.codigo} cambió a estado {nuevo.value}",
                    solicitud.id,
                )

        self._transaccion(operacion)

    def listar_solicitudes(self, usuario):
        return self.solicitudes.listar_para(usuario)

    def detalle(self, usuario, solicitud_id):
        solicitud = self._obtener_solicitud(solicitud_id)
        if not solicitud.puede_ver(usuario):
            raise AccesoDenegadoError("No tiene acceso a esta solicitud")
        return solicitud, self.historial.listar_de(solicitud_id)

    def listar_funcionarios(self, admin):
        self._exigir(admin, Rol.ADMINISTRADOR)
        return self.usuarios.listar_activos_por_rol(Rol.FUNCIONARIO)

    def puede_asignar(self, usuario, solicitud):
        return usuario.tiene_rol(Rol.ADMINISTRADOR) and solicitud.estado in ESTADOS_ASIGNABLES

    def transiciones_disponibles(self, usuario, solicitud):
        """Estados a los que este usuario puede llevar la solicitud (sin ASIGNADA, que tiene su propia opción)."""
        if not usuario.tiene_rol(Rol.ADMINISTRADOR, Rol.FUNCIONARIO) or not solicitud.puede_ver(usuario):
            return []
        return [
            destino
            for destino in sorted(TRANSICIONES[solicitud.estado], key=lambda e: e.value)
            if destino != Estado.ASIGNADA
            and transicion_permitida(solicitud.estado, destino, usuario.rol, solicitud.es_responsable(usuario))
        ]

    def resumen_por_estado(self, usuario):
        return Counter(s.estado.value for s in self.solicitudes.listar_para(usuario))

    def reporte(self, usuario, campo):
        """RF11: estadísticas agrupadas (solo supervisor y administrador)."""
        self._exigir(usuario, Rol.ADMINISTRADOR, Rol.SUPERVISOR)
        if campo not in SolicitudRepositorio.CAMPOS_REPORTE:
            raise ReglaNegocioError("Campo de reporte no válido")
        return self.solicitudes.contar_por(campo)

    # ---------- notificaciones ----------

    def notificaciones_de(self, usuario):
        return self.notificaciones.listar_de(usuario.id)

    def no_leidas(self, usuario):
        return self.notificaciones.contar_no_leidas(usuario.id)

    def marcar_notificacion_leida(self, usuario, notificacion_id):
        self._transaccion(lambda: self.notificaciones.marcar_leida(notificacion_id, usuario.id))
