"""RF11: reportes y estadísticas para el supervisor."""
from flask import Blueprint, g, render_template, request

from app.dominio import Rol
from app.web import roles_requeridos, servicio

bp = Blueprint("reportes", __name__, url_prefix="/reportes")

CAMPOS = [
    ("estado", "Estado"),
    ("prioridad", "Prioridad"),
    ("categoria", "Categoría"),
    ("responsable", "Responsable"),
    ("periodo", "Periodo (mes)"),
]


@bp.get("/")
@roles_requeridos(Rol.SUPERVISOR, Rol.ADMINISTRADOR)
def resumen():
    campo = request.args.get("campo", "estado")
    if campo not in dict(CAMPOS):
        campo = "estado"
    datos = servicio().reporte(g.usuario, campo)
    return render_template(
        "reportes/resumen.html",
        campos=CAMPOS,
        campo=campo,
        datos=datos,
        total=sum(total for _, total in datos),
    )
