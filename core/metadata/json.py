from typing import Optional

@dataclass
class JsonMetadata(FileMetadata):
    filas: Optional[int]
    columnas: Optional[int]
    tipo_raiz: str
