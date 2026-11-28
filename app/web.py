"""Ayudas para las rutas: sesión, control de acceso por rol y mensajes flash."""
from functools import wraps

from flask import abort, flash, g, redirect, session, url_for

from app.db import get_db
from app.dominio import ReglaNegocioError
from app.servicios import SigesuServicio


def servicio():
    """Un servicio por petición, con su conexión a la base de datos."""
    if "servicio" not in g:
        g.servicio = SigesuServicio(get_db())
    return g.servicio


def cargar_usuario():
    """Antes de cada petición: carga el usuario de la sesión, si existe y sigue activo."""
    g.usuario = None
    usuario_id = session.get("usuario_id")
    if usuario_id is None:
        return
    usuario = servicio().usuarios.buscar_por_id(usuario_id)
    if usuario is None or not usuario.activo:
        session.clear()
        return
    g.usuario = usuario


def login_requerido(vista):
    @wraps(vista)
    def envoltorio(*args, **kwargs):
        if g.get("usuario") is None:
            return redirect(url_for("auth.login"))
        return vista(*args, **kwargs)

    return envoltorio


def roles_requeridos(*roles):
    def decorador(vista):
        @login_requerido
        @wraps(vista)
        def envoltorio(*args, **kwargs):
            if not g.usuario.tiene_rol(*roles):
                abort(403)
            return vista(*args, **kwargs)

        return envoltorio

    return decorador


def intentar(operacion, exito):
    """Ejecuta una operación del servicio y muestra su resultado. Devuelve (ok, resultado)."""
    try:
        resultado = operacion()
    except ReglaNegocioError as error:
        flash(str(error), "danger")
        return False, None
    flash(exito, "success")
    return True, resultado
