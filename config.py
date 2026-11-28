"""Configuración de SIGESU. Los valores sensibles se leen de variables de entorno o del archivo .env."""
import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.environ.get("SIGESU_SECRET_KEY", "desarrollo-cambiar-en-produccion")
    MYSQL_HOST = os.environ.get("MYSQL_HOST", "localhost")
    MYSQL_PORT = int(os.environ.get("MYSQL_PORT", "3306"))
    MYSQL_USER = os.environ.get("MYSQL_USER", "sigesu_app")
    MYSQL_PASSWORD = os.environ.get("MYSQL_PASSWORD", "")
    MYSQL_DATABASE = os.environ.get("MYSQL_DATABASE", "sigesu")
    TESTING = False


class ConfigPruebas(Config):
    TESTING = True
