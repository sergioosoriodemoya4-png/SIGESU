# Casos de prueba: SIGESU

## 1. Pruebas automáticas (24)

Archivos en `tests/`. Resultado de la ejecución: **completar con la captura `09_pytest.png`** (línea final de pytest y número de pruebas aprobadas).

### Reglas de negocio (`tests/test_dominio.py`, 16 pruebas)

| Prueba | Qué verifica | Regla o RF |
|---|---|---|
| test_flujo_principal_completo_es_valido | El camino REGISTRADA → ASIGNADA → EN_PROCESO → RESUELTA → CERRADA | RF07 |
| test_no_se_puede_saltar_estados | No se pasa de un estado a otro no permitido | RN09 |
| test_resuelta_exige_solucion | RESUELTA sin solución se rechaza | RN05 |
| test_todo_cambio_exige_observacion | Todo cambio requiere observación | RN07 |
| test_solo_el_funcionario_responsable_atiende | Un funcionario ajeno no cambia la solicitud | RN04, RF07 |
| test_estudiante_no_cambia_estados | El estudiante no cambia estados | RF01 |
| test_cerrada_no_se_modifica_salvo_reapertura_autorizada | CERRADA solo admite reapertura | RN06 |
| test_reabierta_vuelve_a_en_proceso_con_el_responsable | REABIERTA retoma EN_PROCESO | RF07 |
| test_rechazada_es_estado_final | RECHAZADA no admite cambios | RF07 |
| test_rechazo_solo_desde_registrada_y_por_administrador | Condiciones del rechazo | RF07 |
| test_solo_administrador_asigna_y_reasigna | Solo el administrador asigna | RN04 |
| test_no_se_asigna_una_solicitud_cerrada | No se asigna en estados no asignables | RN06 |
| test_responsable_debe_ser_funcionario | El responsable tiene rol FUNCIONARIO | RN04 |
| test_transicion_permitida_es_coherente_con_las_reglas | La versión booleana coincide con la validación | RF07 |
| test_prioridad_invalida_se_rechaza | Prioridades fuera de la lista se rechazan | RN09 |
| test_estados_del_ciclo_de_vida_estan_completos | Los siete estados existen | RF07 |

### Modelos y aplicación (`tests/test_modelos_y_app.py`, 7 pruebas)

| Prueba | Qué verifica | Regla o RF |
|---|---|---|
| test_estudiante_solo_ve_sus_propias_solicitudes | Visibilidad del estudiante | RN08, RF05 |
| test_funcionario_solo_ve_las_que_tiene_asignadas | Visibilidad del funcionario | RF06 |
| test_admin_y_supervisor_ven_todo | Visibilidad de administrador y supervisor | RF11 |
| test_contrasena_se_guarda_con_hash | La contraseña no se guarda en texto plano | Seguridad |
| test_fabrica_de_la_app_y_plantillas_compilan | La aplicación y las plantillas cargan | RF01 |
| test_pagina_de_login_responde_sin_base_de_datos | El login responde | RF01 |
| test_rutas_protegidas_redirigen_al_login_sin_sesion | Sin sesión se redirige al login | RF01 |

### Integración (`tests/test_flujo_mysql.py`, 1 prueba)

| Prueba | Qué verifica | RF |
|---|---|---|
| test_flujo_completo_contra_mysql | Registro, asignación, bloqueo de saltos de estado, solución obligatoria, cierre, reapertura, historial, notificaciones y control de acceso por rol, con MySQL real | RF01, RF04 a RF10 |

## 2. Pruebas funcionales manuales

Estado: **Ejecutada** (con evidencia), **Pendiente** (no se ha ejecutado todavía; no cuenta como superada).

| ID | Caso | Pasos resumidos | Resultado esperado | Estado | Evidencia |
|---|---|---|---|---|---|
| PM01 | Crear estudiante y funcionario | Administrador, Usuarios, Nuevo usuario | Aviso «Usuario creado» y fila en la tabla | Ejecutada | `06_usuarios_roles.png` |
| PM02 | Ver categorías | Administrador, Categorías | Tabla con las categorías iniciales | Ejecutada | `08_categorias.png` |
| PM03 | Registrar solicitud | Estudiante, Nueva solicitud, completar y registrar | Código SOL-000004 y estado REGISTRADA | Ejecutada | `02_nueva_solicitud.png`, `03_detalle_registrada.png` |
| PM04 | Asignar solicitud | Administrador elige funcionario y escribe motivo | Estado ASIGNADA y responsable visible | Ejecutada | Se observó en pantalla; la captura `04` muestra el historial |
| PM05 | Pasar a EN_PROCESO | Funcionario cambia el estado con observación | Estado EN_PROCESO | Ejecutada | Registrado en `04_historial_solicitud.png` |
| PM06 | Resolver con solución | Funcionario elige RESUELTA y escribe la solución | Estado RESUELTA y solución visible | Ejecutada | Registrado en `04_historial_solicitud.png` |
| PM07 | Cerrar | Administrador elige CERRADA | Estado CERRADA | Ejecutada | Registrado en `04_historial_solicitud.png` |
| PM08 | Consultar historial | Abrir la solicitud y ver el historial | Un renglón por cambio con fecha y usuario | Ejecutada | `04_historial_solicitud.png` |
| PM09 | Ver notificaciones | Estudiante abre Notificaciones | Avisos de la solicitud | Ejecutada | `05_notificaciones.png` |
| PM10 | Ver reportes | Supervisor abre Reportes | Tabla agrupada con porcentajes | Ejecutada | `07_reportes.png` |
| PM11 | Login incorrecto | Escribir una contraseña errónea | Mensaje de error y no se entra | Pendiente | |
| PM12 | Estudiante abre una solicitud ajena | Cambiar el número en la dirección | Acceso denegado (403) | Pendiente | |
| PM13 | Resolver sin solución | Elegir RESUELTA sin escribir la solución | Mensaje de que la solución es obligatoria | Pendiente | |
| PM14 | Saltar un estado | Intentar pasar de ASIGNADA a RESUELTA | Transición no ofrecida o rechazada | Pendiente | |
| PM15 | Rechazar una solicitud | Administrador rechaza una REGISTRADA | Estado RECHAZADA y sin más cambios | Pendiente | |
| PM16 | Reabrir una solicitud cerrada | Administrador reabre una CERRADA | Estado REABIERTA | Pendiente | |

Los casos PM11 a PM16 están cubiertos por las pruebas automáticas, pero **no se han ejecutado a mano**. Si el tiempo lo permite, ejecutarlos y guardar una captura de cada uno; si no, dejar su estado como Pendiente.

## 3. Defectos y limitaciones conocidos

| ID | Descripción | Estado |
|---|---|---|
| D1 | Falta `cryptography` para conectar con MySQL 8 | Corregido (commit en `requirements.txt`) |
| D2 | No hay protección CSRF en los formularios | Abierto |
| D3 | La clave secreta tiene un valor por defecto si falta `.env` | Abierto |
| D4 | No se puede registrar una observación sin cambiar de estado | Abierto |
| D5 | Un funcionario desactivado conserva solicitudes abiertas | Abierto |
| D6 | El reporte no filtra por rango de fechas ni muestra tiempo de respuesta | Abierto |
| D7 | Usuarios y categorías no se pueden editar (solo crear, cambiar rol y activar o desactivar) | Abierto |
