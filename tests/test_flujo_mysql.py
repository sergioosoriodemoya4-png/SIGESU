"""Prueba de integración: flujo completo a través de las rutas, contra MySQL real.

Requisitos: base de datos con schema.sql cargado y variables MYSQL_* configuradas.
Se activa con:  SIGESU_TEST_MYSQL=1 pytest tests/test_flujo_mysql.py
Cada ejecución crea usuarios y solicitudes nuevos (identificados con un sufijo aleatorio).
"""
import os
import uuid

import pytest

from app import create_app
from app import db as base_datos
from app.dominio import Rol
from app.modelos import Usuario
from app.repositorios import UsuarioRepositorio
from config import ConfigPruebas

pytestmark = pytest.mark.skipif(
    os.environ.get("SIGESU_TEST_MYSQL") != "1",
    reason="Requiere MySQL con schema.sql cargado (SIGESU_TEST_MYSQL=1)",
)

PASSWORD = "clave-segura-123"


@pytest.fixture(scope="module")
def app():
    return create_app(ConfigPruebas)


def _sql(app, sql, params=(), fetch=True):
    with app.app_context():
        db = base_datos.get_db()
        with db.cursor() as cur:
            cur.execute(sql, params)
            resultado = cur.fetchone() if fetch else None
        db.commit()
        base_datos.cerrar_db()
        return resultado


def _crear_usuario(app, rol, correo, nombre):
    with app.app_context():
        db = base_datos.get_db()
        UsuarioRepositorio(db).crear(nombre, correo, Usuario.generar_hash(PASSWORD), rol)
        db.commit()
        base_datos.cerrar_db()


def _id_usuario(app, correo):
    return _sql(app, "SELECT id FROM usuarios WHERE correo = %s", (correo,))["id"]


def _login(app, correo):
    cliente = app.test_client()
    respuesta = cliente.post("/login", data={"correo": correo, "password": PASSWORD})
    assert respuesta.status_code == 302, "el inicio de sesión debería redirigir"
    return cliente


def _enviar(cliente, ruta, **datos):
    return cliente.post(ruta, data=datos, follow_redirects=True)


def _estado(app, solicitud_id):
    return _sql(app, "SELECT estado FROM solicitudes WHERE id = %s", (solicitud_id,))["estado"]


def test_flujo_completo_contra_mysql(app):
    sufijo = uuid.uuid4().hex[:8]
    correo_admin = f"admin.{sufijo}@test.edu"
    correo_func = f"func.{sufijo}@test.edu"
    correo_est = f"est.{sufijo}@test.edu"
    correo_otro = f"otro.{sufijo}@test.edu"
    correo_sup = f"sup.{sufijo}@test.edu"

    _crear_usuario(app, Rol.ADMINISTRADOR, correo_admin, "Admin de prueba")
    admin = _login(app, correo_admin)

    # El administrador crea los demás usuarios desde la interfaz
    for correo, nombre, rol in [
        (correo_func, "Funcionario", "FUNCIONARIO"),
        (correo_est, "Estudiante", "ESTUDIANTE"),
        (correo_otro, "Otro estudiante", "ESTUDIANTE"),
        (correo_sup, "Supervisor", "SUPERVISOR"),
    ]:
        _enviar(admin, "/admin/usuarios", nombre=nombre, correo=correo, password=PASSWORD, rol=rol)
    id_func = _id_usuario(app, correo_func)

    # Estudiante registra una solicitud
    estudiante = _login(app, correo_est)
    categoria = _sql(app, "SELECT id FROM categorias WHERE nombre = 'Certificados'")["id"]
    _enviar(estudiante, "/solicitudes/nueva", categoria_id=categoria, prioridad="ALTA",
            descripcion="Requiero certificado de notas del semestre")
    solicitud = _sql(app, "SELECT id, codigo, estado FROM solicitudes WHERE solicitante_id = %s "
                          "ORDER BY id DESC LIMIT 1", (_id_usuario(app, correo_est),))
    sol = solicitud["id"]
    assert solicitud["codigo"] == f"SOL-{sol:06d}"
    assert solicitud["estado"] == "REGISTRADA"

    # Un estudiante no puede ver solicitudes ajenas
    otro = _login(app, correo_otro)
    assert otro.get(f"/solicitudes/{sol}").status_code == 403

    # El administrador asigna; no puede saltarse la asignación ni atender el caso
    _enviar(admin, f"/solicitudes/{sol}/asignar", responsable_id=id_func, observacion="Asignada a funcionario")
    assert _estado(app, sol) == "ASIGNADA"
    _enviar(admin, f"/solicitudes/{sol}/estado", estado="EN_PROCESO", observacion="intento indebido")
    assert _estado(app, sol) == "ASIGNADA"

    # El funcionario responsable atiende; RESUELTA exige solución
    funcionario = _login(app, correo_func)
    _enviar(funcionario, f"/solicitudes/{sol}/estado", estado="EN_PROCESO", observacion="Inicio de atención")
    assert _estado(app, sol) == "EN_PROCESO"
    respuesta = _enviar(funcionario, f"/solicitudes/{sol}/estado", estado="RESUELTA", observacion="Listo")
    assert _estado(app, sol) == "EN_PROCESO"
    assert "registrar la solución" in respuesta.get_data(as_text=True)
    _enviar(funcionario, f"/solicitudes/{sol}/estado", estado="RESUELTA",
            observacion="Certificado emitido", solucion="Enviado al correo institucional")
    assert _estado(app, sol) == "RESUELTA"

    # El administrador cierra; una solicitud CERRADA no se modifica
    _enviar(admin, f"/solicitudes/{sol}/estado", estado="CERRADA", observacion="Confirmado por administración")
    assert _estado(app, sol) == "CERRADA"
    respuesta = _enviar(funcionario, f"/solicitudes/{sol}/estado", estado="EN_PROCESO", observacion="cambio tardío")
    assert _estado(app, sol) == "CERRADA"
    assert "CERRADA no puede modificarse" in respuesta.get_data(as_text=True)

    # Reapertura autorizada y nueva atención
    _enviar(admin, f"/solicitudes/{sol}/estado", estado="REABIERTA", observacion="Reclamo justificado")
    _enviar(funcionario, f"/solicitudes/{sol}/estado", estado="EN_PROCESO", observacion="Se retoma el caso")
    assert _estado(app, sol) == "EN_PROCESO"

    # Historial completo: registro, asignación, EN_PROCESO, RESUELTA, CERRADA, REABIERTA, EN_PROCESO
    total_historial = _sql(app, "SELECT COUNT(*) AS n FROM historial_estados WHERE solicitud_id = %s", (sol,))["n"]
    assert total_historial == 7

    # Notificaciones internas generadas para el estudiante y el administrador
    assert _sql(app, "SELECT COUNT(*) AS n FROM notificaciones WHERE usuario_id = %s",
                (_id_usuario(app, correo_est),))["n"] >= 3
    assert _sql(app, "SELECT COUNT(*) AS n FROM notificaciones WHERE usuario_id = %s",
                (_id_usuario(app, correo_admin),))["n"] >= 1

    # Control de acceso por rol
    assert _login(app, correo_est).get(f"/solicitudes/{sol}").status_code == 200
    assert _login(app, correo_est).get("/reportes/").status_code == 403
    assert _login(app, correo_func).get("/admin/usuarios").status_code == 403
    assert admin.get("/reportes/?campo=estado").status_code == 200
    assert _login(app, correo_sup).get("/reportes/?campo=categoria").status_code == 200
    assert _login(app, correo_est).get("/admin/usuarios").status_code == 403
