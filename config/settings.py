"""
Configuración de la aplicación
"""
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

class Config:
    """Configuración base"""
    DEBUG = False
    TESTING = False
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

class DevelopmentConfig(Config):
    """Configuración de desarrollo"""
    DEBUG = True
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://localhost/gestion_datos")

class ProductionConfig(Config):
    """Configuración de producción"""
    DEBUG = False
    DATABASE_URL = os.getenv("DATABASE_URL")

class TestingConfig(Config):
    """Configuración de testing"""
    TESTING = True
    DATABASE_URL = "sqlite:///:memory:"

# Seleccionar configuración según entorno
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
config_map = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
}
Config = config_map.get(ENVIRONMENT, DevelopmentConfig)
