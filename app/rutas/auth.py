"""RF01: inicio y cierre de sesión."""
from flask import Blueprint, flash, g, redirect, render_template, request, session, url_for

from app.web import servicio

bp = Blueprint("auth", __name__)


@bp.route("/login", methods=["GET", "POST"])
def login():
    if g.usuario is not None:
        return redirect(url_for("inicio.panel"))

    if request.method == "POST":
        usuario = servicio().autenticar(request.form.get("correo"), request.form.get("password"))
        if usuario is None:
            flash("Correo o contraseña incorrectos, o cuenta inactiva", "danger")
        else:
            session.clear()  # evita reutilizar una sesión anterior
            session["usuario_id"] = usuario.id
            return redirect(url_for("inicio.panel"))

    return render_template("login.html")


@bp.post("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada", "info")
    return redirect(url_for("auth.login"))
