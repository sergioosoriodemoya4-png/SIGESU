# Plan de pruebas: SIGESU

## 1. Objetivo

Comprobar que SIGESU cumple los requisitos funcionales RF01 a RF11 y las reglas de negocio de `docs/02_analisis/especificacion_requisitos.md`, y dejar evidencia verificable de cada resultado.

## 2. Alcance

| Se prueba | No se prueba |
|---|---|
| Reglas del ciclo de vida de una solicitud | Rendimiento con muchos usuarios simultáneos |
| Control de acceso por rol | Envío de correo electrónico (no está implementado) |
| Flujo completo contra una base MySQL real | Usabilidad con usuarios externos |
| Pantallas principales de cada rol | Protección CSRF (aún no implementada) |

## 3. Tipos de prueba

| Tipo | Herramienta | Qué verifica |
|---|---|---|
| Unitarias de reglas de negocio | pytest | Transiciones, roles, solución obligatoria, prioridades (no necesitan base de datos) |
| Unitarias de modelos y aplicación | pytest | Visibilidad por rol, hash de contraseñas, que la aplicación arranque y las rutas protegidas redirijan |
| De integración | pytest con MySQL | El flujo completo a través de las rutas, con la base real |
| Funcionales manuales | Navegador | Cada módulo desde la interfaz, con capturas como evidencia |

## 4. Entorno

- Windows 11, Visual Studio Code, Python con entorno virtual `.venv`.
- MySQL 8 con `schema.sql` cargado.
- Dependencias de `requirements.txt`.

## 5. Cómo ejecutar las pruebas automáticas

En PowerShell, dentro de la carpeta del proyecto y con el entorno virtual activo:

```powershell
$env:SIGESU_TEST_MYSQL="1"
python -m pytest -v
```

Sin la variable `SIGESU_TEST_MYSQL`, la prueba de integración se omite y las demás se ejecutan.

La prueba de integración crea usuarios y solicitudes nuevos en la base `sigesu` en cada ejecución (con un sufijo aleatorio y correos `@test.edu`).

## 6. Criterio de aceptación

- Todas las pruebas automáticas pasan.
- Cada requisito funcional tiene al menos un caso de prueba ejecutado y con evidencia.
- Los defectos encontrados quedan registrados en el informe, con su estado.

## 7. Responsables

Cada integrante ejecuta las pruebas automáticas en su propio equipo y guarda la captura de la salida en `docs/04_pruebas/evidencias/`. Responsables: [completar].
