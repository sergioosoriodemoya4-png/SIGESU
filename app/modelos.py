"""Clases principales del modelo orientado a objetos de SIGESU."""
from dataclasses import dataclass
from datetime import datetime

from werkzeug.security import check_password_hash, generate_password_hash

from app.dominio import Estado, Rol


@dataclass
class Usuario:
    id: int
    nombre: str
    correo: str
    password_hash: str
    rol: Rol
    activo: bool = True

    @staticmethod
    def generar_hash(password: str) -> str:
        return generate_password_hash(password)

    def verificar_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def tiene_rol(self, *roles: Rol) -> bool:
        return self.rol in roles


@dataclass
class Categoria:
    id: int
    nombre: str
    descripcion: str = ""
    activa: bool = True


@dataclass
class Solicitud:
    id: int | None
    codigo: str
    solicitante_id: int
    categoria_id: int
    descripcion: str
    prioridad: str
    estado: Estado = Estado.REGISTRADA
    responsable_id: int | None = None
    solucion: str | None = None
    fecha_registro: datetime | None = None
    solicitante_nombre: str = ""
    categoria_nombre: str = ""
    responsable_nombre: str = ""

    def es_responsable(self, usuario: Usuario) -> bool:
        return self.responsable_id is not None and self.responsable_id == usuario.id

    def puede_ver(self, usuario: Usuario) -> bool:
        """Estudiante: solo sus casos. Funcionario: solo los asignados. Admin y supervisor: todos."""
        if usuario.tiene_rol(Rol.ADMINISTRADOR, Rol.SUPERVISOR):
            return True
        if usuario.tiene_rol(Rol.ESTUDIANTE):
            return self.solicitante_id == usuario.id
        if usuario.tiene_rol(Rol.FUNCIONARIO):
            return self.es_responsable(usuario)
        return False


@dataclass
class HistorialEstado:
    id: int
    solicitud_id: int
    estado_anterior: str | None
    estado_nuevo: str
    usuario_id: int
    observacion: str
    fecha: datetime | None = None
    usuario_nombre: str = ""


@dataclass
class Notificacion:
    id: int
    usuario_id: int
    mensaje: str
    solicitud_id: int | None = None
    leida: bool = False
    fecha: datetime | None = None
