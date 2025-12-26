from pathlib import Path
from datetime import datetime

def obtener_metadata_base(filepath: str) -> dict:
    ruta = Path(filepath)

    if not ruta.exists():
        raise FileNotFoundError(f"Archivo no existe: {filepath}")

    stat = ruta.stat()

    fecha_creacion = datetime.fromtimestamp(stat.st_ctime).strftime("%Y-%m-%d %H:%M:%S")
    fecha_modificacion = datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S")

    return {
        "ruta": ruta.resolve(),
        "nombre": ruta.name,
        "extension": ruta.suffix.lower(),
        "tamano_bytes": stat.st_size,
        "fecha_creacion": fecha_creacion,
        "fecha_modificacion": fecha_modificacion,
    }
