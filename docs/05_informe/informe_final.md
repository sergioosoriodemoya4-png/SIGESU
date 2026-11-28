# Informe final: SIGESU, Sistema de Gestión de Servicios y Solicitudes Universitarias

**Asignatura:** Ingeniería de Software  
**Docente:** Kevin Villarreal Jiménez  
**Fecha de entrega:** 28 de noviembre de 2026  
**Integrantes:** Sergio Osorio (proyecto desarrollado de forma individual)  
**Repositorio:** https://github.com/sergioosoriodemoya4-png/SIGESU  
**Tecnologías:** Python, Flask, MySQL 8, PyMySQL, Jinja2, Bootstrap 5, pytest, Git y GitHub  

## 1. Descripción de la solución

SIGESU centraliza la gestión de solicitudes de servicios universitarios, que antes llegaban por correo, mensajería y atención presencial. Es una aplicación web con cuatro roles (administrador, estudiante, funcionario y supervisor) y siete módulos: usuarios, categorías, registro de solicitudes, asignación y atención, seguimiento e historial, notificaciones internas, y reportes.

Cada solicitud recibe un código, pasa por un ciclo de vida con reglas verificadas por el sistema (REGISTRADA, ASIGNADA, EN_PROCESO, RESUELTA, CERRADA, con RECHAZADA y REABIERTA como estados adicionales) y conserva un historial con fecha, usuario y observación de cada cambio.

## 2. Comparación con el alcance inicial

| Requisito | Estado final | Observación |
|---|---|---|
| RF01 Inicio de sesión y control por rol | Cumplido | Verificado con pruebas automáticas |
| RF02 Gestionar usuarios y roles | Parcial | Crea usuarios, cambia el rol y activa o desactiva. No edita nombre ni correo |
| RF03 Gestionar categorías | Parcial | Crea categorías y las activa o desactiva. No edita nombre ni descripción |
| RF04 Registrar solicitud | Cumplido | Evidencia 02 y 03 |
| RF05 Estudiante consulta sus solicitudes | Cumplido | Verificado con pruebas automáticas |
| RF06 Funcionario consulta asignadas | Cumplido | Implementado |
| RF07 Actualizar estado con reglas | Cumplido | Evidencia 04 y pruebas automáticas |
| RF08 Observaciones y solución | Parcial | La solución y la observación se registran al cambiar de estado; no hay observación independiente |
| RF09 Historial | Cumplido | Evidencia 04 |
| RF10 Notificaciones internas | Cumplido | Evidencia 05 |
| RF11 Reportes y estadísticas | Parcial | Por estado, categoría, prioridad, responsable y mes. Sin filtro por rango de fechas ni tiempo de respuesta |

Las condiciones técnicas mínimas se cumplen: cuatro roles, seis clases principales, siete módulos (mínimo cinco), base de datos relacional, autenticación por roles, ciclo de vida completo y repositorio de control de versiones.

## 3. Proceso de desarrollo

Se usó un modelo incremental (ver `docs/01_inicio_planificacion/modelo_proceso.md`). La planificación, los riesgos y las responsabilidades están en la misma carpeta.

## 4. Arquitectura y tecnologías

Arquitectura en capas: presentación (rutas y plantillas), lógica de negocio (servicios, reglas del dominio y modelos), acceso a datos (repositorios) y base de datos MySQL. Se aplican los patrones Repository y Service Layer. La descripción completa y la justificación de cada tecnología están en `docs/03_diseno/arquitectura.md` y `docs/03_diseno/patrones.md`.

## 5. Modelado

| Modelo | Archivo |
|---|---|
| Casos de uso | `docs/02_analisis/diagramas/casos_de_uso.md` |
| Flujo de atención | `docs/02_analisis/diagramas/flujo_atencion.md` |
| Entidad-relación | `docs/02_analisis/diagramas/er.md` |
| Estados | `docs/02_analisis/diagramas/estados.md` |
| Clases | `docs/03_diseno/diagramas/clases.md` |
| Componentes | `docs/03_diseno/diagramas/componentes.md` |

## 6. Resultados de las pruebas

El plan y los casos están en `docs/04_pruebas/`.

- **Pruebas automáticas:** 24 pruebas (16 de reglas de negocio, 7 de modelos y aplicación, 1 de integración con MySQL). Resultado de la ejecución del equipo: **24 pruebas aprobadas en 8.76 s**.
- **Pruebas funcionales manuales:** se ejecutó el flujo completo de una solicitud (SOL-000004) por los cuatro roles: registro, asignación, EN_PROCESO, RESUELTA y CERRADA, con historial, notificaciones, usuarios, categorías y reportes. Las evidencias son las capturas 02 a 08.
- **No ejecutados a mano:** login incorrecto, acceso a una solicitud ajena, resolver sin solución, saltar un estado, rechazar y reabrir. Están cubiertos por pruebas automáticas, pero no se probaron en pantalla.

## 7. Métricas

| Métrica | Valor |
|---|---|
| Líneas de código Python de la aplicación | 1113 |
| Líneas de código de pruebas | 319 |
| Líneas de plantillas HTML | 446 |
| Tablas en la base de datos | 6 |
| Clases principales del modelo | 6 |
| Módulos funcionales | 7 |
| Pruebas automáticas | 24 |
| Requisitos funcionales cumplidos / parciales | 7 / 4 |
| Cobertura de pruebas | No medida |
| Commits en el repositorio | Ver historial en GitHub |

Las líneas se contaron sobre el código entregado para la revisión inicial.

## 8. Defectos y limitaciones

| Descripción | Estado |
|---|---|
| Falta de `cryptography` para MySQL 8 | Corregido |
| Sin protección CSRF en los formularios | Abierto |
| Clave secreta con valor por defecto si falta `.env` | Abierto |
| Sin observación independiente del cambio de estado (RF08) | Abierto |
| Un funcionario desactivado conserva solicitudes abiertas | Abierto |
| Reporte sin filtro por fechas ni tiempo de respuesta (RF11) | Abierto |
| Usuarios y categorías no se pueden editar (RF02, RF03) | Abierto |

## 9. Trabajo futuro

Resolver los defectos abiertos, agregar el envío de correo electrónico (opcional en la guía), medir el rendimiento y hacer pruebas de usabilidad con usuarios.

## 10. Instalación y uso

Ver `docs/manual_usuario.md` y el `README.md` del repositorio.

## 11. Conclusiones

El proyecto mostró que la documentación y el código deben mantenerse coherentes: los diagramas y los requisitos se elaboraron a partir del comportamiento real del sistema, y donde hay vacíos (RF02, RF03, RF08, RF11) se dejaron registrados como defectos abiertos y no se presentaron como cumplidos. Las pruebas automáticas y la ejecución del flujo completo permitieron verificar las reglas del ciclo de vida, y una dificultad concreta fue la conexión con MySQL 8, que exigía el paquete cryptography. Como mejoras pendientes quedan la protección CSRF, la clave secreta obligatoria, la observación independiente del cambio de estado, la edición de usuarios y categorías, y el filtro de reportes por fechas.
