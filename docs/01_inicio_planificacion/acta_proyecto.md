# Acta de proyecto: SIGESU

**Asignatura:** Ingeniería de Software  
**Docente:** Kevin Villarreal Jiménez  
**Fecha de entrega:** 28 de noviembre de 2026  
**Integrantes:** Sergio Osorio (proyecto desarrollado de forma individual)  
**Repositorio:** https://github.com/sergioosoriodemoya4-png/SIGESU  

## 1. Nombre del proyecto

SIGESU: Sistema de Gestión de Servicios y Solicitudes Universitarias.

## 2. Descripción del problema

Una institución universitaria recibe solicitudes de estudiantes y funcionarios por distintos canales, como correo electrónico, mensajería instantánea y atención presencial. Esta dispersión dificulta:

- el registro ordenado de cada solicitud,
- la asignación de un responsable,
- el seguimiento de su estado,
- el control de los tiempos de respuesta,
- la elaboración de estadísticas.

## 3. Justificación

Centralizar las solicitudes en un único sistema permite que cada caso quede registrado con un código, un responsable y un historial de cambios. El estudiante puede conocer el estado de su solicitud sin preguntar por otros canales. La institución obtiene información confiable para medir y mejorar su atención.

## 4. Objetivo general

Desarrollar una solución informática que permita registrar, asignar, atender y consultar solicitudes de servicios universitarios, aplicando técnicas de Ingeniería de Software, análisis y diseño orientado a objetos, gestión de proyectos y control de calidad.

## 5. Objetivos específicos

1. Permitir el inicio de sesión y controlar el acceso según el rol (RF01).
2. Administrar usuarios, roles y categorías de solicitudes (RF02, RF03).
3. Registrar solicitudes y permitir al estudiante consultar las suyas (RF04, RF05).
4. Asignar responsables y actualizar el estado respetando las reglas de negocio (RF06, RF07, RF08).
5. Conservar el historial de cada solicitud y generar notificaciones internas (RF09, RF10).
6. Generar reportes y estadísticas para el supervisor (RF11).
7. Verificar el sistema con pruebas automáticas y evidencias de funcionamiento.

## 6. Alcance

El sistema es una aplicación web con siete módulos:

| Módulo | Qué incluye |
|---|---|
| Gestión de usuarios | Registro, consulta y asignación de roles |
| Gestión de categorías | Administración de los tipos de solicitud |
| Registro de solicitudes | Descripción, categoría, prioridad y datos del solicitante |
| Asignación y atención | Asignación de responsable, observaciones y cambio de estado |
| Seguimiento e historial | Movimientos con fecha, responsable y estado |
| Notificaciones | Avisos internos al registrar, asignar o actualizar |
| Reportes y estadísticas | Por estado, categoría, prioridad, responsable y periodo |

Ciclo de vida: REGISTRADA → ASIGNADA → EN_PROCESO → RESUELTA → CERRADA, con los estados adicionales RECHAZADA y REABIERTA.

## 7. Límites del proyecto

- No envía notificaciones por correo electrónico (es opcional según la guía).
- No se integra con otros sistemas de la universidad.
- Las notificaciones son únicamente internas, dentro de la aplicación.
- Es un proyecto académico: está pensado para ejecutarse en un equipo local, no para producción.

## 8. Actores

| Actor | Responsabilidad |
|---|---|
| Administrador | Gestiona usuarios, roles y categorías; asigna y cierra solicitudes |
| Estudiante | Registra solicitudes y consulta únicamente las suyas |
| Funcionario | Atiende las solicitudes asignadas y actualiza su estado |
| Supervisor | Consulta indicadores, reportes y el estado general |

## 9. Tecnologías seleccionadas

Python y Flask para la aplicación web, MySQL como base de datos relacional, HTML con Bootstrap para las vistas, y Git con GitHub para el control de versiones. La justificación de cada elección irá en el documento de arquitectura.