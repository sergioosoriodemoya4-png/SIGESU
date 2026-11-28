"""Fábrica de la aplicación Flask de SIGESU."""
import click
from flask import Flask, render_template

from app import db as base_datos
from app.dominio import Rol
from app.modelos import Usuario
from app.repositorios import UsuarioRepositorio
from app.servicios import AccesoDenegadoError, NoEncontradoError
from app.web import cargar_usuario


def create_app(config_class=None):
    if config_class is None:
        from config import Config
        config_class = Config

    app = Flask(__name__)
    app.config.from_object(config_class)

    base_datos.init_app(app)
    app.before_request(cargar_usuario)

    from app.rutas import registrar_rutas
    registrar_rutas(app)

    @app.errorhandler(AccesoDenegadoError)
    def _acceso_denegado(error):
        return render_template("error.html", titulo="Acceso denegado", mensaje=str(error)), 403

    @app.errorhandler(NoEncontradoError)
    def _no_encontrado(error):
        return render_template("error.html", titulo="No encontrado", mensaje=str(error)), 404

    @app.cli.command("crear-admin")
    @click.option("--nombre", prompt=True)
    @click.option("--correo", prompt=True)
    @click.option("--password", prompt=True, hide_input=True, confirmation_prompt=True)
    def crear_admin(nombre, correo, password):
        """Crea el primer administrador del sistema (no hay usuarios por defecto)."""
        db = base_datos.get_db()
        try:
            UsuarioRepositorio(db).crear(
                nombre.strip(), correo.strip().lower(), Usuario.generar_hash(password), Rol.ADMINISTRADOR
            )
            db.commit()
        except Exception as error:  # noqa: BLE001 - se informa al operador de la consola
            db.rollback()
            raise click.ClickException(f"No se pudo crear el administrador: {error}") from error
        finally:
            base_datos.cerrar_db()
        click.echo("Administrador creado.")

    return app
