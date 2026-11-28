"""RF04, RF06, RF07, RF08: registro, consulta, asignación y atención de solicitudes."""
from flask import Blueprint, g, redirect, render_template, request, url_for

from app.dominio import PRIORIDADES, Rol
from app.web import intentar, login_requerido, roles_requeridos, servicio

bp = Blueprint("solicitudes", __name__, url_prefix="/solicitudes")


@bp.get("/")
@login_requerido
def lista():
    return render_template("solicitudes/lista.html", solicitudes=servicio().listar_solicitudes(g.usuario))


@bp.route("/nueva", methods=["GET", "POST"])
@roles_requeridos(Rol.ESTUDIANTE)
def nueva():
    s = servicio()
    if request.method == "POST":
        f = request.form
        ok, solicitud = intentar(
            lambda: s.registrar(
                g.usuario, f.get("categoria_id", type=int), f.get("descripcion", ""), f.get("prioridad", "MEDIA")
            ),
            "Solicitud registrada correctamente",
        )
        if ok:
            return redirect(url_for("solicitudes.detalle", solicitud_id=solicitud.id))

    return render_template(
        "solicitudes/nueva.html",
        categorias=s.listar_categorias(g.usuario, solo_activas=True),
        prioridades=PRIORIDADES,
    )


@bp.get("/<int:solicitud_id>")
@login_requerido
def detalle(solicitud_id):
    s = servicio()
    solicitud, historial = s.detalle(g.usuario, solicitud_id)
    es_admin = g.usuario.tiene_rol(Rol.ADMINISTRADOR)
    return render_template(
        "solicitudes/detalle.html",
        solicitud=solicitud,
        historial=historial,
        transiciones=s.transiciones_disponibles(g.usuario, solicitud),
        puede_asignar=s.puede_asignar(g.usuario, solicitud),
        funcionarios=s.listar_funcionarios(g.usuario) if es_admin else [],
    )


@bp.post("/<int:solicitud_id>/asignar")
@roles_requeridos(Rol.ADMINISTRADOR)
def asignar(solicitud_id):
    f = request.form
    intentar(
        lambda: servicio().asignar(
            g.usuario, solicitud_id, f.get("responsable_id", type=int), f.get("observacion", "")
        ),
        "Responsable asignado",
    )
    return redirect(url_for("solicitudes.detalle", solicitud_id=solicitud_id))


@bp.post("/<int:solicitud_id>/estado")
@roles_requeridos(Rol.ADMINISTRADOR, Rol.FUNCIONARIO)
def cambiar_estado(solicitud_id):
    f = request.form
    intentar(
        lambda: servicio().cambiar_estado(
            g.usuario, solicitud_id, f.get("estado", ""), f.get("observacion", ""), f.get("solucion")
        ),
        "Estado actualizado",
    )
    return redirect(url_for("solicitudes.detalle", solicitud_id=solicitud_id))
