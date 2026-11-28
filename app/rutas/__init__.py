"""Registro de los módulos de rutas (blueprints) de SIGESU."""


def registrar_rutas(app):
    from app.rutas.admin import bp as admin_bp
    from app.rutas.auth import bp as auth_bp
    from app.rutas.inicio import bp as inicio_bp
    from app.rutas.reportes import bp as reportes_bp
    from app.rutas.solicitudes import bp as solicitudes_bp

    for blueprint in (auth_bp, inicio_bp, solicitudes_bp, admin_bp, reportes_bp):
        app.register_blueprint(blueprint)
