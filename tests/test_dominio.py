"""Pruebas de las reglas de negocio (no requieren MySQL)."""
import pytest

from app.dominio import (
    Estado,
    ReglaNegocioError,
    Rol,
    transicion_permitida,
    validar_asignacion,
    validar_cambio_estado,
    validar_prioridad,
)

ADMIN, FUNC, EST, SUP = Rol.ADMINISTRADOR, Rol.FUNCIONARIO, Rol.ESTUDIANTE, Rol.SUPERVISOR


def test_flujo_principal_completo_es_valido():
    validar_cambio_estado("ASIGNADA", "EN_PROCESO", FUNC, True, "Inicio de atención")
    validar_cambio_estado("EN_PROCESO", "RESUELTA", FUNC, True, "Atendida", solucion="Se corrigió el dato")
    validar_cambio_estado("RESUELTA", "CERRADA", ADMIN, False, "Confirmado por administración")


def test_no_se_puede_saltar_estados():
    with pytest.raises(ReglaNegocioError, match="Transición no permitida"):
        validar_cambio_estado("REGISTRADA", "RESUELTA", FUNC, True, "motivo", solucion="x")


def test_resuelta_exige_solucion():
    with pytest.raises(ReglaNegocioError, match="solución"):
        validar_cambio_estado("EN_PROCESO", "RESUELTA", FUNC, True, "motivo", solucion="   ")


def test_todo_cambio_exige_observacion():
    with pytest.raises(ReglaNegocioError, match="observación"):
        validar_cambio_estado("ASIGNADA", "EN_PROCESO", FUNC, True, "")


def test_solo_el_funcionario_responsable_atiende():
    with pytest.raises(ReglaNegocioError, match="responsable"):
        validar_cambio_estado("ASIGNADA", "EN_PROCESO", FUNC, False, "motivo")


def test_estudiante_no_cambia_estados():
    with pytest.raises(ReglaNegocioError, match="no puede pasar"):
        validar_cambio_estado("REGISTRADA", "RECHAZADA", EST, False, "motivo")


def test_cerrada_no_se_modifica_salvo_reapertura_autorizada():
    with pytest.raises(ReglaNegocioError, match="CERRADA"):
        validar_cambio_estado("CERRADA", "EN_PROCESO", FUNC, True, "motivo")
    validar_cambio_estado("CERRADA", "REABIERTA", ADMIN, False, "Reclamo justificado")


def test_reabierta_vuelve_a_en_proceso_con_el_responsable():
    validar_cambio_estado("REABIERTA", "EN_PROCESO", FUNC, True, "Se retoma el caso")
    with pytest.raises(ReglaNegocioError):
        validar_cambio_estado("REABIERTA", "EN_PROCESO", FUNC, False, "Se retoma el caso")


def test_rechazada_es_estado_final():
    with pytest.raises(ReglaNegocioError):
        validar_cambio_estado("RECHAZADA", "ASIGNADA", ADMIN, False, "motivo")


def test_rechazo_solo_desde_registrada_y_por_administrador():
    validar_cambio_estado("REGISTRADA", "RECHAZADA", ADMIN, False, "No corresponde al servicio")
    with pytest.raises(ReglaNegocioError):
        validar_cambio_estado("ASIGNADA", "RECHAZADA", ADMIN, False, "motivo")


def test_solo_administrador_asigna_y_reasigna():
    validar_asignacion("REGISTRADA", ADMIN, FUNC)
    with pytest.raises(ReglaNegocioError, match="administrador"):
        validar_asignacion("REGISTRADA", SUP, FUNC)


def test_no_se_asigna_una_solicitud_cerrada():
    with pytest.raises(ReglaNegocioError, match="CERRADA"):
        validar_asignacion("CERRADA", ADMIN, FUNC)


def test_responsable_debe_ser_funcionario():
    with pytest.raises(ReglaNegocioError, match="FUNCIONARIO"):
        validar_asignacion("REGISTRADA", ADMIN, EST)


def test_transicion_permitida_es_coherente_con_las_reglas():
    assert transicion_permitida("ASIGNADA", "EN_PROCESO", FUNC, True)
    assert not transicion_permitida("ASIGNADA", "EN_PROCESO", FUNC, False)
    assert not transicion_permitida("CERRADA", "EN_PROCESO", FUNC, True)
    assert transicion_permitida("RESUELTA", "CERRADA", ADMIN, False)


def test_prioridad_invalida_se_rechaza():
    validar_prioridad("ALTA")
    with pytest.raises(ReglaNegocioError):
        validar_prioridad("NORMAL")


def test_estados_del_ciclo_de_vida_estan_completos():
    nombres = {e.value for e in Estado}
    assert nombres == {"REGISTRADA", "ASIGNADA", "EN_PROCESO", "RESUELTA", "CERRADA", "RECHAZADA", "REABIERTA"}
