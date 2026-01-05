from dataclasses import dataclass
from pathlib import Path
from typing import Union

@dataclass
class JsonMetadata:
    ruta: Path
    nombre: str
    extension: str
    tamano_bytes: int
    fecha_creacion: str
    fecha_modificacion: str
    contenido_tipo: str      # "dict" o "list"
    cantidad_items: int      # número de items (elementos o llaves)
    llaves: list[str]        # solo si es dict



# from typing import Optional

# @dataclass
# class JsonMetadata(FileMetadata):
#     filas: Optional[int]
#     columnas: Optional[int]
#     tipo_raiz: str
