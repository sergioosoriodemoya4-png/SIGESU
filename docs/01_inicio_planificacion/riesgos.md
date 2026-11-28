# Identificación de riesgos y mitigación: SIGESU

## 1. Escala utilizada

- **Probabilidad:** Baja, Media o Alta.
- **Impacto:** Bajo, Medio o Alto.

## 2. Riesgos del proyecto

| ID | Riesgo | Prob. | Impacto | Acción de mitigación | Estado |
|---|---|---|---|---|---|
| R1 | Poco tiempo para completar la documentación antes de la fecha de entrega | Alta | Alto | Priorizar los documentos con más peso en la evaluación y avanzar en paralelo con el código | En curso |
| R2 | Un integrante no conoce el proyecto y no puede responder en la sustentación | Media | Alto | Que cada integrante ejecute el sistema y las pruebas en su equipo y presente al menos un módulo | Pendiente |
| R3 | Pérdida de archivos o del trabajo del equipo | Baja | Alto | Repositorio en GitHub con commits frecuentes y copia local | Aplicada |
| R4 | Diferencias entre el entorno de desarrollo y el de cada integrante (versiones de Python, MySQL, dependencias) | Media | Medio | Dependencias fijadas en `requirements.txt` y pasos de instalación en el README. Ya se detectó y corrigió la falta de `cryptography` para MySQL 8 | Aplicada |
| R5 | Diagramas y documentos que no coinciden con el sistema desarrollado | Media | Alto | Elaborar los diagramas a partir del código real y revisarlos al terminar cada cambio | En curso |

## 3. Riesgos técnicos y de seguridad

| ID | Riesgo | Prob. | Impacto | Acción de mitigación | Estado |
|---|---|---|---|---|---|
| R6 | Los formularios no tienen protección contra CSRF: un sitio externo podría hacer acciones con la sesión de un administrador | Media | Alto | Agregar tokens CSRF a los formularios | Pendiente |
| R7 | Si falta el archivo `.env`, la aplicación usa una clave secreta por defecto, con la que se podrían falsificar sesiones | Media | Alto | Exigir la clave secreta fuera del modo de pruebas y documentarlo en el README | Pendiente |
| R8 | Al desactivar un funcionario o cambiarle el rol, sus solicitudes abiertas siguen asignadas a él | Media | Medio | Bloquear la operación mientras tenga solicitudes abiertas, o exigir una reasignación previa | Pendiente |
| R9 | Las pruebas automáticas escriben en la misma base de datos que usa la aplicación | Media | Medio | Usar una base de datos de pruebas separada | Pendiente |
| R10 | Funcionalidades programadas pero no probadas | Media | Alto | Ampliar las pruebas automáticas y guardar evidencias de cada integrante | En curso |
| R11 | Datos de acceso (contraseñas, clave secreta) subidos por error a GitHub | Baja | Alto | `.env` excluido en `.gitignore`; el repositorio solo contiene `.env.example` | Aplicada |

## 4. Seguimiento

Los riesgos se revisan al terminar cada incremento. Si un riesgo pendiente se resuelve, se actualiza su estado y se deja constancia en el repositorio.