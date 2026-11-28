# Diagrama de componentes

Muestra los módulos del sistema y sus dependencias. Cada capa solo usa la que tiene debajo.

```mermaid
flowchart TB
    NAV[Navegador del usuario]

    subgraph Presentacion[Presentación]
        RUTAS[Rutas Flask: auth, inicio, solicitudes, admin, reportes]
        PLANT[Plantillas Jinja2 y Bootstrap]
        WEB[web.py: sesión y control de acceso por rol]
    end

    subgraph Negocio[Lógica de negocio]
        SERV[servicios.py: casos de uso y transacciones]
        DOM[dominio/estados.py: reglas del ciclo de vida]
        MOD[modelos.py: Usuario, Categoria, Solicitud, HistorialEstado, Notificacion]
    end

    subgraph Datos[Acceso a datos]
        REPO[repositorios.py: SQL parametrizado]
        DB[db.py: conexión PyMySQL]
    end

    MYSQL[(MySQL 8: base sigesu)]

    NAV --> RUTAS
    RUTAS --> PLANT
    RUTAS --> WEB
    RUTAS --> SERV
    WEB --> SERV
    SERV --> DOM
    SERV --> MOD
    SERV --> REPO
    REPO --> MOD
    REPO --> DB
    DB --> MYSQL
```

## Módulos funcionales

| Módulo de la guía | Rutas | Operaciones del servicio |
|---|---|---|
| Gestión de usuarios | `rutas/admin.py` | `crear_usuario`, `cambiar_rol`, `alternar_activo_usuario`, `listar_usuarios` |
| Gestión de categorías | `rutas/admin.py` | `crear_categoria`, `alternar_categoria`, `listar_categorias` |
| Registro de solicitudes | `rutas/solicitudes.py` | `registrar` |
| Asignación y atención | `rutas/solicitudes.py` | `asignar`, `cambiar_estado` |
| Seguimiento e historial | `rutas/solicitudes.py` | `detalle`, `listar_solicitudes` |
| Notificaciones | `rutas/inicio.py` | `notificaciones_de`, `marcar_notificacion_leida` |
| Reportes y estadísticas | `rutas/reportes.py` | `reporte` |
