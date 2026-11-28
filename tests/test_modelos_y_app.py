"""Pruebas de los modelos, la fábrica de la app y las plantillas (sin MySQL)."""
from app import create_app
from app.dominio import Estado, Rol
from app.modelos import Solicitud, Usuario
from config import ConfigPruebas


def _usuario(uid, rol):
    return Usuario(id=uid, nombre=f"U{uid}", correo=f"u{uid}@x.edu", password_hash="", rol=rol)


def _solicitud(solicitante_id=1, responsable_id=None):
    return Solicitud(
        id=10, codigo="SOL-000010", solicitante_id=solicitante_id, categoria_id=1,
        descripcion="Necesito un certificado", prioridad="MEDIA",
        estado=Estado.ASIGNADA, responsable_id=responsable_id,
    )


def test_estudiante_solo_ve_sus_propias_solicitudes():
    sol = _solicitud(solicitante_id=1)
    assert sol.puede_ver(_usuario(1, Rol.ESTUDIANTE))
    assert not sol.puede_ver(_usuario(2, Rol.ESTUDIANTE))


def test_funcionario_solo_ve_las_que_tiene_asignadas():
    sol = _solicitud(responsable_id=5)
    assert sol.puede_ver(_usuario(5, Rol.FUNCIONARIO))
    assert not sol.puede_ver(_usuario(6, Rol.FUNCIONARIO))


def test_admin_y_supervisor_ven_todo():
    sol = _solicitud()
    assert sol.puede_ver(_usuario(99, Rol.ADMINISTRADOR))
    assert sol.puede_ver(_usuario(98, Rol.SUPERVISOR))


def test_contrasena_se_guarda_con_hash():
    hash_ = Usuario.generar_hash("clave-segura-123")
    usuario = _usuario(1, Rol.ESTUDIANTE)
    usuario.password_hash = hash_
    assert hash_ != "clave-segura-123"
    assert usuario.verificar_password("clave-segura-123")
    assert not usuario.verificar_password("otra-clave")


def test_fabrica_de_la_app_y_plantillas_compilan():
    app = create_app(ConfigPruebas)
    for nombre in app.jinja_env.list_templates():
        app.jinja_env.get_template(nombre)  # lanza error si la plantilla tiene fallos de sintaxis


def test_pagina_de_login_responde_sin_base_de_datos():
    app = create_app(ConfigPruebas)
    respuesta = app.test_client().get("/login")
    assert respuesta.status_code == 200
    assert "Iniciar sesión".encode() in respuesta.data


def test_rutas_protegidas_redirigen_al_login_sin_sesion():
    app = create_app(ConfigPruebas)
    cliente = app.test_client()
    for ruta in ("/panel", "/solicitudes/", "/solicitudes/nueva", "/reportes/", "/admin/usuarios"):
        respuesta = cliente.get(ruta)
        assert respuesta.status_code == 302, ruta
        assert "/login" in respuesta.headers["Location"], ruta
