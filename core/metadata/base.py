from dataclasses import dataclass
from pathlib import Path
from datetime import datetime

@dataclass
class FileMetadata:
    ruta: Path
    nombre: str
    extension: str
    tamano_bytes: int
    fecha_creacion: datetime
    fecha_modificacion: datetime
