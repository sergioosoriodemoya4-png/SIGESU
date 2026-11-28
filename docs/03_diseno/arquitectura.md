# Arquitectura del sistema

## 1. Descripción

SIGESU es una aplicación web monolítica organizada en **capas**. Cada capa tiene una responsabilidad y solo depende de la inferior (ver `diagramas/componentes.md`).

| Capa | Archivos | Responsabilidad |
|---|---|---|
| Presentación | `app/rutas/`, `app/templates/`, `app/web.py` | Recibir las peticiones, validar la sesión y el rol, mostrar las vistas |
| Lógica de negocio | `app/servicios.py`, `app/dominio/estados.py`, `app/modelos.py` | Aplicar las reglas, coordinar transacciones, generar historial y notificaciones |
| Acceso a datos | `app/repositorios.py`, `app/db.py` | Ejecutar las consultas SQL parametrizadas |
| Persistencia | MySQL 8 (`schema.sql`) | Guardar los datos con claves foráneas e índices |

El archivo `app/dominio/estados.py` no depende de Flask ni de la base de datos. Las reglas del ciclo de vida se pueden probar solas, sin servidor ni conexión.

## 2. Justificación

| Decisión | Razón |
|---|---|
| Arquitectura en capas | Separa lo que cambia por motivos distintos: pantallas, reglas y base de datos. Permite modificar una sin tocar las demás (mantenibilidad) |
| Monolito | El alcance es de un solo equipo y un solo servicio. Dividirlo en servicios añadiría complejidad sin beneficio |
| Reglas del ciclo de vida aisladas | Son el núcleo del problema y la parte con más riesgo; aisladas se prueban de forma automática y rápida |
| Control de acceso en dos puntos | Las rutas validan el rol y los servicios lo validan de nuevo, de modo que una ruta mal protegida no abre acceso a la operación |
| Transacciones en el servicio | Registrar o cambiar un estado escribe en varias tablas (solicitud, historial, notificaciones). Se guardan juntas o no se guarda nada (integridad) |

## 3. Tecnologías y justificación

| Tecnología | Uso | Justificación |
|---|---|---|
| Python 3 | Lenguaje | Legible, con buen soporte para pruebas, adecuado para un equipo universitario |
| Flask | Framework web | Ligero; deja ver cómo se arma cada capa, a diferencia de un framework que lo oculta |
| MySQL 8 y PyMySQL | Base de datos relacional | Lo exige la guía; el modelo (solicitudes, historial, usuarios) es naturalmente relacional |
| Jinja2 y Bootstrap 5 | Vistas | Jinja2 viene con Flask y escapa el HTML automáticamente; Bootstrap da una interfaz coherente sin escribir CSS propio |
| werkzeug.security | Contraseñas | Guarda un hash, nunca la contraseña en texto plano |
| pytest | Pruebas | Estándar de Python, permite probar reglas de negocio y el flujo completo |
| Git y GitHub | Control de versiones | Lo exige la guía y deja evidencia del avance |

## 4. Seguridad

- Contraseñas con hash.
- Consultas SQL con parámetros; los campos de reporte se validan con una lista permitida.
- Control de acceso por rol en rutas y servicios. El estudiante solo ve sus solicitudes y el funcionario solo las asignadas.
- La sesión se limpia al iniciar sesión.
- El archivo `.env` con las claves queda fuera del repositorio (`.gitignore`).

**Limitaciones conocidas (también en el informe final):** los formularios aún no tienen protección CSRF y, si falta el `.env`, la clave secreta toma un valor por defecto. Ambas están registradas como riesgos R6 y R7.
