-- SIGESU: esquema de base de datos MySQL 8
-- Ejecutar con MySQL Workbench o:  mysql -u root -p < schema.sql

CREATE DATABASE IF NOT EXISTS sigesu CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE sigesu;

CREATE TABLE IF NOT EXISTS roles (
    id     INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(30) NOT NULL UNIQUE
) ENGINE = InnoDB;

CREATE TABLE IF NOT EXISTS usuarios (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    nombre        VARCHAR(100) NOT NULL,
    correo        VARCHAR(120) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    rol_id        INT NOT NULL,
    activo        TINYINT(1) NOT NULL DEFAULT 1,
    creado_en     DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_usuario_rol FOREIGN KEY (rol_id) REFERENCES roles (id)
) ENGINE = InnoDB;

CREATE TABLE IF NOT EXISTS categorias (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    nombre      VARCHAR(80) NOT NULL UNIQUE,
    descripcion VARCHAR(255),
    activa      TINYINT(1) NOT NULL DEFAULT 1
) ENGINE = InnoDB;

CREATE TABLE IF NOT EXISTS solicitudes (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    codigo          VARCHAR(20) NOT NULL UNIQUE,
    fecha_registro  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    solicitante_id  INT NOT NULL,
    categoria_id    INT NOT NULL,
    descripcion     TEXT NOT NULL,
    prioridad       ENUM('BAJA', 'MEDIA', 'ALTA', 'URGENTE') NOT NULL DEFAULT 'MEDIA',
    responsable_id  INT NULL,
    estado          ENUM('REGISTRADA', 'ASIGNADA', 'EN_PROCESO', 'RESUELTA',
                         'CERRADA', 'RECHAZADA', 'REABIERTA') NOT NULL DEFAULT 'REGISTRADA',
    solucion        TEXT NULL,
    actualizado_en  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_solicitud_solicitante FOREIGN KEY (solicitante_id) REFERENCES usuarios (id),
    CONSTRAINT fk_solicitud_categoria   FOREIGN KEY (categoria_id)   REFERENCES categorias (id),
    CONSTRAINT fk_solicitud_responsable FOREIGN KEY (responsable_id) REFERENCES usuarios (id),
    INDEX idx_solicitud_estado (estado),
    INDEX idx_solicitud_solicitante (solicitante_id),
    INDEX idx_solicitud_responsable (responsable_id)
) ENGINE = InnoDB;

CREATE TABLE IF NOT EXISTS historial_estados (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    solicitud_id    INT NOT NULL,
    estado_anterior VARCHAR(20) NULL,
    estado_nuevo    VARCHAR(20) NOT NULL,
    usuario_id      INT NOT NULL,
    observacion     TEXT NOT NULL,
    fecha           DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_historial_solicitud FOREIGN KEY (solicitud_id) REFERENCES solicitudes (id),
    CONSTRAINT fk_historial_usuario   FOREIGN KEY (usuario_id)   REFERENCES usuarios (id),
    INDEX idx_historial_solicitud (solicitud_id)
) ENGINE = InnoDB;

CREATE TABLE IF NOT EXISTS notificaciones (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id   INT NOT NULL,
    solicitud_id INT NULL,
    mensaje      VARCHAR(255) NOT NULL,
    leida        TINYINT(1) NOT NULL DEFAULT 0,
    fecha        DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_notif_usuario   FOREIGN KEY (usuario_id)   REFERENCES usuarios (id),
    CONSTRAINT fk_notif_solicitud FOREIGN KEY (solicitud_id) REFERENCES solicitudes (id),
    INDEX idx_notif_usuario (usuario_id, leida)
) ENGINE = InnoDB;

-- Datos iniciales
INSERT IGNORE INTO roles (nombre) VALUES
    ('ADMINISTRADOR'), ('ESTUDIANTE'), ('FUNCIONARIO'), ('SUPERVISOR');

INSERT IGNORE INTO categorias (nombre, descripcion) VALUES
    ('Certificados', 'Certificados y constancias académicas'),
    ('Matrícula', 'Trámites de matrícula y cupos'),
    ('Biblioteca', 'Préstamos y servicios de biblioteca'),
    ('Infraestructura', 'Daños o necesidades en instalaciones'),
    ('Soporte TI', 'Cuentas, red y equipos de cómputo');
