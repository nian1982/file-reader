import os

# Entorno de la aplicación: dev | prod
ENV = os.getenv("APP_ENV", "dev")

LOG_CONFIG = {
    "dev": {
        "console_level": "DEBUG",      # Mostrar todos los logs en consola
        "file_levels": ["DEBUG", "INFO", "WARNING", "ERROR"],
        "file_per_execution": True     # Archivo por ejecución
    },
    "prod": {
        "console_level": "ERROR",      # Solo errores en consola
        "file_levels": ["ERROR"],
        "file_per_execution": False    # Archivo por día
    }
}
