# Modelo de proceso seleccionado: SIGESU

## 1. Modelo elegido

Se eligió un **modelo incremental**. El sistema se construye por partes, y cada parte (incremento) se diseña, se programa y se prueba antes de pasar a la siguiente. Al terminar cada incremento queda una versión que funciona.

## 2. Justificación

| Razón | Cómo se relaciona con SIGESU |
|---|---|
| Los requisitos están definidos desde el inicio | La guía del docente fija los siete módulos, los once requisitos funcionales y el ciclo de vida, por lo que no se necesita un modelo pensado para requisitos cambiantes |
| El sistema se divide en módulos con pocas dependencias | Usuarios, categorías, solicitudes, historial, notificaciones y reportes se pueden construir en orden |
| Se necesita una versión funcional temprana | Cada incremento se puede ejecutar y probar, lo que reduce el riesgo de llegar a la entrega sin nada que funcione |
| El tiempo es limitado y el equipo es de tres personas | Se pueden repartir módulos entre los integrantes y avanzar en paralelo |
| La calidad se controla durante el desarrollo | Cada incremento incluye sus pruebas automáticas, no solo al final |

## 3. Incrementos

| Incremento | Contenido | Resultado verificable |
|---|---|---|
| 1. Base | Esquema de base de datos y reglas del ciclo de vida | Pruebas de reglas de negocio |
| 2. Acceso | Inicio de sesión, roles, gestión de usuarios y categorías | Acceso restringido por rol |
| 3. Solicitudes | Registro, asignación y cambio de estado | Ciclo de vida completo |
| 4. Seguimiento | Historial de cambios y notificaciones internas | Historial y avisos visibles |
| 5. Reportes | Estadísticas para el supervisor | Reportes por estado, categoría, prioridad, responsable y periodo |
| 6. Cierre | Pruebas con base de datos, evidencias y documentación | Informe final y manual |

## 4. Alternativas descartadas

- **Cascada:** no permite corregir fallos del diseño una vez avanzado el desarrollo, y la versión funcional llegaría al final.
- **Scrum completo:** exige reuniones regulares, un responsable del producto y varios ciclos de tiempo fijo, lo cual es más de lo que un equipo de tres personas en un periodo corto puede sostener.

## 5. Prácticas de apoyo

- Control de versiones con Git y GitHub: un commit por cambio significativo.
- Pruebas automáticas con pytest para las reglas de negocio y el flujo completo.
- Documentación en la carpeta `docs/`, actualizada junto con el código.