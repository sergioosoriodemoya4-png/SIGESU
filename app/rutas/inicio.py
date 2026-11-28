"""Panel principal, notificaciones y datos comunes de la navegación."""
from flask import Blueprint, g, redirect, render_template, url_for

from app.dominio import Estado, Rol
from app.web import login_requerido, servicio

bp = Blueprint("inicio", __name__)


@bp.app_context_processor
def contexto_global():
    usuario = g.get("usuario")
    return {
        "Rol": Rol,
        "Estado": Estado,
        "no_leidas": servicio().no_leidas(usuario) if usuario else 0,
    }


@bp.get("/")
def raiz():
    return redirect(url_for("inicio.panel"))


@bp.get("/panel")
@login_requerido
def panel():
    s = servicio()
    return render_template(
        "inicio.html",
        resumen=s.resumen_por_estado(g.usuario),
        recientes=s.listar_solicitudes(g.usuario)[:5],
    )


@bp.get("/notificaciones")
@login_requerido
def notificaciones():
    return render_template("notificaciones.html", lista=servicio().notificaciones_de(g.usuario))


@bp.post("/notificaciones/<int:notificacion_id>/leer")
@login_requerido
def marcar_leida(notificacion_id):
    servicio().marcar_notificacion_leida(g.usuario, notificacion_id)
    return redirect(url_for("inicio.notificaciones"))
