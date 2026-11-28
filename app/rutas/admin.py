"""RF02 y RF03: administración de usuarios, roles y categorías."""
from flask import Blueprint, g, redirect, render_template, request, url_for

from app.dominio import Rol
from app.web import intentar, roles_requeridos, servicio

bp = Blueprint("admin", __name__, url_prefix="/admin")


@bp.get("/usuarios")
@roles_requeridos(Rol.ADMINISTRADOR)
def usuarios():
    return render_template(
        "admin/usuarios.html",
        usuarios=servicio().listar_usuarios(g.usuario),
        roles=list(Rol),
    )


@bp.post("/usuarios")
@roles_requeridos(Rol.ADMINISTRADOR)
def crear_usuario():
    f = request.form
    intentar(
        lambda: servicio().crear_usuario(
            g.usuario, f.get("nombre", ""), f.get("correo", ""), f.get("password", ""), f.get("rol", "")
        ),
        "Usuario creado",
    )
    return redirect(url_for("admin.usuarios"))


@bp.post("/usuarios/<int:usuario_id>/rol")
@roles_requeridos(Rol.ADMINISTRADOR)
def cambiar_rol(usuario_id):
    intentar(
        lambda: servicio().cambiar_rol(g.usuario, usuario_id, request.form.get("rol", "")),
        "Rol actualizado",
    )
    return redirect(url_for("admin.usuarios"))


@bp.post("/usuarios/<int:usuario_id>/activo")
@roles_requeridos(Rol.ADMINISTRADOR)
def alternar_activo(usuario_id):
    intentar(lambda: servicio().alternar_activo_usuario(g.usuario, usuario_id), "Estado de la cuenta actualizado")
    return redirect(url_for("admin.usuarios"))


@bp.get("/categorias")
@roles_requeridos(Rol.ADMINISTRADOR)
def categorias():
    return render_template("admin/categorias.html", categorias=servicio().listar_categorias(g.usuario))


@bp.post("/categorias")
@roles_requeridos(Rol.ADMINISTRADOR)
def crear_categoria():
    intentar(
        lambda: servicio().crear_categoria(g.usuario, request.form.get("nombre", ""), request.form.get("descripcion", "")),
        "Categoría creada",
    )
    return redirect(url_for("admin.categorias"))


@bp.post("/categorias/<int:categoria_id>/activa")
@roles_requeridos(Rol.ADMINISTRADOR)
def alternar_categoria(categoria_id):
    intentar(lambda: servicio().alternar_categoria(g.usuario, categoria_id), "Categoría actualizada")
    return redirect(url_for("admin.categorias"))
