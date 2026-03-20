"""
Logger configurado para toda la aplicación
"""
import logging
import os
from config.settings import Config

# Configurar logger
logger = logging.getLogger("gestion_datos")
logger.setLevel(getattr(logging, Config.LOG_LEVEL))

# Handler para archivos
log_dir = "logs"
os.makedirs(log_dir, exist_ok=True)

file_handler = logging.FileHandler(f"{log_dir}/app.log")
file_handler.setLevel(getattr(logging, Config.LOG_LEVEL))

# Handler para consola
console_handler = logging.StreamHandler()
console_handler.setLevel(getattr(logging, Config.LOG_LEVEL))

# Formato
formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

logger.addHandler(file_handler)
logger.addHandler(console_handler)
