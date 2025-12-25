import logging
from logging.handlers import TimedRotatingFileHandler
import os
from datetime import datetime
from .config import ENV, LOG_CONFIG

# Crear carpeta logs si no existe
os.makedirs("logs", exist_ok=True)

# Logger global
logger = logging.getLogger("app")
logger.setLevel(logging.DEBUG)

# Formato común
formatter = logging.Formatter("[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s")

# Timestamp para archivos por ejecución
timestamp_exec = datetime.now().strftime("%Y%m%d-%H%M%S")
# Fecha para archivos diarios
date_str = datetime.now().strftime("%Y%m%d")

# Clase filtro para nivel exacto
class ExactLevelFilter(logging.Filter):
    def __init__(self, level):
        self.level = level
    def filter(self, record):
        return record.levelno == self.level

# Mapear nombres de niveles a constantes logging
level_map = {
    "DEBUG": logging.DEBUG,
    "INFO": logging.INFO,
    "WARNING": logging.WARNING,
    "ERROR": logging.ERROR
}

# Crear handlers de archivo por nivel
for level_name in LOG_CONFIG[ENV]["file_levels"]:
    level = level_map[level_name]

    if LOG_CONFIG[ENV]["file_per_execution"]:
        # Archivo por ejecución (desarrollo)
        filename = f"logs/app-{level_name.lower()}-{timestamp_exec}.log"
    else:
        # Archivo por día (producción)
        filename = f"logs/app-{level_name.lower()}-{date_str}.log"

    file_handler = TimedRotatingFileHandler(
        filename=filename,
        when="midnight",
        interval=1,
        backupCount=30,
        encoding="utf-8",
        delay=True
    )
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)
    file_handler.addFilter(ExactLevelFilter(level))
    logger.addHandler(file_handler)

# Consola
console_handler = logging.StreamHandler()
console_handler.setLevel(getattr(logging, LOG_CONFIG[ENV]["console_level"]))
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)
