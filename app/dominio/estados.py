"""Reglas de negocio del ciclo de vida de una solicitud.

Este módulo no usa base de datos ni Flask: es lógica pura y se prueba sola.
"""
from enum import Enum


class ReglaNegocioError(Exception):
    """Se lanza cuando una operación viola una regla de negocio de SIGESU."""


class Rol(str, Enum):
    ADMINISTRADOR = "ADMINISTRADOR"
    ESTUDIANTE = "ESTUDIANTE"
    FUNCIONARIO = "FUNCIONARIO"
    SUPERVISOR = "SUPERVISOR"


class Estado(str, Enum):
    REGISTRADA = "REGISTRADA"
    ASIGNADA = "ASIGNADA"
    EN_PROCESO = "EN_PROCESO"
    RESUELTA = "RESUELTA"
    CERRADA = "CERRADA"
    RECHAZADA = "RECHAZADA"
    REABIERTA = "REABIERTA"


# Transiciones permitidas: estado actual -> estados destino.
TRANSICIONES = {
    Estado.REGISTRADA: {Estado.ASIGNADA, Estado.RECHAZADA},
    Estado.ASIGNADA: {Estado.EN_PROCESO},
    Estado.EN_PROCESO: {Estado.RESUELTA},
    Estado.RESUELTA: {Estado.CERRADA, Estado.EN_PROCESO},
    Estado.CERRADA: {Estado.REABIERTA},
    Estado.REABIERTA: {Estado.EN_PROCESO},
    Estado.RECHAZADA: set(),  # estado final
}

# Qué rol puede llevar la solicitud a cada estado destino.
ROLES_POR_DESTINO = {
    Estado.ASIGNADA: {Rol.ADMINISTRADOR},
    Estado.RECHAZADA: {Rol.ADMINISTRADOR},
    Estado.EN_PROCESO: {Rol.FUNCIONARIO},   # además debe ser el responsable
    Estado.RESUELTA: {Rol.FUNCIONARIO},     # además debe ser el responsable
    Estado.CERRADA: {Rol.ADMINISTRADOR},
    Estado.REABIERTA: {Rol.ADMINISTRADOR},  # reapertura autorizada
}

# Estados en los que se puede asignar o reasignar un responsable.
ESTADOS_ASIGNABLES = {Estado.REGISTRADA, Estado.ASIGNADA, Estado.EN_PROCESO, Estado.REABIERTA}

PRIORIDADES = ("BAJA", "MEDIA", "ALTA", "URGENTE")


def _texto_requerido(texto, mensaje):
    if not texto or not str(texto).strip():
        raise ReglaNegocioError(mensaje)


def transicion_permitida(actual, nuevo, rol, es_responsable):
    """Versión booleana de las reglas de cambio de estado (para mostrar opciones en pantalla)."""
    actual, nuevo, rol = Estado(actual), Estado(nuevo), Rol(rol)
    if nuevo not in TRANSICIONES[actual] or rol not in ROLES_POR_DESTINO[nuevo]:
        return False
    return not (rol == Rol.FUNCIONARIO and not es_responsable)


def validar_cambio_estado(actual, nuevo, rol, es_responsable, observacion, solucion=None):
    """Lanza ReglaNegocioError si el cambio de estado no es válido."""
    actual, nuevo = Estado(actual), Estado(nuevo)

    if actual == Estado.CERRADA and nuevo != Estado.REABIERTA:
        raise ReglaNegocioError("Una solicitud CERRADA no puede modificarse salvo reapertura autorizada")

    if nuevo not in TRANSICIONES[actual]:
        raise ReglaNegocioError(f"Transición no permitida: {actual.value} → {nuevo.value}")

    if Rol(rol) not in ROLES_POR_DESTINO[nuevo]:
        raise ReglaNegocioError(f"Su rol no puede pasar la solicitud a {nuevo.value}")

    if Rol(rol) == Rol.FUNCIONARIO and not es_responsable:
        raise ReglaNegocioError("Solo el funcionario responsable puede cambiar esta solicitud")

    _texto_requerido(observacion, "Todo cambio de estado requiere una observación o motivo")

    if nuevo == Estado.RESUELTA:
        _texto_requerido(solucion, "Para marcar la solicitud como RESUELTA debe registrar la solución")


def validar_asignacion(actual, rol, rol_responsable):
    """Lanza ReglaNegocioError si la asignación o reasignación no es válida."""
    if Rol(rol) != Rol.ADMINISTRADOR:
        raise ReglaNegocioError("Solo un administrador puede asignar o reasignar responsables")
    if Estado(actual) not in ESTADOS_ASIGNABLES:
        raise ReglaNegocioError(f"No se puede asignar una solicitud en estado {Estado(actual).value}")
    if Rol(rol_responsable) != Rol.FUNCIONARIO:
        raise ReglaNegocioError("El responsable debe tener el rol FUNCIONARIO")


def validar_prioridad(prioridad):
    if prioridad not in PRIORIDADES:
        raise ReglaNegocioError("La prioridad no es válida")
